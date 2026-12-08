"""Train the models on a RunPod pod instead of GitHub's runners.

    python deploy/runpod.py --wait                 # start a pod, wait for it, delete it
    python deploy/runpod.py --compute gpu --wait   # GPU pod (NumPy doesn't use the GPU: CPU is cheaper)
    python deploy/runpod.py --status POD_ID
    python deploy/runpod.py --delete POD_ID

What happens:
1. A pod is created through the RunPod API with this repo's branch, your Alpaca keys
   and a GitHub token passed in as environment variables.
2. The pod clones the repo and runs deploy/runpod_train.sh: download data, walk-forward
   train, backtest, then commit models + reports to the `bot-state` branch (the same
   place the Trade workflow loads its models from).
3. With --wait this script watches the `bot-state` branch for the pod's commit, then
   deletes the pod so it stops billing. It also deletes it on timeout, error or Ctrl+C.

Environment variables (or a .env file):
    RUNPOD_API_KEY                       RunPod -> Settings -> API Keys
    GH_TOKEN                             token that can push to this repo (contents: write)
    ALPACA_API_KEY, ALPACA_SECRET_KEY    your PAPER keys (to download price data)
"""
import argparse
import json
import os
import signal
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

API = os.getenv("RUNPOD_API_URL", "https://rest.runpod.io/v1")
ROOT = Path(__file__).resolve().parent.parent

# Runs inside the pod. Secrets arrive as environment variables, never in the command.
POD_START = r"""
set -e
if ! command -v git >/dev/null; then apt-get update -qq && apt-get install -y -qq git >/dev/null; fi
git clone -q --depth 50 --branch "$GIT_REF" "https://x-access-token:${GH_TOKEN}@${REPO_PATH}" /workspace/trader-bot
cd /workspace/trader-bot
exec bash deploy/runpod_train.sh
"""


def load_dotenv():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def api(method, path, body=None):
    key = os.environ.get("RUNPOD_API_KEY")
    if not key:
        sys.exit("Set RUNPOD_API_KEY (RunPod -> Settings -> API Keys).")
    req = urllib.request.Request(API + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": f"Bearer {key}",
                                          "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            text = r.read().decode()
            return json.loads(text) if text.strip() else {}
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"RunPod {method} {path} -> {e.code}: {e.read().decode()[:2000]}") from None


def repo_path(arg):
    """'github.com/owner/repo.git' from --repo, GITHUB_REPOSITORY or the git remote."""
    name = arg or os.getenv("GITHUB_REPOSITORY")
    if not name:
        url = subprocess.run(["git", "-C", str(ROOT), "remote", "get-url", "origin"],
                             capture_output=True, text=True).stdout.strip()
        name = url.split("github.com", 1)[-1].lstrip(":/") if "github.com" in url else ""
        name = "/".join(name.removesuffix(".git").split("/")[-2:])
    if name.count("/") != 1:
        sys.exit("Could not work out the GitHub repo: pass --repo owner/name")
    return f"github.com/{name.removesuffix('.git')}.git"


def current_branch():
    return (os.getenv("GITHUB_REF_NAME")
            or subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--abbrev-ref", "HEAD"],
                              capture_output=True, text=True).stdout.strip() or "main")


def pod_body(args, tag):
    missing = [k for k in ("GH_TOKEN", "ALPACA_API_KEY", "ALPACA_SECRET_KEY") if not os.getenv(k)]
    if missing:
        print(f"::error::Missing environment variables: {', '.join(missing)}")
        sys.exit(1)
    body = {
        "name": f"trader-bot-train-{tag}",
        "imageName": args.image,
        "computeType": args.compute.upper(),
        "cloudType": args.cloud.upper(),
        "containerDiskInGb": args.disk_gb,
        "volumeInGb": 0,
        "dockerStartCmd": ["bash", "-c", POD_START],
        "env": {
            "GH_TOKEN": os.environ["GH_TOKEN"],
            "ALPACA_API_KEY": os.environ["ALPACA_API_KEY"],
            "ALPACA_SECRET_KEY": os.environ["ALPACA_SECRET_KEY"],
            "REPO_PATH": repo_path(args.repo),
            "GIT_REF": args.ref or current_branch(),
            "RUN_TAG": tag,
            "TRADER_UNIVERSES": args.universes,
            "SKIP_BACKTEST": "1" if args.skip_backtest else "0",
        },
    }
    if args.compute == "cpu":
        body["cpuFlavorIds"] = [args.cpu_flavor]
        body["vcpuCount"] = args.vcpus
    else:
        body["gpuTypeIds"] = [args.gpu_type]
        body["gpuCount"] = 1
    return body


