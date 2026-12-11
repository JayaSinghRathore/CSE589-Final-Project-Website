#!/usr/bin/env bash
# Assemble the published website in _site/ from website/, simulators/ and results/figures/.
# Usage (from the repository root):  bash tools/build_site.sh
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf _site
mkdir -p _site
cp -R website/. _site/
mkdir -p _site/simulator _site/interactive-network-simulator _site/assets/figures
cp simulators/game-simulator/index.html simulators/game-simulator/trace-data.js _site/simulator/
cp simulators/network-simulator/index.html _site/interactive-network-simulator/
cp results/figures/*.png _site/assets/figures/
echo "Built _site/  (preview: python3 -m http.server 8000 --directory _site)"
