#!/usr/bin/env bash
# Runs inside a RunPod pod (started by deploy/runpod.py): download data, train,
# backtest, and save models + reports to the `bot-state` branch. The commit message
# "RunPod train <RUN_TAG> ok|failed" tells deploy/runpod.py the pod is done.
set -uo pipefail
cd "$(dirname "$0")/.."
: "${RUN_TAG:?}" "${TRADER_UNIVERSES:=crypto stocks}"

pip install -q -r requirements-bot.txt || { echo "pip install failed"; exit 1; }
deploy/load_state.sh
export TRADER_STATE_DIR="$PWD/state"

status=ok
summary="state/reports/runpod_train.md"
{ echo "# RunPod training $RUN_TAG"; echo; echo "Started $(date -u +%FT%TZ) on $(nproc) CPUs"; } > "$summary"
for u in $TRADER_UNIVERSES; do
  echo "=== $u ==="
  python -m trader.data --universe "$u" || { status=failed; continue; }
  python -m trader.train --universe "$u" | tee "state/reports/${u}_train.md" || { status=failed; continue; }
  if [ "${SKIP_BACKTEST:-0}" != "1" ]; then
    python -m trader.backtest --universe "$u" | tee "state/reports/${u}_backtest.md" || status=failed
  fi
done
echo "Finished $(date -u +%FT%TZ): $status" >> "$summary"

deploy/save_state.sh "RunPod train $RUN_TAG $status"

# Stop billing right away if the pod can stop itself; otherwise the launcher deletes it.
if command -v runpodctl >/dev/null && [ -n "${RUNPOD_POD_ID:-}" ]; then
  runpodctl stop pod "$RUNPOD_POD_ID" || true
fi
sleep infinity   # don't exit: RunPod would restart the container and train again
