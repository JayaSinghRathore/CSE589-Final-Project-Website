# Network simulator

**Live:** https://jayasinghrathore.github.io/CSE589-Final-Project-Website/interactive-network-simulator/

A step-by-step explorer for how Symphony's marks and ConWeave's routing interact.

| Tab | What it shows |
| --- | --- |
| 1. Profile F Fabric Simulator | Ring all-reduce over ToR 12/13 and Spine 14/15 under each protocol mode, with an event log |
| 2. One-Bit Feedback Inspector | Follow one CE-marked packet under Shared CE and Separated feedback |
| 3. Symphony Formula & Egress-Aware Lab | The marking probability, the egress gate and local α |
| 4. Mechanism Guide & Model Scope | What the model shows and what it does not |
| 5. Game Simulator | The game simulator, embedded |

## Files

`index.html` is the whole simulator. Tab 5 loads the game from `../simulator/` in the published site.

## Run locally

Open `index.html` in a browser (tab 5 needs the built site: `bash tools/build_site.sh`).
