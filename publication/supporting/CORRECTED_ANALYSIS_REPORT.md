# Corrected trajectory analysis: Figures 9–11

All twelve production systems were recalculated from the existing reduced complex trajectories. No MD production simulation was repeated. The inputs were copied with rclone using the explicit manifest; only the reduced trajectories, their Amber topologies, reference PDBs and ten small ligand SDFs were fetched. The 36 topology/reference/trajectory inputs total 366.277 MB. rclone copy bytes do not establish Google Drive network traffic.

The original erroneous XVG statistics in CHECKPOINT_1_FINDINGS.md remain a historical diagnostic. Use the corrected metrics below for the proposed manuscript changes. Original project files and source manuscripts remain unchanged.

## Verification

All twelve topologies and references matched trajectory atom counts and atom-name order. The ligand was identified as UNL. Chemical graph mapping from the original ligand SDF was required to preserve element, connectivity and attached-hydrogen count and to give invariant donor/acceptor identities across all valid mappings. Every receptor-fitted ligand RMSD starts at zero.

Independent periodic-distance calculations and donor–hydrogen–acceptor angle calculations passed for the first, middle and final frame of each system: 36 frame checks in independent_validation.json. Input SHA-256 hashes and atom selections are recorded in each system summary.

## Corrected results

| System | Frames | Mean minimum heavy-atom distance (nm) | Mean atom pairs <0.6 nm | Mean H-bonds | Frames with ≥1 H-bond (%) | Final ligand RMSD after receptor fit (nm) |
|---|---:|---:|---:|---:|---:|---:|
| AM251_Interface | 1001 | 0.3383 | 789.50 | 0.004 | 0.40 | 0.4056 |
| AM251_P0 | 1001 | 0.2969 | 2168.20 | 0.558 | 51.95 | 0.3253 |
| AM251_P3 | 1001 | 0.8250 | 275.35 | 0.016 | 1.60 | 8.4804 |
| CHEMBL432162_Interface | 2001 | 1.1521 | 560.57 | 0.049 | 4.55 | 10.3307 |
| compound_11569386_3d_P0 | 1001 | 0.3177 | 1367.01 | 0.106 | 10.49 | 0.5208 |
| compound_121547889_Interface | 1001 | 1.7978 | 172.98 | 0.064 | 5.89 | 8.8332 |
| compound_2961621_3d_P3 | 1001 | 0.3314 | 430.95 | 0.003 | 0.30 | 1.1252 |
| compound_3992081_3d_P3 | 1001 | 0.7646 | 1.68 | 0.000 | 0.00 | 1.7510 |
| compound_45803381_3d_P3 | 1001 | 1.4106 | 0.00 | 0.000 | 0.00 | 0.5653 |
| compound_5505049_3d_P0 | 1001 | 0.3077 | 607.18 | 0.391 | 39.06 | 0.7836 |
| compound_76358219_3d_P0 | 1001 | 0.3063 | 1316.75 | 0.092 | 9.09 | 0.3345 |
| compound_92261630_Interface | 2001 | 2.6775 | 6.59 | 0.005 | 0.55 | 10.2392 |

Means describe all saved frames including t=0, not independent replicas. Figure 9 includes all retained proteins; receptor-only distances are also saved. Atom-pair counts include hydrogen atoms and depend on ligand size, so they are not residue counts or affinity measurements. Hydrogen-bond counts distinguish donor-H-acceptor triplets.

## Pocket-retention inspection

The initial pocket comprises protein residues with a ligand heavy-atom contact below 0.6 nm in the first frame. The table reports intervals of at least 1 ns with no remaining heavy-atom contact below 0.6 nm to any of those initial residues, plus ligand centroid displacement in a receptor-fixed frame. These are operational geometric indicators. They do not, by themselves, prove dissociation, non-binding, receptor modulation or experimental affinity. Periodic boxes and ligand-image choices also limit interpretation of large excursions.