def pod_finished(tag):
    """Has the pod pushed its 'RunPod train <tag> ...' commit to bot-state? Returns the subject or None."""
    fetch = subprocess.run(["git", "-C", str(ROOT), "fetch", "-q", "--depth=30", "origin", "bot-state"],
                           capture_output=True, text=True)
    if fetch.returncode:
        return None
    log = subprocess.run(["git", "-C", str(ROOT), "log", "-30", "--format=%s", "FETCH_HEAD"],
                         capture_output=True, text=True).stdout
    return next((s for s in log.splitlines() if f"RunPod train {tag}" in s), None)


def delete(pod_id):
    try:
        api("DELETE", f"/pods/{pod_id}")
        print(f"Deleted pod {pod_id}")
    except RuntimeError as e:
        print(f"::warning::Could not delete pod {pod_id}: {e}. Delete it on runpod.io so it stops billing.")


def main():
    load_dotenv()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--compute", choices=["cpu", "gpu"], default=os.getenv("RUNPOD_COMPUTE", "cpu"))
    p.add_argument("--cpu-flavor", default=os.getenv("RUNPOD_CPU_FLAVOR", "cpu3c"),
                   help="cpu3c = compute-optimized, cpu3g = general, cpu5c = newest")
    p.add_argument("--vcpus", type=int, default=int(os.getenv("RUNPOD_VCPUS", "8")))
    p.add_argument("--gpu-type", default=os.getenv("RUNPOD_GPU_TYPE", "NVIDIA GeForce RTX 4090"))
    p.add_argument("--cloud", choices=["secure", "community"], default=os.getenv("RUNPOD_CLOUD", "secure"))
    p.add_argument("--image", default=os.getenv("RUNPOD_IMAGE", "python:3.12-slim"))
    p.add_argument("--disk-gb", type=int, default=20)
    p.add_argument("--repo", help="owner/name (default: this checkout's GitHub remote)")
    p.add_argument("--ref", help="branch to train from (default: current branch)")
    p.add_argument("--universes", default=os.getenv("TRADER_UNIVERSES", "crypto stocks"))
    p.add_argument("--skip-backtest", action="store_true")
    p.add_argument("--wait", action="store_true", help="wait for training, then delete the pod")
    p.add_argument("--timeout-min", type=int, default=240)
    p.add_argument("--pod-id-file", help="write the new pod's id here (so CI can clean up)")
    p.add_argument("--status", metavar="POD_ID")
    p.add_argument("--delete", metavar="POD_ID")
    args = p.parse_args()

    if args.status:
        print(json.dumps(api("GET", f"/pods/{args.status}"), indent=2))
        return
    if args.delete:
        delete(args.delete)
        return

    tag = time.strftime("%Y%m%d-%H%M%S", time.gmtime()) + "-" + uuid.uuid4().hex[:6]
    pod = api("POST", "/pods", pod_body(args, tag))
    pod_id = pod.get("id")
    if not pod_id:
        sys.exit(f"RunPod did not return a pod id: {pod}")
    if args.pod_id_file:
        Path(args.pod_id_file).write_text(pod_id)
    print(f"Started pod {pod_id} ({args.compute}) for run {tag}")
    print(f"Watch it at https://www.runpod.io/console/pods  (logs: the pod's Logs tab)")
    if not args.wait:
        print(f"Delete it when done: python deploy/runpod.py --delete {pod_id}")
        return

    signal.signal(signal.SIGTERM, lambda *_: sys.exit("Stopped"))   # CI cancel -> still clean up
    ok = False
    try:
        deadline = time.time() + args.timeout_min * 60
        while time.time() < deadline:
            time.sleep(60)
            done = pod_finished(tag)
            if done:
                print(f"Pod finished: {done}")
                ok = "failed" not in done
                break
            try:
                status = api("GET", f"/pods/{pod_id}").get("desiredStatus", "?")
            except RuntimeError as e:
                status = f"unknown ({e})"
            print(f"{time.strftime('%H:%M:%S')} pod {status}, training...")
            if status in ("EXITED", "TERMINATED"):
                print("::error::Pod stopped without saving its results; see its logs on runpod.io.")
                break
        else:
            print(f"::error::Timed out after {args.timeout_min} min.")
    finally:
        delete(pod_id)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as e:          # shown as an annotation on the GitHub run
        print(f"::error::{e}")
        sys.exit(1)
