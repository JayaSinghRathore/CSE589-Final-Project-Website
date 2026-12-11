# Experiments

The experiments run on Owen Schillaci's ns-3 simulator, linked in this repository as [`../ns3`](https://github.com/OwenSchillaci/Conweave-Symphony/tree/submission-cleanup) (branch `submission-cleanup`).

## Profile F setup

| Item | Setting |
| --- | --- |
| Fabric | ToRs 12 and 13, spines 14 and 15, 12 hosts, all links 10 Gb/s, 1 µs propagation delay (`ns3/config/profile_f_topology.txt`) |
| Workload | 8-rank ring all-reduce over hosts 0 → 4 → 1 → 5 → 2 → 6 → 3 → 7; 7 reduce-scatter + 7 all-gather steps; 112 transfers; starts at 10 ms |
| Scenarios | `clean`, `hotspot` (hosts 8, 9 send 8 MiB each through spine 14 from 9.95 ms), `skew` (rank 1 waits +250 µs per step), `both` |
| Chunk sizes | 512 KiB, 1 MiB, 2 MiB, 4 MiB |
| Seeds | 1–10 |
| DCQCN | α update every 1 µs; RED 50/100 KB, max probability 0.2; PFC on (`ns3/config/profile_f_scenario.txt`) |

## Treatments

| Runner selector | Routing | Symphony marking | α scope | ConWeave NOTIFY |
| --- | --- | --- | --- | --- |
| `dcqcn` | ECMP | off | — | — |
| `symphony` | ECMP | original | switch-wide | — |
| `symphony-egress-alpha` | ECMP | egress-aware | same egress | — |
| `conweave` | ConWeave | off | — | queue CE |
| `conweave-symphony` | ConWeave | original | switch-wide | any CE (shared) |
| `conweave-symphony-separated` | ConWeave | original | switch-wide | queue cause only |
| `conweave-symphony-egress` | ConWeave | egress-aware | switch-wide | any CE |
| `conweave-symphony-egress-separated` | ConWeave | egress-aware | switch-wide | queue cause only |
| `conweave-symphony-egress-alpha` | ConWeave | egress-aware | same egress | any CE |
| `conweave-symphony-egress-alpha-separated` | ConWeave | egress-aware | same egress | queue cause only |

## Run

Build the simulator as described in `ns3/README.md`, then from `ns3/`:

```bash
./scripts/smoke_test.sh                 # quick check
./scripts/reproduce_profile_f.sh        # full 1,600-run matrix (~3 h)
./scripts/reproduce_figure4.sh          # Figure 4 reconstruction
./scripts/reproduce_egress.sh figure4   # egress-gated Symphony
```

Full details: `ns3/docs/reproduction.md`. The saved outputs used by this project are in `ns3/results/submission/`, and their summaries are in [`../results/`](../results/).