| System | Maximum ligand RMSD (nm) | Final centroid displacement (nm) | Intervals with loss of initial-pocket contacts ≥1 ns |
|---|---:|---:|---|
| AM251_Interface | 0.7566 | 0.3337 | None detected |
| AM251_P0 | 0.4882 | 0.2688 | None detected |
| AM251_P3 | 9.1825 | 8.4628 | Undefined: no initial protein contact <0.6 nm |
| CHEMBL432162_Interface | 12.2781 | 10.3028 | Undefined: no initial protein contact <0.6 nm |
| compound_11569386_3d_P0 | 0.6500 | 0.3547 | None detected |
| compound_121547889_Interface | 13.1185 | 8.8134 | Undefined: no initial protein contact <0.6 nm |
| compound_2961621_3d_P3 | 1.5990 | 0.9238 | 55.60–57.00 ns |
| compound_3992081_3d_P3 | 2.0016 | 1.7114 | Undefined: no initial protein contact <0.6 nm |
| compound_45803381_3d_P3 | 1.4256 | 0.3311 | Undefined: no initial protein contact <0.6 nm |
| compound_5505049_3d_P0 | 0.9945 | 0.6501 | None detected |
| compound_76358219_3d_P0 | 0.4284 | 0.1975 | None detected |
| compound_92261630_Interface | 17.3629 | 10.2306 | Undefined: no initial protein contact <0.6 nm |

Contact with some initial-pocket residue does not guarantee preservation of the initial pose. Ligand RMSD, centroid displacement and residue-level contacts should be considered together. Crossing 0.35 nm in minimum distance is not used as a universal escape rule.

## Proposed Methods replacement

**Before:** Trajectory processing applied periodic-boundary corrections and protein-based structural fitting before analysis with GROMACS and MDAnalysis [27,28,29]. Reported descriptors include receptor Cα RMSD and RMSF, radius of gyration, solvent-accessible surface area, protein-ligand minimum distance, hydrogen bonds, and a contact count using a 0.6 nm cutoff. These descriptors assess structural fluctuations and geometrical proximity during finite trajectories; stable values alone do not demonstrate equilibrium convergence or a particular pharmacological mechanism.

**After:** Trajectory-dependent interactions were recalculated from reduced protein–ligand trajectories with their matching Amber topologies and reference structures. Atom counts, atom-name ordering and ligand connectivity were verified before analysis. Protein–ligand minimum heavy-atom distances and atom-pair contacts below 0.6 nm were calculated with periodic boundaries. Hydrogen bonds were counted between chemically assigned ligand donors/acceptors and protein donor/acceptor groups using donor–acceptor distance <0.35 nm, hydrogen–acceptor distance <0.25 nm and donor–hydrogen–acceptor angle >150°. Ligand heavy-atom RMSD was calculated after molecular reconstruction, periodic-image placement and receptor Cα alignment to the first frame. The complete saved trajectories were analysed without subsampling. Detailed chemical typing, thresholds and frame-check validation are supplied with the scripts.

## Proposed figure captions

**Fig. 9.** Minimum protein–ligand heavy-atom distance during the twelve production trajectories, recalculated with matched topology, trajectory and atom selections under periodic boundary conditions. Panels show P0, P3 and interface systems. All retained protein components are included; receptor-only distances are available in the accompanying data. The dashed 0.35 nm line is a geometric reference, not a binding or dissociation criterion.

**Fig. 10.** Protein–ligand atom-pair contacts within 0.6 nm during the twelve production trajectories. Counts include explicit hydrogen atoms, and multiple atom pairs involving the same residue are counted separately. These values are not counts of contacting residues and do not measure binding affinity.

**Fig. 11.** Protein–ligand hydrogen-bond counts during the twelve production trajectories. A bond requires a typed donor with an explicitly bonded hydrogen, a typed acceptor, donor–acceptor distance <0.35 nm, hydrogen–acceptor distance <0.25 nm and donor–hydrogen–acceptor angle >150°. Distinct donor–hydrogen–acceptor triplets are counted separately. All frames are shown without smoothing; chemical definitions and selections are documented in the accompanying analysis script.

