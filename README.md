# Separating Synchronization and Congestion Feedback in Datacenter Networks

CSE 589 final project, University of Michigan.
What happens when Symphony's synchronization marks and ConWeave's congestion-aware routing share one ECN bit, and does separating the two signals help?

**Website:** https://jayasinghrathore.github.io/CSE589-Final-Project-Website/

Website, blog post and simulators by **Jaya Singh**. Project contributors: **Owen Schillaci** and **Sayee Naresh Kumar**.

## Repository layout

```
CSE589-Final-Project-Website/
├── website/                  The project website (published with GitHub Pages)
│   ├── index.html            Home and key findings
│   ├── blog/                 Project blog post
│   ├── experiments/          Experiment design
│   ├── results/              Measured results: CCT explorer, paired comparisons, counters, figures
│   ├── simulator/            Game simulator + trace-data.js (real ns-3 switch events)
│   ├── interactive-network-simulator/   Step-by-step network simulator
│   ├── documentation/        Code, configuration, reproduction, papers
│   └── assets/               Styles, scripts, data files and figures
├── ns3/                      Owen Schillaci's ns-3 code and results (Git submodule)
├── tools/                    Rebuild the website's data, figures and trace from ns3/ results
├── docs/
│   └── data-provenance.md    Where every number on the website comes from
└── .github/workflows/pages.yml   Deploys website/ to GitHub Pages
```

## Getting the code

```bash
git clone --recurse-submodules https://github.com/JayaSinghRathore/CSE589-Final-Project-Website.git
```

If you already cloned without submodules: `git submodule update --init`.

`ns3/` points to [OwenSchillaci/Conweave-Symphony](https://github.com/OwenSchillaci/Conweave-Symphony), branch `submission-cleanup`. That repository has the simulator, the experiment runners and the measured results, plus its own build and reproduction guide (`ns3/README.md`, `ns3/docs/reproduction.md`).

## View the website locally

```bash
cd website
python3 -m http.server 8000
# open http://localhost:8000
```

You can also double-click `website/index.html`; all links are relative.

## Rebuild the data and figures

Every chart, table and switch log on the website is generated from the saved ns-3 results in `ns3/results/submission/`. No simulation is run.

```bash
pip install -r tools/requirements.txt
bash tools/regenerate.sh
```

This rewrites `website/assets/data/results-data.js`, `website/simulator/trace-data.js` and `website/assets/figures/*.png`. See [docs/data-provenance.md](docs/data-provenance.md) for details.

## Publishing

Push to `main`, then set **Settings → Pages → Source** to **GitHub Actions**. The workflow publishes the `website/` folder.
