# GPR55 figure index

[Main manuscript](GPR55_Manuscript_Final.md) · [Supplementary information](Supplementary_Information.md)

<a id="figure-1"></a>

## Figure 1. GPR55 complex with engineered miniGα13

[Manuscript caption](GPR55_Manuscript_Final.md#figure-1)

[PNG](figures/Figure_01_GPR55_miniG13_complex.png) · [TIFF](figures/Figure_01_GPR55_miniG13_complex.tif) · [SVG](figures/Figure_01_GPR55_miniG13_complex.svg)

AM251-bound GPR55 complex from PDB 8ZX5, containing engineered miniGα13 together with Gβ1 and Gγ2 in the deposited assembly. The structure is a template for the computational preparations; reduced interface trajectories retain receptor and miniGα13. RCSB reports 3.03 Å deposited resolution, whereas the primary publication describes the AM251 reconstruction at 3.19 Å \[[3](GPR55_Manuscript_Final.md#reference-3), [4](GPR55_Manuscript_Final.md#reference-4)\].

Sources: `E:\Thesis\Figures\fig01_entire_complex.png`

Assembly: Unchanged original molecular rendering placed on a newly labelled canvas.

<a id="figure-2"></a>

## Figure 2. Docking regions P0 P3 and PPI

[Manuscript caption](GPR55_Manuscript_Final.md#figure-2)

[PNG](figures/Figure_02_Docking_regions_P0_P3_PPI.png) · [TIFF](figures/Figure_02_Docking_regions_P0_P3_PPI.tif) · [SVG](figures/Figure_02_Docking_regions_P0_P3_PPI.svg)

Molecular views of the three docking regions: A, orthosteric pocket P0; B, candidate extracellular region P3; C, candidate intracellular receptor–miniGα13 interface PPI. These depictions do not establish allosteric function. Exact saved grid centres and dimensions are reported in Methods. The views reuse the original source renderings.

Sources: `E:\Thesis\Figures\fig02_P0_binding_pocket.png`; `E:\Thesis\Figures\fig02_P3_binding_pocket.png`; `E:\Thesis\Figures\fig02_Interface_binding_pocket.png`

Assembly: Unchanged original molecular rendering placed on a newly labelled canvas.

<a id="figure-3"></a>

## Figure 3. Chemical structures of AM251 and screened compounds

[Manuscript caption](GPR55_Manuscript_Final.md#figure-3)

[PNG](figures/Figure_03_Ligand_chemical_structures.png) · [TIFF](figures/Figure_03_Ligand_chemical_structures.tif) · [SVG](figures/Figure_03_Ligand_chemical_structures.svg)

Two-dimensional depictions of AM251 and the nine screened compounds selected for simulation, generated from the retained SDF structures with RDKit \[[16](GPR55_Manuscript_Final.md#reference-16)\]. Numeric identifiers are PubChem compound identifiers as used in the project; CHEMBL432162 retains its ChEMBL identifier. Depictions preserve supplied connectivity and stereochemical assignments; they are chemical structures rather than docking-pose images.

Sources: `E:\Thesis\_PUBLICATION_PACKAGE\submission\ligand_inputs\AM251_pubchem_2125.sdf`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\ligand_inputs\compound_11569386_3d.sdf`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\ligand_inputs\compound_76358219_3d.sdf`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\ligand_inputs\compound_5505049_3d.sdf`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\ligand_inputs\compound_3992081_3d.sdf`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\ligand_inputs\compound_45803381_3d.sdf`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\ligand_inputs\compound_2961621_3d.sdf`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\ligand_inputs\CHEMBL432162.sdf`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\ligand_inputs\compound_92261630_3d.sdf`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\ligand_inputs\compound_121547889_3d.sdf`

Assembly: RDKit 2D depiction from verified source SDF connectivity; supplied stereochemistry retained.

<a id="figure-4"></a>

## Figure 4. Potential energy trajectories

[Manuscript caption](GPR55_Manuscript_Final.md#figure-4)

[PNG](figures/Figure_04_Potential_energy.png) · [TIFF](figures/Figure_04_Potential_energy.tif) · [SVG](figures/Figure_04_Potential_energy.svg)

Original GROMACS potential-energy XVG traces replotted over 100 ns for all twelve systems. Panels A–D show P0, E–H P3 and I–L PPI. Different total system sizes preclude comparison of absolute energies as ligand rankings. A plateau alone does not demonstrate equilibration.

Sources: `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\AM251_P0\potential_energy.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_11569386_3d_P0\potential_energy.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_76358219_3d_P0\potential_energy.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_5505049_3d_P0\potential_energy.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\AM251_P3\potential_energy.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_2961621_3d_P3\potential_energy.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_3992081_3d_P3\potential_energy.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_45803381_3d_P3\potential_energy.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\AM251_Interface\potential_energy.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\CHEMBL432162_Interface\potential_energy.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_121547889_Interface\potential_energy.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_92261630_Interface\potential_energy.xvg`

Assembly: Replotted original GROMACS XVG values; protein backbone trace only; receptor RMSF selected by reference-PDB chain and residue order.

<a id="figure-5"></a>

## Figure 5. Protein backbone RMSD

[Manuscript caption](GPR55_Manuscript_Final.md#figure-5)

[PNG](figures/Figure_05_Protein_backbone_RMSD.png) · [TIFF](figures/Figure_05_Protein_backbone_RMSD.tif) · [SVG](figures/Figure_05_Protein_backbone_RMSD.svg)

Original protein backbone RMSD XVG traces replotted for twelve systems. The ligand self-fitted RMSD overlay has been removed. Interface preparations contain additional protein components and use the original protein selection. Backbone RMSD is distinct from the receptor-aligned ligand RMSD in [Supplementary Figure S1](Supplementary_Information.md#figure-s1). Panel order matches [Figure 4](GPR55_Manuscript_Final.md#figure-4).

Sources: `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\AM251_P0\rmsd_backbone.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_11569386_3d_P0\rmsd_backbone.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_76358219_3d_P0\rmsd_backbone.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_5505049_3d_P0\rmsd_backbone.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\AM251_P3\rmsd_backbone.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_2961621_3d_P3\rmsd_backbone.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_3992081_3d_P3\rmsd_backbone.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_45803381_3d_P3\rmsd_backbone.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\AM251_Interface\rmsd_backbone.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\CHEMBL432162_Interface\rmsd_backbone.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_121547889_Interface\rmsd_backbone.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_92261630_Interface\rmsd_backbone.xvg`

Assembly: Replotted original GROMACS XVG values; protein backbone trace only; receptor RMSF selected by reference-PDB chain and residue order.

<a id="figure-6"></a>

## Figure 6. Protein radius of gyration

[Manuscript caption](GPR55_Manuscript_Final.md#figure-6)

[PNG](figures/Figure_06_Protein_radius_of_gyration.png) · [TIFF](figures/Figure_06_Protein_radius_of_gyration.tif) · [SVG](figures/Figure_06_Protein_radius_of_gyration.svg)

Protein radius of gyration from original GROMACS XVG outputs. Interface preparations include additional retained protein components and differ in size from receptor-only systems. These traces describe the selected protein assembly, not ligand affinity. Panel order matches [Figure 4](GPR55_Manuscript_Final.md#figure-4).

Sources: `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\AM251_P0\gyration.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_11569386_3d_P0\gyration.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_76358219_3d_P0\gyration.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_5505049_3d_P0\gyration.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\AM251_P3\gyration.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_2961621_3d_P3\gyration.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_3992081_3d_P3\gyration.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_45803381_3d_P3\gyration.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\AM251_Interface\gyration.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\CHEMBL432162_Interface\gyration.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_121547889_Interface\gyration.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_92261630_Interface\gyration.xvg`

Assembly: Replotted original GROMACS XVG values; protein backbone trace only; receptor RMSF selected by reference-PDB chain and residue order.

<a id="figure-7"></a>

## Figure 7. Protein solvent accessible surface area

[Manuscript caption](GPR55_Manuscript_Final.md#figure-7)

[PNG](figures/Figure_07_Protein_SASA.png) · [TIFF](figures/Figure_07_Protein_SASA.tif) · [SVG](figures/Figure_07_Protein_SASA.svg)

Protein solvent-accessible surface area from original GROMACS XVG outputs. Receptor-only and interface preparations have different protein selections and exposed areas. No common plateau is inferred. Panel order matches [Figure 4](GPR55_Manuscript_Final.md#figure-4).

Sources: `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\AM251_P0\sasa.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_11569386_3d_P0\sasa.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_76358219_3d_P0\sasa.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_5505049_3d_P0\sasa.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\AM251_P3\sasa.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_2961621_3d_P3\sasa.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_3992081_3d_P3\sasa.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_45803381_3d_P3\sasa.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\AM251_Interface\sasa.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\CHEMBL432162_Interface\sasa.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_121547889_Interface\sasa.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_92261630_Interface\sasa.xvg`

Assembly: Replotted original GROMACS XVG values; protein backbone trace only; receptor RMSF selected by reference-PDB chain and residue order.

<a id="figure-8"></a>

## Figure 8. Receptor backbone RMSF

[Manuscript caption](GPR55_Manuscript_Final.md#figure-8)

[PNG](figures/Figure_08_Receptor_backbone_RMSF.png) · [TIFF](figures/Figure_08_Receptor_backbone_RMSF.tif) · [SVG](figures/Figure_08_Receptor_backbone_RMSF.svg)

Per-residue GPR55 backbone RMSF from the original GROMACS outputs. Reference-PDB chain and residue order identify receptor residues 15–294, including the receptor segment of interface traces. These are backbone residue averages, not a newly calculated Cα-only analysis. Panel order matches [Figure 4](GPR55_Manuscript_Final.md#figure-4).

Sources: `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\AM251_P0\rmsf_residues.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_11569386_3d_P0\rmsf_residues.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_76358219_3d_P0\rmsf_residues.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_5505049_3d_P0\rmsf_residues.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\AM251_P3\rmsf_residues.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_2961621_3d_P3\rmsf_residues.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_3992081_3d_P3\rmsf_residues.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_45803381_3d_P3\rmsf_residues.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\AM251_Interface\rmsf_residues.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\CHEMBL432162_Interface\rmsf_residues.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_121547889_Interface\rmsf_residues.xvg`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\descriptor_inputs\compound_92261630_Interface\rmsf_residues.xvg`

Assembly: Replotted original GROMACS XVG values; protein backbone trace only; receptor RMSF selected by reference-PDB chain and residue order.

<a id="figure-9"></a>

## Figure 9. Minimum protein ligand heavy atom distance

[Manuscript caption](GPR55_Manuscript_Final.md#figure-9)

[PNG](figures/Figure_09_Minimum_protein_ligand_distance.png) · [TIFF](figures/Figure_09_Minimum_protein_ligand_distance.tif) · [SVG](figures/Figure_09_Minimum_protein_ligand_distance.svg)

Minimum protein–ligand heavy-atom distances recalculated with matching reduced trajectories, topologies and periodic boundary conditions. All protein components in each reduced complex are included. Panels A–D show P0, E–H P3 and I–L PPI. The dashed 0.35 nm line is a geometric reference rather than a dissociation criterion. Six systems begin without a contact within 0.6 nm.

Sources: `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\AM251_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_11569386_3d_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_76358219_3d_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_5505049_3d_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\AM251_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_2961621_3d_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_3992081_3d_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_45803381_3d_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\AM251_Interface\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\CHEMBL432162_Interface\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_121547889_Interface\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_92261630_Interface\corrected_metrics.csv`

Assembly: Replotted corrected matched-atom trajectories; full saved-frame series; definitions in analysis report and caption.

<a id="figure-10"></a>

## Figure 10. Protein ligand atom pair contacts

[Manuscript caption](GPR55_Manuscript_Final.md#figure-10)

[PNG](figures/Figure_10_Protein_ligand_atom_pair_contacts.png) · [TIFF](figures/Figure_10_Protein_ligand_atom_pair_contacts.tif) · [SVG](figures/Figure_10_Protein_ligand_atom_pair_contacts.svg)

Recalculated protein–ligand atom-pair counts below 0.6 nm. Explicit hydrogen atoms are included, and multiple pairs involving the same residue are counted separately. These are atom-pair counts, not residue contacts or binding energies. Panel order matches [Figure 9](GPR55_Manuscript_Final.md#figure-9).

Sources: `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\AM251_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_11569386_3d_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_76358219_3d_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_5505049_3d_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\AM251_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_2961621_3d_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_3992081_3d_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_45803381_3d_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\AM251_Interface\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\CHEMBL432162_Interface\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_121547889_Interface\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_92261630_Interface\corrected_metrics.csv`

Assembly: Replotted corrected matched-atom trajectories; full saved-frame series; definitions in analysis report and caption.

<a id="figure-11"></a>

## Figure 11. Protein ligand hydrogen bonds

[Manuscript caption](GPR55_Manuscript_Final.md#figure-11)

[PNG](figures/Figure_11_Protein_ligand_hydrogen_bonds.png) · [TIFF](figures/Figure_11_Protein_ligand_hydrogen_bonds.tif) · [SVG](figures/Figure_11_Protein_ligand_hydrogen_bonds.svg)

Recalculated protein–ligand hydrogen-bond counts. Each typed donor–hydrogen–acceptor triplet requires donor–acceptor distance <0.35 nm, hydrogen–acceptor distance <0.25 nm and donor–hydrogen–acceptor angle >150°. Traces use every saved frame without smoothing. Chemical typing rules are given in Methods and supplementary code. Panel order matches [Figure 9](GPR55_Manuscript_Final.md#figure-9).

Sources: `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\AM251_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_11569386_3d_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_76358219_3d_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_5505049_3d_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\AM251_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_2961621_3d_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_3992081_3d_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_45803381_3d_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\AM251_Interface\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\CHEMBL432162_Interface\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_121547889_Interface\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_92261630_Interface\corrected_metrics.csv`

Assembly: Replotted corrected matched-atom trajectories; full saved-frame series; definitions in analysis report and caption.

<a id="figure-12"></a>

## Figure 12. Ligand configurations during molecular dynamics

[Manuscript caption](GPR55_Manuscript_Final.md#figure-12)

[PNG](figures/Figure_12_Ligand_configurations.png) · [TIFF](figures/Figure_12_Ligand_configurations.tif) · [SVG](figures/Figure_12_Ligand_configurations.svg)

Ligand configurations extracted from the retained trajectories at 0, 25, 50, 75 and 100 ns for A, AM251 P0; B, 11569386 P0; C, 76358219 P0; D, 2961621 P3. Grey lines show the first-frame receptor Cα trace. Ligand heavy-atom bonds use time-dependent colours. Coordinates use molecular reconstruction, periodic-image placement near the initial receptor region and receptor Cα fitting to the first frame. These views do not prove continuous site residence.

Sources: `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\AM251_P0\complex.xtc`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\AM251_P0\COM.prmtop`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\AM251_P0\complex_ref.pdb`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_11569386_3d_P0\complex.xtc`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_11569386_3d_P0\COM.prmtop`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_11569386_3d_P0\complex_ref.pdb`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_76358219_3d_P0\complex.xtc`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_76358219_3d_P0\COM.prmtop`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_76358219_3d_P0\complex_ref.pdb`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_2961621_3d_P3\complex.xtc`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_2961621_3d_P3\COM.prmtop`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_2961621_3d_P3\complex_ref.pdb`

Assembly: Regenerated from matching reduced production trajectories; receptor CA fit to first frame; ligand molecular reconstruction and periodic-image placement.

<a id="figure-13"></a>

## Figure 13. Receptor dynamic cross correlations

[Manuscript caption](GPR55_Manuscript_Final.md#figure-13)

[PNG](figures/Figure_13_Receptor_dynamic_cross_correlations.png) · [TIFF](figures/Figure_13_Receptor_dynamic_cross_correlations.tif) · [SVG](figures/Figure_13_Receptor_dynamic_cross_correlations.svg)

Recomputed GPR55 Cα displacement correlation matrices for A, AM251 P0; B, 11569386 P0; C, 76358219 P0; D, 2961621 P3. Each trajectory is fitted to its first frame. Red indicates positive correlation and blue negative correlation on a common −1 to +1 scale. Correlation does not establish receptor activation or inhibition.

Sources: `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\AM251_P0\complex.xtc`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\AM251_P0\COM.prmtop`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\AM251_P0\complex_ref.pdb`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_11569386_3d_P0\complex.xtc`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_11569386_3d_P0\COM.prmtop`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_11569386_3d_P0\complex_ref.pdb`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_76358219_3d_P0\complex.xtc`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_76358219_3d_P0\COM.prmtop`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_76358219_3d_P0\complex_ref.pdb`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_2961621_3d_P3\complex.xtc`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_2961621_3d_P3\COM.prmtop`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_2961621_3d_P3\complex_ref.pdb`

Assembly: Recomputed normalised receptor CA displacement correlations after receptor fit; all saved frames.

<a id="figure-14"></a>

## Figure 14. Principal component sampling and projected energy

[Manuscript caption](GPR55_Manuscript_Final.md#figure-14)

[PNG](figures/Figure_14_PCA_projected_free_energy.png) · [TIFF](figures/Figure_14_PCA_projected_free_energy.tif) · [SVG](figures/Figure_14_PCA_projected_free_energy.svg)

Recomputed PC1–PC2 receptor conformational occupancy maps for the systems in [Figure 13](GPR55_Manuscript_Final.md#figure-13). Separate PCA bases are fitted per system. Relative projected energies use $-RT\ln\left(\frac{n}{n_{\mathrm{max}}}\right)$, 303.15 K and 30 × 30 occupancy bins; empty bins are masked. Axes cannot be compared as common reaction coordinates. These projections are not converged ligand binding free energies.

Sources: `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\AM251_P0\complex.xtc`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\AM251_P0\COM.prmtop`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\AM251_P0\complex_ref.pdb`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_11569386_3d_P0\complex.xtc`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_11569386_3d_P0\COM.prmtop`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_11569386_3d_P0\complex_ref.pdb`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_76358219_3d_P0\complex.xtc`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_76358219_3d_P0\COM.prmtop`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_76358219_3d_P0\complex_ref.pdb`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_2961621_3d_P3\complex.xtc`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_2961621_3d_P3\COM.prmtop`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\analysis_inputs\compound_2961621_3d_P3\complex_ref.pdb`

Assembly: Recomputed separate receptor CA PCA per system; 30 by 30 occupancy histogram; F=-RT ln(n/nmax), T=303.15 K; empty bins masked; no smoothing or pseudocount.

<a id="figure-15"></a>

## Figure 15. Final frame geometric interaction views

[Manuscript caption](GPR55_Manuscript_Final.md#figure-15)

[PNG](figures/Figure_15_Final_frame_geometric_contacts.png) · [TIFF](figures/Figure_15_Final_frame_geometric_contacts.tif) · [SVG](figures/Figure_15_Final_frame_geometric_contacts.svg)

Original final-frame geometric interaction views reassembled with correct compound/site labels: A, AM251 P0; B, 11569386 P0; C, 76358219 P0; D, 2961621 P3. Displayed proximity marks derive from the historical custom contact pipeline. They are not validated PLIP hydrogen bonds, interaction occupancies or pharmacophores. Numeric custom contact results are distinguished from the corrected hydrogen-bond traces in [Figure 11](GPR55_Manuscript_Final.md#figure-11).

Sources: `E:\Thesis\Figures\fig03_AM251_plip.png`; `E:\Thesis\Figures\fig03_11569386_plip.png`; `E:\Thesis\Figures\fig03_76358219_plip.png`; `E:\Thesis\Figures\fig03_2961621_plip.png`

Assembly: Unchanged original molecular rendering placed on a newly labelled canvas.

<a id="figure-16"></a>

## Figure 16. Ligand frontier molecular orbitals

[Manuscript caption](GPR55_Manuscript_Final.md#figure-16)

[PNG](figures/Figure_16_Frontier_molecular_orbitals.png) · [TIFF](figures/Figure_16_Frontier_molecular_orbitals.tif) · [SVG](figures/Figure_16_Frontier_molecular_orbitals.svg)

Original HOMO and LUMO renderings reassembled for AM251, 11569386, 76358219 and 2961621, with gaps recalculated from normally terminated ORCA outputs. Candidate calculations use B3LYP/6-31G*; AM251 uses B3LYP/def2-SVP with def2/J. The different basis sets limit direct comparisons. Orbital surfaces characterize isolated ligands rather than receptor–ligand charge transfer.

Sources: `E:\Thesis\Figures\fig05_AM251_HOMO.png`; `E:\Thesis\Figures\fig05_11569386_HOMO.png`; `E:\Thesis\Figures\fig05_76358219_HOMO.png`; `E:\Thesis\Figures\fig05_2961621_HOMO.png`; `E:\Thesis\Figures\fig05_AM251_LUMO.png`; `E:\Thesis\Figures\fig05_11569386_LUMO.png`; `E:\Thesis\Figures\fig05_76358219_LUMO.png`; `E:\Thesis\Figures\fig05_2961621_LUMO.png`

Assembly: Unchanged original molecular rendering placed on a newly labelled canvas.

<a id="figure-17"></a>

## Figure 17. Ligand electrostatic potential surfaces

[Manuscript caption](GPR55_Manuscript_Final.md#figure-17)

[PNG](figures/Figure_17_Electrostatic_potential_surfaces.png) · [TIFF](figures/Figure_17_Electrostatic_potential_surfaces.tif) · [SVG](figures/Figure_17_Electrostatic_potential_surfaces.svg)

Original molecular electrostatic potential renderings of A, AM251; B, 11569386; C, 76358219; D, 2961621. Original per-panel colour scales are retained; red and blue depict negative and positive potential. The maps describe isolated-ligand calculations with the basis choices in [Figure 16](GPR55_Manuscript_Final.md#figure-16). They do not establish charge transfer to GPR55.

Sources: `E:\Thesis\Figures\fig06_AM251_mep.png`; `E:\Thesis\Figures\fig06_11569386_mep.png`; `E:\Thesis\Figures\fig06_76358219_mep.png`; `E:\Thesis\Figures\fig06_2961621_mep.png`

Assembly: Unchanged original molecular rendering placed on a newly labelled canvas.

<a id="figure-S1"></a>

## Figure S1. Receptor-aligned ligand heavy-atom RMSD

[Manuscript caption](Supplementary_Information.md#figure-s1)

[PNG](figures/Figure_S1_Receptor_aligned_ligand_RMSD.png) · [TIFF](figures/Figure_S1_Receptor_aligned_ligand_RMSD.tif) · [SVG](figures/Figure_S1_Receptor_aligned_ligand_RMSD.svg)

Ligand heavy-atom RMSD after molecular reconstruction, periodic-image placement and GPR55 Cα alignment to the first saved frame. Panels A–D show P0, E–H P3 and I–L PPI. Ligands are not separately fitted to themselves. RMSD measures displacement relative to the initial configuration and does not by itself define dissociation.

Sources: `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\AM251_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_11569386_3d_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_76358219_3d_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_5505049_3d_P0\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\AM251_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_2961621_3d_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_3992081_3d_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_45803381_3d_P3\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\AM251_Interface\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\CHEMBL432162_Interface\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_121547889_Interface\corrected_metrics.csv`; `E:\Thesis\_PUBLICATION_PACKAGE\submission\corrected_analysis\compound_92261630_Interface\corrected_metrics.csv`

Assembly: Replotted corrected matched-atom trajectories; full saved-frame series; definitions in analysis report and caption.