**Supplementary figure.** Ligand heavy-atom RMSD after alignment of receptor Cα atoms to the first trajectory frame, with molecular reconstruction and periodic-image handling before fitting. Ligand coordinates are transformed using the receptor fit and are not independently fitted.

## Manuscript interpretation

The earlier contact and hydrogen-bond claims must be replaced using the system-specific values in the corrected results table. A universal claim that every ligand remained continuously bound is not warranted by the original analyses. No MM/GBSA endpoint value has been changed by this correction, and these geometric measurements must not be used to manufacture statistical superiority or pharmacological conclusions. The main P0 and P3 energy comparisons remain as reported in the Stage 1 audit.

## Outputs and exact commands

RUN_CORRECTED_ANALYSIS.ps1 runs the analysis, independent validation and plot generation. README_CORRECTED_ANALYSIS.md states the complete definitions and input-transfer route. Figures are 600 dpi PNG plus SVG, with smaller preview PNGs. Per-system corrected_metrics.csv and summary.json contain the complete numerical results and input hashes.

## Sources for software definitions

[RDKit descriptor source](https://github.com/rdkit/rdkit/blob/master/Code/GraphMol/Descriptors/Lipinski.cpp) supplies the NumHBA v2.0.2 atom pattern; the analysis checks that its matched acceptor count equals the installed RDKit descriptor. The older Python helper differs for some aromatic nitrogens and is not used in final results.

[MDTraj trajectory loading](https://mdtraj.readthedocs.io/en/latest/api/generated/mdtraj.iterload.html) supports chunked trajectory reading. [MDTraj hydrogen-bond documentation](https://mdtraj.readthedocs.io/en/latest/api/generated/mdtraj.baker_hubbard.html) describes distance/angle-based criteria; this analysis uses the explicitly stated stricter angle criterion and separately documented chemical typing rather than calling the default Baker–Hubbard function.

## Status

The nine novel ligand structures agree with screening SMILES in connectivity and charge, although stereochemical assignments are not identical for every structure. RDKit and the SwissADME CSV give different acceptor counts for 76358219 (7 versus 6), 3992081 (5 versus 4) and 2961621 (3 versus 4). These are retained as source/definition differences; Table 6 must identify its prediction source. The trajectory analysis uses the explicit atom typing documented here. See ligand_identity_crosscheck.json.

This corrects the requested trajectory analyses and provides reviewable figure/caption proposals. It does not certify unresolved historic docking settings, missing screening-ledger rows, Kabsch execution logs or an experimental-pose redocking RMSD. No clean manuscript, journal submission or publication was produced.

## First and final production-frame proximity

| System | First minimum heavy-atom distance (nm) | Final minimum heavy-atom distance (nm) | Initial contact-defined pocket |
|---|---:|---:|---|
| AM251_Interface | 0.3267 | 0.3495 | Defined |
| AM251_P0 | 0.2685 | 0.2774 | Defined |
| AM251_P3 | 2.8798 | 0.3630 | Undefined: no contact <0.6 nm |
| CHEMBL432162_Interface | 4.4316 | 0.3373 | Undefined: no contact <0.6 nm |
| compound_11569386_3d_P0 | 0.3510 | 0.3143 | Defined |
| compound_121547889_Interface | 4.3862 | 2.2279 | Undefined: no contact <0.6 nm |
| compound_2961621_3d_P3 | 0.3302 | 0.3076 | Defined |
| compound_3992081_3d_P3 | 0.6525 | 0.8609 | Undefined: no contact <0.6 nm |
| compound_45803381_3d_P3 | 1.6045 | 1.3998 | Undefined: no contact <0.6 nm |
| compound_5505049_3d_P0 | 0.2819 | 0.3093 | Defined |
| compound_76358219_3d_P0 | 0.3148 | 0.3035 | Defined |
| compound_92261630_Interface | 2.7065 | 3.9304 | Undefined: no contact <0.6 nm |

A trajectory that starts without protein contact cannot demonstrate departure from an initially occupied pocket during the recorded production window. Later approach to the protein does not establish occupation of the intended docking site. The production trajectories alone cannot determine whether separation happened during preparation/equilibration or arose from the starting placement.

