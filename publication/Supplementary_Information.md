# GPR55 supplementary information

[Main manuscript](GPR55_Manuscript_Final.md) · [Figure index](Figure_Index.md)

The supplementary records define corrected interaction metrics and distinguish executed production settings from mutable saved MDP files. These records support interpretation of the retained trajectories and do not repair initial ligand placement or replace full production inputs.

<a id="table-s1"></a>

## Table S1 Corrected trajectory interaction metrics

| Compound and site | Frames | Mean minimum heavy-atom distance (nm) | Mean atom-pair count (<0.6 nm) | Mean hydrogen bonds | Final ligand RMSD (nm) | Initial contact pocket defined |
| --- | --- | --- | --- | --- | --- | --- |
| AM251 (PPI) | 1001 | 0.338 | 789.50 | 0.004 | 0.406 | Yes |
| AM251 (P0) | 1001 | 0.297 | 2168.20 | 0.558 | 0.325 | Yes |
| AM251 (P3) | 1001 | 0.825 | 275.35 | 0.016 | 8.480 | No |
| CHEMBL432162 (PPI) | 2001 | 1.152 | 560.57 | 0.049 | 10.331 | No |
| 11569386 (P0) | 1001 | 0.318 | 1367.01 | 0.106 | 0.521 | Yes |
| 121547889 (PPI) | 1001 | 1.798 | 172.98 | 0.064 | 8.833 | No |
| 2961621 (P3) | 1001 | 0.331 | 430.95 | 0.003 | 1.125 | Yes |
| 3992081 (P3) | 1001 | 0.765 | 1.68 | 0.000 | 1.751 | No |
| 45803381 (P3) | 1001 | 1.411 | 0.00 | 0.000 | 0.565 | No |
| 5505049 (P0) | 1001 | 0.308 | 607.18 | 0.391 | 0.784 | Yes |
| 76358219 (P0) | 1001 | 0.306 | 1316.75 | 0.092 | 0.334 | Yes |
| 92261630 (PPI) | 2001 | 2.678 | 6.59 | 0.005 | 10.239 | No |

<a id="table-s2"></a>

## Table S2 Executed production settings and observed frame spacing

| Compound and site | Executed timestep (fs) | Trajectory frames | Saved frame spacing (ps) | Temperature (K) |
| --- | --- | --- | --- | --- |
| AM251 (PPI) | 4 | 1001 | 100 | 303.15 |
| AM251 (P0) | 4 | 1001 | 100 | 303.15 |
| AM251 (P3) | 4 | 1001 | 100 | 303.15 |
| CHEMBL432162 (PPI) | 2 | 2001 | 50 | 303.15 |
| 11569386 (P0) | 4 | 1001 | 100 | 303.15 |
| 121547889 (PPI) | 4 | 1001 | 100 | 303.15 |
| 2961621 (P3) | 2 | 1001 | 100 | 303.15 |
| 3992081 (P3) | 2 | 1001 | 100 | 303.15 |
| 45803381 (P3) | 2 | 1001 | 100 | 303.15 |
| 5505049 (P0) | 4 | 1001 | 100 | 303.15 |
| 76358219 (P0) | 4 | 1001 | 100 | 303.15 |
| 92261630 (PPI) | 2 | 2001 | 50 | 303.15 |

<a id="figure-s1"></a>

## Figure S1. Receptor-aligned ligand heavy-atom RMSD

![Figure S1. Receptor-aligned ligand heavy-atom RMSD](figures/Figure_S1_Receptor_aligned_ligand_RMSD.png)

Ligand heavy-atom RMSD after molecular reconstruction, periodic-image placement and GPR55 Cα alignment to the first saved frame. Panels A–D show P0, E–H P3 and I–L PPI. Ligands are not separately fitted to themselves. RMSD measures displacement relative to the initial configuration and does not by itself define dissociation.

Initial-pocket and hydrogen-bond definitions follow the main Methods. Independent numerical checks passed for the first, middle and final frames of all twelve systems.
