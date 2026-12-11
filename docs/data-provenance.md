# Data provenance

Every measured number on the website comes from the saved ns-3 results in
`ns3/results/submission/` ([OwenSchillaci/Conweave-Symphony](https://github.com/OwenSchillaci/Conweave-Symphony), branch `submission-cleanup`).
These are the canonical datasets for the project report, with DCQCN's α updated every 1 µs.

| Website element | Source in `ns3/results/submission/` | Built by |
| --- | --- | --- |
| Results → CCT explorer, paired comparisons, mechanism counters; Home key findings | `profile-f-1us/runs.csv` (1,600 runs: 10 treatments × 4 chunk sizes × 4 scenarios × seeds 1–10) | `tools/build_results.py` → `results/data/*.csv` and `website/assets/data/results-data.js` |
| Game simulator → measured CCT per treatment, scenario and chunk size | same, median of 10 seeds | embedded in `simulators/game-simulator/index.html` |
| Game simulator → Switch Log Console | `profile-f-feedback-1us/*/` provenance replays (512 KiB, seed 1, Shared CE and Separated, 4 scenarios) | `tools/build_trace.py` → `simulators/game-simulator/trace-data.js` |
| Figures: overall CCT, feedback separation, 4 MiB ablation | `profile-f-1us/runs.csv` | `tools/make_figs.py` → `results/figures/` |
| Figure: NOTIFYs by cause | `profile-f-feedback-1us/*/provenance.log.gz` | `tools/make_figs.py` → `results/figures/` |
| Figure: Figure 4 reconstruction | `figure4-1us/dedicated-rails/bytes-8000000/seed-1/egress/comparison.csv` | `tools/make_figs.py` → `results/figures/` |
| Blog: 92.3% of original Symphony marks with no earlier-step packet queued | `figure4-1us/dedicated-rails/bytes-8000000/trace-summary.json` (79,408 of 86,075 decisions) | quoted directly |

## Statistics

- **CCT** runs from collective launch to the final transfer ACK.
- **Paired gain** is `100 × (1 − variant CCT / reference CCT)`, paired by chunk size, scenario and seed.
- **Wins** count seeds where the variant was strictly faster.
- **Intervals** are 95% percentile bootstrap intervals from 10,000 resamples of the 10 paired gains (seed fixed at 589 in `tools/build_results.py`).

## Not measured

- Packet animations, queue bars and the teaching-model event log in both simulators are illustrations.
- The game's "Packet Traces" tab replays two historical chains from an earlier traced run with 55 µs DCQCN α updates, and is labelled as historical.
- `results/final-evaluation/` on the `main` branch of the ns-3 repository is an older 55 µs matrix and is not used.
