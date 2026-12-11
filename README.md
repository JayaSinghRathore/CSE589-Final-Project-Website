# Separating Synchronization and Congestion Feedback in Datacenter Networks

CSE 589 final project, University of Michigan. What happens when Symphony's synchronization marks and ConWeave's congestion-aware routing share one ECN bit, and does separating the two signals help?

**Website:** https://jayasinghrathore.github.io/CSE589-Final-Project-Website/

Website, blog post and simulators by **Jaya Singh**. Project contributors: **Owen Schillaci** and **Sayee Naresh Kumar**.

## What's where

| Folder | What you'll find | On the website |
| --- | --- | --- |
| [`website/`](website/) | The site's pages: home, blog post, experiment design, results, documentation | All pages |
| [`simulators/game-simulator/`](simulators/game-simulator/) | Game simulator source, including the real ns-3 switch-log replay | Simulators → Game simulator |
| [`simulators/network-simulator/`](simulators/network-simulator/) | Step-by-step network simulator source | Simulators → Network simulator |
| [`experiments/`](experiments/) | Profile F setup, the ten treatments and how to run them with the ns-3 code | Research → Experiment design |
| [`results/`](results/) | Readable data tables (median CCT, paired comparisons, counters) and figures | Results |
| [`tools/`](tools/) | Scripts that rebuild the data, figures and trace from the ns-3 results, and assemble the site | Docs → Code |
| [`ns3/`](https://github.com/OwenSchillaci/Conweave-Symphony/tree/submission-cleanup) | Owen Schillaci's ns-3 simulator and measured results (Git submodule) | Docs → Code |
| [`docs/`](docs/) | Data provenance: where every number on the website comes from | — |

```
CSE589-Final-Project-Website/
├── website/                     site pages
├── simulators/
│   ├── game-simulator/          index.html, trace-data.js
│   └── network-simulator/       index.html
├── experiments/                 setup and run guide
├── results/
│   ├── data/                    median-cct.csv, paired-comparisons.csv, mechanism-counters.csv
│   └── figures/                 PNG figures used on the site
├── tools/                       build_site.sh, regenerate.sh, Python scripts
├── docs/                        data-provenance.md
├── ns3/                         → OwenSchillaci/Conweave-Symphony (submodule)
└── .github/workflows/pages.yml  builds and publishes the site
```

## Clone

```bash
git clone --recurse-submodules https://github.com/JayaSinghRathore/CSE589-Final-Project-Website.git
```

## Preview the website locally

```bash
bash tools/build_site.sh
python3 -m http.server 8000 --directory _site
# open http://localhost:8000
```

`build_site.sh` copies `website/`, both simulators and the figures into `_site/`, the same way the GitHub Pages workflow does.

## Rebuild data and figures from the ns-3 results

```bash
git submodule update --init
pip install -r tools/requirements.txt
bash tools/regenerate.sh
```

No simulation is run. Everything is computed from `ns3/results/submission/`. See [docs/data-provenance.md](docs/data-provenance.md).

## Publishing

Every push to `main` builds `_site/` and publishes it with GitHub Pages (Settings → Pages → Source: GitHub Actions).
