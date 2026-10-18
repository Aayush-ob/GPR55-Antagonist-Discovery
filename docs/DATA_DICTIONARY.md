# Corrected trajectory data dictionary

Each system in `data/derived/` has `corrected_metrics.csv` and `summary.json`. The CSV rows represent every saved production frame; the twelve files contain 14,012 frames in total.

| Column | Meaning |
|---|---|
| time_ns | Saved production time in nanoseconds |
| minimum_all_atoms_nm | Minimum intermolecular protein–ligand distance including hydrogens |
| minimum_heavy_atoms_nm | Minimum distance excluding hydrogen atoms |
| minimum_receptor_heavy_nm | Minimum heavy-atom distance to GPR55 only |
| atom_pairs_lt_0p6nm | Protein–ligand atom pairs below 0.6 nm, including hydrogen |
| atom_pairs_lt_0p35nm | Protein–ligand atom pairs below 0.35 nm |
| contacted_protein_residues_lt_0p6nm | Distinct protein residues with a ligand heavy-atom contact below 0.6 nm |
| initial_pocket_heavy_pairs_lt_0p6nm | Heavy-atom contacts to residues defining the initial pocket |
| hydrogen_bonds | Chemically typed intermolecular donor–H–acceptor triplets meeting all criteria |
| receptor_fitted_ligand_heavy_rmsd_nm | Ligand heavy-atom RMSD after GPR55 Cα alignment to the initial frame |
| ligand_centroid_displacement_nm | Ligand centroid displacement after the same alignment |

Periodic boundary conditions are applied. Hydrogen bonds require donor–acceptor distance <0.35 nm, hydrogen–acceptor distance <0.25 nm and donor–hydrogen–acceptor angle >150°. Details of atom typing and graph mapping are recorded in the script and each system summary. RMSD and an initial pocket-contact failure do not independently establish a pharmacological binding mechanism.

Summary standard deviations use the saved frames (sample SD); they do not represent independent simulation replicas. Source SHA-256 values identify reduced analysis inputs, which are not included here.
