# Tools

| Script | What it does |
| --- | --- |
| `build_site.sh` | Assembles the published site in `_site/` from `website/`, `simulators/` and `results/figures/` |
| `regenerate.sh` | Runs the three Python scripts below on `ns3/results/submission/` |
| `build_results.py` | Medians, quartiles, paired gains and counters → `results/data/*.csv` and `website/assets/data/results-data.js` |
| `build_trace.py` | Feedback-provenance replays → `simulators/game-simulator/trace-data.js` |
| `make_figs.py` | Saved results → `results/figures/*.png` |

```bash
pip install -r tools/requirements.txt
bash tools/regenerate.sh   # rebuild data, figures and trace
bash tools/build_site.sh   # assemble the site
```
