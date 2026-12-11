#!/usr/bin/env bash
# Rebuild the website's data files and figures from the saved ns-3 results in the ns3/ submodule.
# Usage (from the repository root):  bash tools/regenerate.sh
set -euo pipefail
SUB=ns3/results/submission
[[ -d "$SUB/profile-f-1us" ]] || { echo "Missing $SUB. Run: git submodule update --init" >&2; exit 1; }
python3 tools/build_results.py "$SUB/profile-f-1us" website/assets/data/results-data.js
python3 tools/build_trace.py "$SUB/profile-f-feedback-1us" website/simulator/trace-data.js
python3 tools/make_figs.py "$SUB" website/assets/figures
echo "Updated website/assets/data, website/simulator/trace-data.js and website/assets/figures."
