#!/usr/bin/env bash
# Regenerate every result and run the tests.  Usage: bash run_all.sh   (from refractory-research/)
set -euo pipefail
cd "$(dirname "$0")"
python3 -m pytest tests -q
for m in opacifier_study inverse_design calibrate validate candidates analysis audit opacifier_blend wall_opt cost_scenarios thermo moisture capillary zbs; do
  echo "== models.$m"
  python3 -m "models.$m" > "results/log_$m.txt" 2>&1 || { echo "FAILED: models.$m (see results/log_$m.txt)"; exit 1; }
done
python3 tools/build_sources.py
python3 tools/build_tables.py
echo "done: see INDEX.md"
