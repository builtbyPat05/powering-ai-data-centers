# Powering AI Data Centers

**What does it cost to connect 71 required sites when the other 90 locations are optional?** I led a five-person Indiana University team studying construction cost and network resilience. This repository reproduces the cost comparison on a 161-location Indiana network.

| Design | Connectivity requirement | Modeled construction |
|---|---|---:|
| Kruskal minimum spanning tree | All 161 locations | $321,506,181.61 |
| Steiner approximation | 71 required sites, optional intermediate nodes | $317,399,274.68 |
| Difference | Different design requirements | **$4,106,906.93** |

The savings come from relaxing the connectivity requirement. Neither result represents a utility quote, a completed build or a guarantee of electrical reliability.

## Reproduce the comparison

Python 3.11+, standard library only. Run from the repository root.

```sh
python compare.py
python -m unittest discover -s tests
```

[The algorithm](src/steiner.py) finds shortest paths between required sites, builds a spanning tree over those distances, expands the paths back into the original graph, removes cycles and trims optional leaves. Shared segments count once. The Kou–Markowsky–Berman method is an approximation. Tests check costs, terminal reachability, shared paths, invalid inputs and disconnected sites.

## What the data represents

[network.json](network.json) preserves project edge weights and required sites using anonymous node IDs. Existing transmission connections carry zero incremental cost. Candidate links use straight-line distances at an assumed $1 million per kilometer. The model omits capacity, terrain, real routing and power flow.

Team inputs included DOE/LBNL OpenEI transmission data, EIA Form 860 plant data, Census ACS 2020–24 table B01003, 2024 Census Gazetteer coordinates and the IM3 Open Source Data Center Atlas (2026.02.09). This snapshot reproduces the algorithm stage only.

## Contributions

Patrick Taylor · project management, repository setup, Steiner approximation, tests and comparison integration. The IU team included Shiva Saravanan, Tunak Nayak, Luke Sundquist and Ethan Deatrick, covering baseline algorithms, data modeling, visualization and evaluation. This public edition uses a standalone Kruskal implementation, anonymized graph export and additional regression checks prepared with AI coding assistance. The team's separate reliability study is outside this reproduction.
