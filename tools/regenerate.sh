#!/usr/bin/env bash
# Rebuild all data tables, figures and the switch-log trace from the saved ns-3 results in ns3/.
# Usage (from the repository root):  bash tools/regenerate.sh
set -euo pipefail
cd "$(dirname "$0")/.."
SUB=ns3/results/submission
[[ -d "$SUB/profile-f-1us" ]] || { echo "Missing $SUB. Run: git submodule update --init" >&2; exit 1; }
python3 tools/build_results.py "$SUB/profile-f-1us" website/assets/data/results-data.js results/data
python3 tools/build_trace.py "$SUB/profile-f-feedback-1us" simulators/game-simulator/trace-data.js
python3 tools/make_figs.py "$SUB" results/figures
echo "Updated results/data, results/figures, website/assets/data and simulators/game-simulator/trace-data.js."
