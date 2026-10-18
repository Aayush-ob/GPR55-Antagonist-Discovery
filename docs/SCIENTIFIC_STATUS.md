# Scientific status and interpretation

The current manuscript reorganises thesis-derived research into an article and corrects selected analyses using the retained simulation outputs. This repository is intended to make that distinction traceable.

- Docking values order the selected simulation cohort; they do not necessarily identify the highest-scoring compounds across the complete library.
- Endpoint results are MM/GBSA estimates. The 8.76 kcal/mol P0 difference favours AM251. The 0.70 kcal/mol P3 difference is unresolved by these single trajectories and their frame-level standard deviations.
- Six systems begin without a protein–ligand heavy-atom contact below 0.6 nm. Corrected analysis cannot repair those starting configurations.
- Atom-pair counts include explicit hydrogens and multiple pairs involving a residue. They are not residue-contact counts or binding energies.
- Hydrogen-bond counts use chemical donor/acceptor typing and explicit distance and angle criteria. Historical geometric proximity labels are not validated PLIP hydrogen bonds.
- PCA maps use separate bases for each system and report occupancy-derived projected energies. They are not converged ligand binding free energies.
- Four-femtosecond production runs with ligand hydrogen masses of 1.008 Da require review of full production inputs and constraints. Protein hydrogen repartitioning alone does not establish integration validity.
- Unequal physical MM/GBSA sampling windows, incomplete force-field and cached-docking provenance, and the absent experimental-reference redocking benchmark remain disclosed limitations.
- DFT calculations use different basis sets for AM251 and candidates. Isolated-ligand electronic descriptors do not establish receptor charge transfer, affinity or pharmacological function.

The manuscript and repository do not establish antagonism, experimental binding, receptor selectivity or anticancer efficacy. Author scientific review remains necessary before journal submission. Public access does not constitute scientific validation.
