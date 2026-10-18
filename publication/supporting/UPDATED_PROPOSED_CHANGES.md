# Updated before/after proposals after trajectory recalculation

These entries supersede the provisional Methods/results and Figures 9–11 withdrawal notices in the earlier PROPOSED_CHANGES.md. Other Stage 1 proposals remain available there. No full clean manuscript has been created.

## U01: Trajectory processing applied

**Before (audited V2)**

Trajectory processing applied periodic-boundary corrections and protein-based structural fitting before analysis with GROMACS and MDAnalysis [27,28,29]. Reported descriptors include receptor Cα RMSD and RMSF, radius of gyration, solvent-accessible surface area, protein-ligand minimum distance, hydrogen bonds, and a contact count using a 0.6 nm cutoff. These descriptors assess structural fluctuations and geometrical proximity during finite trajectories; stable values alone do not demonstrate equilibrium convergence or a particular pharmacological mechanism.

**After (proposed)**

Protein–ligand interactions were recalculated from reduced trajectories with matching Amber topologies and reference structures after verifying atom counts, atom ordering and ligand connectivity. Minimum heavy-atom distances and atom-pair contacts within 0.6 nm were evaluated with periodic boundary conditions. Hydrogen bonds required an explicitly bonded donor–hydrogen pair, a chemically assigned acceptor, donor–acceptor distance <0.35 nm, hydrogen–acceptor distance <0.25 nm and donor–hydrogen–acceptor angle >150°. Ligand features used the RDKit NumHBA v2.0.2 and NumHBD v2.0.1 atom definitions applied to the original ligand SDFs; protein acceptor/donor rules are documented with the analysis. Ligand heavy-atom RMSD was evaluated after molecular reconstruction, periodic-image placement and receptor Cα fitting to the first frame. Every saved production frame was analysed, without subsampling. Independent numerical checks of distances, contact counts, angles and receptor-fit RMSD were performed on the first, middle and final frame of every system.

**Evidence**

Corrected matching atom selections and explicit hydrogen-bond geometry; all-system validation in independent_validation.json.

## U02: An initial, uncorrected AM251 ligand placement

**Before (audited V2)**

An initial, uncorrected AM251 ligand placement gave a reported 7.685 nm RMSD and was excluded from the production comparisons. Subsequent placement correction was applied to the production systems. Minimum-distance and contact measurements were used to inspect geometric proximity (Figs. 9 to 12). The original report describes persistent receptor proximity for prioritized P0 and P3 ligands; these observations support continued interaction within the simulated time window, without establishing an experimental affinity or binding mechanism.

**After (proposed)**

The corrected analysis included 14,012 saved frames across twelve production systems. System-level mean minimum protein–ligand heavy-atom distances ranged from 0.297 to 2.678 nm, mean atom-pair counts below 0.6 nm from 0.00 to 2168.20, and mean hydrogen-bond counts under the stated criteria from 0.000 to 0.558 (Figs. 9–11). 6 systems had no protein–ligand heavy-atom contact below 0.6 nm in their first saved production frame; an initially occupied contact pocket could therefore not be defined for those cases. For compound 2961621, contacts to all initial-pocket residues were absent over the sampled interval 55.6–57.0 ns. These observations distinguish whole-protein proximity from retention of an initial pose and do not support a universal claim of continuous binding. The production trajectories alone cannot establish whether initial separation occurred during preparation/equilibration. Per-system traces, selections and geometric definitions are supplied with the analysis.

**Evidence**

Replace unsupported continuous-proximity narrative with measured results from corrected_metrics.csv and explicit starting-contact limits. No failed-run data used.

## U03: **Fig. 9.**

**Before (audited V2)**

**Fig. 9.** Minimum protein–ligand heavy-atom distance over 100 ns for the twelve production systems. Visual inspection of the thesis figure reveals excursions above 0.35 nm in multiple traces, notably for the AM251 P3 placement and some interface candidates. A blanket assertion of continuous close contact is therefore unsupported. The separate uncorrected AM251 placement must not be described as a plotted production-system trace unless included in the final figure.

**After (proposed)**

**Fig. 9.** Minimum protein–ligand heavy-atom distance during the twelve production trajectories, recalculated with matched topology, trajectory and atom selections under periodic boundary conditions. All protein components retained in each reduced complex are included; receptor-only distances are supplied separately. Panels A–D show P0 systems, E–H P3 systems and I–L interface systems. The dashed 0.35 nm line is a geometric reference, not a dissociation criterion.

**Evidence**

Corrected all-system trajectories and generating scripts; interim withdrawal notices in the earlier change log are superseded.

## U04: **Fig. 10.**

**Before (audited V2)**

**Fig. 10.** Reported protein–ligand contact-count traces over 100 ns. The values displayed in the thesis figure are substantially higher than the 30–55 contact range stated in the manuscript text. Contact definition, whether atom pairs or residue contacts were counted, and ordinate scaling must be verified against the generating scripts before quantitative interpretation.

**After (proposed)**

**Fig. 10.** Protein–ligand atom-pair contacts below 0.6 nm during the twelve production trajectories. Counts include explicit hydrogen atoms and count multiple pairs involving the same residue separately. These values are not residue counts or binding-affinity measurements. Panel ordering matches Fig. 9.

**Evidence**

Corrected all-system trajectories and generating scripts; interim withdrawal notices in the earlier change log are superseded.

## U05: **Fig. 11.**

**Before (audited V2)**

**Fig. 11.** Reported ligand–protein hydrogen-bond traces from the thesis. The ordinate magnitudes shown in the embedded plots are incompatible with the low mean counts stated in the accompanying prose. The analysis scripts and plot data must be checked to establish what was counted before hydrogen-bond occupancy or persistence can be claimed.

**After (proposed)**

**Fig. 11.** Protein–ligand hydrogen-bond counts during the twelve production trajectories. A bond requires a typed donor with a bonded hydrogen, a typed acceptor, donor–acceptor distance <0.35 nm, hydrogen–acceptor distance <0.25 nm and donor–hydrogen–acceptor angle >150°. Each donor–hydrogen–acceptor triplet is counted separately. Traces use the complete saved trajectories without smoothing. Chemical typing rules are supplied with the analysis, and panel ordering matches Fig. 9.

**Evidence**

Corrected all-system trajectories and generating scripts; interim withdrawal notices in the earlier change log are superseded.

## U06: This study was developed from

**Before (audited V2)**

This study was developed from the author's final-year B.Tech. research project at Amity University Chhattisgarh, Raipur, India. The author acknowledges Dr. Anju Meshram for institutional facilitation of the project. The acknowledgement does not imply authorship or endorsement of the conclusions.

**After (proposed)**

This project was performed at Amity Institute of Biotechnology, Amity University Chhattisgarh, Raipur, India.

**Evidence**

Already approved by the author in this chat.

## Starting-contact cases

The following systems had no initial protein–ligand heavy-atom contact below 0.6 nm. Their later whole-protein proximity cannot establish residence at the intended docking site:

- AM251_P3
- CHEMBL432162_Interface
- compound_121547889_Interface
- compound_3992081_3d_P3
- compound_45803381_3d_P3
- compound_92261630_Interface

The actual output numbers remain computational measurements. No MM/GBSA result, experimental binding claim or statistical-superiority claim has been manufactured from this recalculation.
