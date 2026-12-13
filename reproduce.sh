#!/usr/bin/env bash
# Reproduce the experiments on Linux or macOS.
#   ./reproduce.sh          smoke test (~1 min): checksums of the stored results, E1, and a 3-case determinism rerun
#   ./reproduce.sh full     every experiment E1-E10 and the figures (several hours on 4 workers)
# Needs Python 3.11 with: pip install -r requirements.txt   (E5_WORKERS sets the worker count; ~1.5 GB each)
set -euo pipefail
cd "$(dirname "$0")/research/experiments"
PY=${PYTHON:-python3}

if [ "${1:-smoke}" = "smoke" ]; then
  (cd results && sha256sum -c --quiet SHA256SUMS)     # stored results are the ones the paper quotes
  "$PY" e1_power_stage.py                             # uses the stored mission log, ~30 s
  "$PY" check_determinism.py                          # reruns 3 stored E5 cases, must match to 1e-9
  echo "Smoke test passed."
  exit 0
fi

for s in e1_power_stage e2_loadcell_adc e3_imu_trigger e4_encoder e5_robustness e6_reduced_models \
         e7_other_exosuits e8_audit_reruns e9_revisions e10_editor_tasks fig_e10 make_figures check_determinism; do
  echo "== $s"; "$PY" "$s.py"
done
echo "Done. Results are in research/experiments/results/."
