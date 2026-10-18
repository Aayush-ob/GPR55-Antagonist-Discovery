# Structure-Based Virtual Screening and Molecular Dynamics Reprioritisation of Candidate GPR55 Ligands at Three Receptor Sites

**Author:** Ayush Kumar Dewangan

**Affiliation (where the research was conducted):** Amity Institute of Biotechnology, Amity University Chhattisgarh, Raipur, India

**Corresponding author email:** ayushd9275@gmail.com

**Keywords:** GPR55; virtual screening; molecular dynamics; MM/GBSA; molecular docking; ligand prioritisation

## Abstract

GPR55 is implicated in cancer-associated signalling, but docking-based candidate selection requires evaluation beyond docking scores. A reported library of 10,940 compounds was screened at the orthosteric pocket P0, a candidate extracellular region P3 and the intracellular interface of the AM251-bound GPR55 complex with engineered miniGα13 (PDB 8ZX5). Nine selected compounds and three AM251 reference placements were examined in twelve 100 ns membrane simulations. Endpoint molecular mechanics/generalised Born surface area (MM/GBSA) estimates used 51 frames per system. At P0, AM251 was more favourable than compound 11569386 (−35.06 ± 4.33 versus −26.30 ± 1.94 kcal/mol). At P3, compound 2961621 gave −7.42 ± 2.42 kcal/mol versus −6.72 ± 2.40 kcal/mol for AM251; this 0.70 kcal/mol difference does not establish superiority. Two higher-ranked P3 docking candidates returned near-zero positive estimates. Matched-atom reanalysis of 14,012 production frames found that six systems lacked a protein–ligand heavy-atom contact within 0.6 nm in the first saved frame, limiting interpretation of intended-site residence and site-specific endpoint comparisons. Electronic descriptors were obtained for four ligands, with a different basis set for AM251. The results support conditional computational prioritisation and illustrate disagreement between docking and endpoint rankings. They do not establish binding affinity, receptor modulation or anticancer activity.

## Introduction

GPR55 is a class A G protein-coupled receptor whose signalling has been investigated in pancreatic and breast cancer models. Experimental studies report effects of receptor expression or inhibition on proliferation and tumour responses, including changes in gemcitabine sensitivity in pancreatic cancer models \[[1](#reference-1), [2](#reference-2)\]. These observations motivate ligand discovery, but a predicted receptor interaction should not be conflated with demonstrated inhibition of GPR55 signalling or antitumour activity.

Ligand recognition by GPR55 has become more accessible to structure-based analysis following the determination of experimental receptor structures. The AM251-bound structure was deposited as PDB 8ZX5 on 13 June 2024 and released on 13 November 2024. RCSB lists 3.03 Å as the deposited resolution, whereas the accompanying structural paper describes the AM251-bound reconstruction at 3.19 Å \[[3](#reference-3), [4](#reference-4)\]. The experimental complex contains an engineered miniGα13 construct rather than unmodified full-length Gα13. Xia et al. characterised ligand recognition and G13 coupling in the AM251- and lysophosphatidylinositol-bound receptor structures \[[3](#reference-3)\]. Their study describes AM251 as an agonist of GPR55 under the reported signalling conditions, although it is an antagonist at the cannabinoid CB1 receptor. AM251 is therefore used here as a structurally characterised GPR55-active reference, not as evidence that a docked compound is an antagonist. Claff et al. separately resolved GPR55 complexes with lipid and synthetic agonists, adding structural evidence on ligand recognition and receptor activation \[[5](#reference-5)\].

Docking scores are useful for ranking poses during virtual screening, but they do not directly measure experimental affinities. Their accuracy depends on the receptor conformation, treatment of protonation and solvation, and representation of ligand and receptor flexibility \[[6](#reference-6), [7](#reference-7)\]. Endpoint molecular mechanics and implicit-solvent calculations also have important limitations, yet can offer a second, differently parameterised estimate for triaging docking hits \[[8](#reference-8), [9](#reference-9)\]. The present work compares these two ranking approaches at three receptor regions: the orthosteric transmembrane pocket (P0), a proposed extracellular pocket (P3), and a candidate site near the intracellular GPR55–miniGα13 protein–protein interface (PPI). The latter two are proposed computational binding regions; whether ligand occupancy modulates the receptor has not been established experimentally.

The study combines screening of 10,940 compounds, predicted physicochemical and toxicity filters, 100 ns membrane-embedded molecular dynamics (MD) simulations of twelve ligand–receptor systems, MM/GBSA energy decomposition, and density functional theory (DFT) calculations for a selected subset. Its principal question is whether the most favourable docking candidates remain prioritised when examined using trajectory-based estimates and interaction analysis. The resulting candidates are proposed for experimental evaluation rather than identified as confirmed antagonists, allosteric modulators, or anticancer drugs.

## Materials and Methods

### Computational Environment

Initial preprocessing, virtual screening, absorption, distribution, metabolism, excretion and toxicity (ADMET) profiling, trajectory analysis, and DFT calculations were performed on a local workstation (12th Gen Intel Core i5-12500H, 2.50 GHz, 16 GB DDR5 RAM, Ubuntu 22.04.2 LTS via WSL2). Production MD simulations for P0 and P3 complexes (~62,000–63,000 atoms) were run locally using an NVIDIA RTX 3050 GPU (4 GB GDDR6). Interface (PPI) simulations (~225,000 atoms) were executed on NVIDIA T4 GPU instances via Kaggle Notebooks. High-throughput screening was parallelised on a Google Cloud Platform Compute Engine instance (e2-standard-8; 8 vCPUs, 32 GB RAM). Primary software packages are listed in [Table 1](#table-1).

### Target Preparation

The AM251-bound human GPR55 complex with engineered miniGα13 (PDB 8ZX5) supplied the structural template ([Figure 1](#figure-1)) \[[3](#reference-3), [4](#reference-4)\]. Its prepared receptor retains author-chain R residues 15–294, with 2,151 ATOM coordinates matching the deposited CIF. Receptor-only analysis renames this chain A; reduced interface analysis contains miniGα13 as chain A and receptor as chain B. The deposited complex includes additional Gβ1 and Gγ2 components, whereas the retained reduced interface trajectories contain receptor and miniGα13. CHARMM-GUI preparation included receptor processing and reported protonation treatment \[[10](#reference-10), [11](#reference-11)\]; docking inputs were converted with AutoDock Tools \[[12](#reference-12)\]. The experimental AM251 pose supplies a potential redocking reference, but a root-mean-square deviation (RMSD) from the experimental reference pose was not documented.

### Binding Site Identification and Docking Grid Definition

Three regions were considered ([Figure 2](#figure-2)): the orthosteric transmembrane pocket P0, candidate extracellular region P3 and intracellular receptor–miniGα13 interface PPI. Saved Python docking scripts specify grid centres of (110.02, 111.68, 81.10), (105.58, 102.05, 107.35) and (112.678, 92.605, 112.545) Å, with cubic dimensions of 22, 20 and 25 Å, respectively \[[12](#reference-12)\]. A separate stage-one shell script uses alternative grids, so the saved settings do not establish a unique execution history for every docking job. P3 and PPI are computationally proposed regions without demonstrated allosteric modulation or G protein uncoupling.

### Compound Library Assembly and Ligand Preparation

Project records describe a drug-like library of 10,940 compounds assembled from ChEMBL34 \[[13](#reference-13)\] and PubChem \[[14](#reference-14)\] after Lipinski filtering of 34,660 raw entries (MW ≤ 500 Da, logP ≤ 5, HBD ≤ 5, HBA ≤ 10) \[[15](#reference-15)\]. These initial library counts were not reconstructed from every original record. Reported ligand preparation used RDKit ETKDGv3 conformers \[[16](#reference-16)\], MMFF94 minimisation \[[17](#reference-17)\], Gasteiger charges \[[18](#reference-18)\] and PDBQT conversion. AM251 was prepared as a reference at each region. The ten retained SDF structures were used for chemical depictions ([Figure 3](#figure-3)); the nine candidate structures match screening SMILES connectivity and formal charge, with some SDF stereochemical assignments more specific than the CSV SMILES. Only the P0 AM251 pose has an experimental structural reference; P3 and PPI placements are computational comparators.

### High-Throughput Virtual Screening Protocol

AutoDock Vina 1.2.5 was reported for screening \[[6](#reference-6), [7](#reference-7)\]. Saved Python scripts pass sequential exhaustiveness values of 8, 16 and 64, with five output modes at stage two and fifteen modes and a 4 kcal/mol energy range at stage three. The stage-three script prints an inconsistent 32/nine-mode banner and permits cached-output reuse. The constants establish intended settings, but the executed settings of all historical cached jobs cannot be verified from the code alone. The log records 571 candidate ligands and 723 planned site-associated jobs; the final CSV contains 372 result rows (169 P0, 87 P3 and 116 interface). These are distinct counting units, and 372 rows are not presented as a verified accepted-hit count ([Table 2](#table-2)).


<a id="table-1"></a>

### Table 1 Software and Computational Tools



| Software | Version | Application |
| --- | --- | --- |
| AutoDock Vina | 1.2.5 | Molecular docking and virtual screening |
| AutoDock Tools (ADT) | 1.5.7 | Grid box preparation, receptor PDBQT formatting |
| RDKit | 2023.09 reported; 2026.09.1 reanalysis | 3D conformer generation (ETKDGv3), MMFF94 minimisation |
| GROMACS | 2025.4 | All-atom molecular dynamics simulations |
| CHARMM-GUI | Web server | Membrane system construction, PDB preprocessing |
| ACPYPE / AmberTools | Exact historical build unrecorded | GAFF2 parameterisation, AM1-BCC charges |
| gmx_MMPBSA | 1.6.1 | MM/GBSA binding free energy calculation |
| MDAnalysis | 2.x reported | Original analyses and placement scripts |
| MDTraj | 1.11.2 | Corrected interactions and receptor principal component and correlation analyses |
| ORCA | 5.0 reported | DFT optimisation, frontier orbitals and electrostatic potentials |
| SwissADME | Web server | Physicochemical and pharmacokinetic profiling |
| ADMET-AI | Web server | Toxicological profiling (98 endpoints) |
| PyMOL | 3.x reported | Structural visualisation |




<a id="table-2"></a>

### Table 2 Screening Records and Counting Units



| Step | Reported input or activity | Recorded output | Verification status |
| --- | --- | --- | --- |
| Pre-screening | 34,660 raw entries reported | 10,940 compounds reported | Complete library audit not performed |
| Stage 1 | Saved Python exhaustiveness 8 | Ranked site lists | Alternate grid script exists; execution provenance incomplete |
| Stage 2 | Saved Python exhaustiveness 16 | 571 candidates in subsequent log | Script retains up to 250 entries/site |
| Stage 3 | Saved Python exhaustiveness 64, fifteen modes | 723 planned jobs; 372 saved result rows | Hardcoded 32/nine banner; cached-job settings and missing results unresolved |
| ADMET | Reported 25 entries/site | Reported 75 site-associated entries | Input CSVs located; duplicate-site identities must be distinguished |
| MD | Nine candidates plus AM251 at three sites | Twelve production trace sets | Exact Kabsch execution count unresolved |

*The intermediate stages involve both distinct chemical structures and site-specific docking jobs. These are not interchangeable counts. No enrichment rate or hit rate is treated as externally validated without the primary screening log.*

<a id="figure-1"></a>

### Figure 1. GPR55 complex with engineered miniGα13


**Figure 1.** AM251-bound GPR55 complex from PDB 8ZX5, containing engineered miniGα13 together with Gβ1 and Gγ2 in the deposited assembly. The structure is a template for the computational preparations; reduced interface trajectories retain receptor and miniGα13. RCSB reports 3.03 Å deposited resolution, whereas the primary publication describes the AM251 reconstruction at 3.19 Å \[[3](#reference-3), [4](#reference-4)\].

[PNG](figures/Figure_01_GPR55_miniG13_complex.png) · [TIFF](figures/Figure_01_GPR55_miniG13_complex.tif) · [SVG](figures/Figure_01_GPR55_miniG13_complex.svg) · [Figure index](Figure_Index.md#figure-1)

<a id="figure-2"></a>

### Figure 2. Docking regions P0 P3 and PPI


**Figure 2.** Molecular views of the three docking regions: A, orthosteric pocket P0; B, candidate extracellular region P3; C, candidate intracellular receptor–miniGα13 interface PPI. These depictions do not establish allosteric function. Exact saved grid centres and dimensions are reported in Methods. The views reuse the original source renderings.

[PNG](figures/Figure_02_Docking_regions_P0_P3_PPI.png) · [TIFF](figures/Figure_02_Docking_regions_P0_P3_PPI.tif) · [SVG](figures/Figure_02_Docking_regions_P0_P3_PPI.svg) · [Figure index](Figure_Index.md#figure-2)

<a id="figure-3"></a>

### Figure 3. Chemical structures of AM251 and screened compounds


**Figure 3.** Two-dimensional depictions of AM251 and the nine screened compounds selected for simulation, generated from the retained SDF structures with RDKit \[[16](#reference-16)\]. Numeric identifiers are PubChem compound identifiers as used in the project; CHEMBL432162 retains its ChEMBL identifier. Depictions preserve supplied connectivity and stereochemical assignments; they are chemical structures rather than docking-pose images.

[PNG](figures/Figure_03_Ligand_chemical_structures.png) · [TIFF](figures/Figure_03_Ligand_chemical_structures.tif) · [SVG](figures/Figure_03_Ligand_chemical_structures.svg) · [Figure index](Figure_Index.md#figure-3)

### Docking Protocol Evaluation

Repeated AM251 docking calculations are retained in the validation directory. The Vina RMSD lower and upper bounds describe deviation from its best docked mode; they are not deviations from the deposited experimental ligand. A symmetry-corrected heavy-atom comparison with the cryo-EM reference pose was not documented. Docking-stage consistency and subsequent MD therefore do not validate experimental pose recovery. No redocking success rate or experimental-reference RMSD is reported.

### *In Silico* ADMET and Toxicological Profiling

SwissADME estimates were obtained for selected candidates \[[19](#reference-19)\], and ADMET-AI probabilities informed operational triage \[[20](#reference-20)\]. Predicted Ames mutagenicity or human ether-à-go-go-related gene (hERG) channel inhibition probability above 0.60 was used as an exclusion rule. Nine candidates, three per region, were selected for MD. This model threshold is not a clinical safety criterion. Drug-induced liver injury (DILI), cytochrome P450 (CYP) and transport predictions were retained as liabilities for later evaluation. Site-matched prediction rows and input SMILES are identified in the supplementary evidence.

### Ligand Topology Generation

Ligand topologies were generated using ACPYPE \[[21](#reference-21)\], reported GAFF2 parameters \[[22](#reference-22)\] and AM1-BCC charges \[[23](#reference-23)\]. GROMACS coordinate and topology files were retained with the project. Matching ligand connectivity, element identity and hydrogen counts were verified between the reduced analysis topology and the original SDF structures before interaction reanalysis. The GAFF reference describes the force-field family; the exact GAFF2 parameter files remain part of the topology provenance needed for reproduction.

### Membrane System Construction

CHARMM-GUI Membrane Builder supplied POPC membrane systems with explicit TIP3P water and reported 0.15 M NaCl \[[10](#reference-10), [24](#reference-24), [25](#reference-25)\]. P0 and P3 simulations included the membrane receptor and approximately 62,000–63,000 atoms; interface simulations used larger preparations of approximately 225,000 atoms. Reported component assignments are summarised in [Table 3](#table-3). Protein/lipid CHARMM and separately generated ligand parameters require explicit force-field combination rules; complete production topology include files are needed to reproduce those rules. Reduced analysis complexes omit solvent and lipids, and interface complexes retain only receptor and miniGα13.

### Ligand Placement and Coordinate Superposition

A local coordinate-placement procedure addressed reference-frame differences between docked ligands and oriented membrane receptors. It used Cα-based Kabsch superposition \[[26](#reference-26)\], transfer of the rotation and translation to the ligand, RDKit heavy-atom matching \[[16](#reference-16)\], and MDAnalysis-based removal of waters within a reported 1.8 Å clearance \[[27](#reference-27), [28](#reference-28)\]. Seven post-orientation corrected coordinate artefacts were located, but the retained artefacts do not establish the previously stated exact count of eleven corrected systems. Twelve production systems are retained. Because several first production frames lack ligand–protein contact, this procedure cannot be assumed to have established a valid bound starting pose in every case.

### Molecular Dynamics Simulation Protocol

Twelve production trajectories cover 0–100 ns, comprising nine candidate systems and three AM251 placements. GROMACS 2025.4 was used \[[29](#reference-29)\]. The reported preparation schedule contains energy minimisation and six restrained stages ([Table 4](#table-4)). Saved settings specify 303.15 K, 1 bar, velocity-rescaling temperature coupling \[[30](#reference-30)\] and stochastic cell-rescaling pressure coupling \[[31](#reference-31)\]. Executed production logs record 4 fs steps for AM251 at all sites, all three P0 candidates and interface compound 121547889; 2 fs steps were used for the three P3 candidates, CHEMBL432162 and interface compound 92261630. Reduced Amber topologies contain protein hydrogen masses of 3.024 Da and ligand hydrogen masses of 1.008 Da. Thus mass repartitioning is evident for the protein but is not assumed for every ligand \[[32](#reference-32)\]. PME and LINCS were reported \[[33](#reference-33), [34](#reference-34)\]. Saved frame spacing is 100 ps for ten systems and 50 ps for CHEMBL432162 and 92261630 at PPI. System-specific logs, trace counts and topology limitations are listed in [Supplementary Table S2](Supplementary_Information.md#table-s2).


<a id="table-3"></a>

### Table 3 Force Field Assignments for All System Components



| Component | Force Field |
| --- | --- |
| Protein | CHARMM36m \[[35](#reference-35)\], as reported |
| POPC lipid | CHARMM lipid parameters; exact files require confirmation |
| Ligands | GAFF2 with AM1-BCC charges \[[21](#reference-21), [22](#reference-22), [23](#reference-23)\] |
| Water | Explicit TIP3P \[[25](#reference-25)\] |
| Ions | Reported Na⁺/Cl⁻ model; exact parameter set requires confirmation |




<a id="table-4"></a>

### Table 4 Reported Six-Stage NVT/NPT Equilibration Protocol



| Stage | Ensemble | Duration | Timestep | Restraint (kJ·mol⁻¹·nm⁻²) |
| --- | --- | --- | --- | --- |
| Step 6.1 | NVT | 500 ps | 1 fs | 4,000 |
| Step 6.2 | NVT | 500 ps | 1 fs | 2,000 |
| Step 6.3 | NPT | 500 ps | 2 fs | 1,000 |
| Step 6.4 | NPT | 500 ps | 2 fs | 500 |
| Step 6.5 | NPT | 500 ps | 2 fs | 200 |
| Step 6.6 | NPT | 500 ps | 2 fs | 50 |



### Post-Simulation Trajectory Analysis

Original protein descriptor XVG outputs were replotted for potential energy, backbone RMSD, radius of gyration, solvent-accessible surface area (SASA) and per-residue backbone root-mean-square fluctuation (RMSF) ([Figure 4](#figure-4), [Figure 5](#figure-5), [Figure 6](#figure-6), [Figure 7](#figure-7), [Figure 8](#figure-8)). Protein descriptors for interface preparations include the retained protein components of the original selection; receptor RMSF was isolated by mapping the XVG residue order to the 280-residue GPR55 chain in the reference PDB. These descriptors report finite-trajectory fluctuations and do not establish equilibrium convergence or ligand affinity.

Protein–ligand interactions were recalculated from matching reduced XTC trajectories, Amber topologies and reference PDBs after verifying atom ordering and ligand connectivity. MDTraj 1.11.2 \[[36](#reference-36)\], RDKit 2026.09.1 \[[16](#reference-16)\], NumPy 2.5.3 and SciPy 1.18.1 were used. Minimum heavy-atom distances and atom-pair contacts below 0.6 nm used periodic boundary conditions. Hydrogen bonds required a bonded donor–hydrogen pair, a typed acceptor, donor–acceptor distance <0.35 nm, hydrogen–acceptor distance <0.25 nm and donor–hydrogen–acceptor angle >150°. Ligand features followed RDKit NumHBA v2.0.2 and NumHBD v2.0.1 definitions; protein acceptors comprised oxygen atoms other than protonated carboxylic oxygen, together with unprotonated histidine ring nitrogens, and protein donors were N/O/S atoms bonded to hydrogen. Distinct donor–hydrogen–acceptor triplets were counted. Ligand heavy-atom RMSD used molecular reconstruction, periodic-image placement and receptor Cα fitting to the first frame ([Supplementary Figure S1](Supplementary_Information.md#figure-s1)). All saved frames were analysed. Independent first/middle/final-frame checks in all twelve systems reproduced distances, contact counts, angles and receptor-fit RMSD. Code assistance used ChatGPT (OpenAI); analysis definitions and numerical outputs were explicitly checked.

For four selected receptor-only systems, Cα coordinates of GPR55 residues 15–294 were reconstructed and fitted to the first frame. Dynamic cross-correlation matrix (DCCM) elements were calculated as $C_{ij}=\frac{\langle\Delta\mathbf{r}_i\cdot\Delta\mathbf{r}_j\rangle}{\sqrt{\langle|\Delta\mathbf{r}_i|^2\rangle\langle|\Delta\mathbf{r}_j|^2\rangle}}$. The displacement vectors are measured relative to each atom’s trajectory mean, and angle brackets denote averages over saved frames. Principal component analysis (PCA) was performed separately for each system by singular-value decomposition of mean-centred aligned coordinates. A 30 × 30 histogram of PC1 and PC2 defined $F=-RT\ln\left(\frac{n}{n_{\mathrm{max}}}\right)$ at 303.15 K. The occupancy ratio compares each occupied bin with the most populated bin, and R denotes the molar gas constant; empty bins were masked without pseudocounts or smoothing. This replaces the original 310 K post-processing scale. Independent principal-component bases prevent direct coordinate-by-coordinate comparisons across systems. These are receptor conformational projections rather than ligand binding free energies or tests of receptor activation. Molecular renderings used PyMOL \[[37](#reference-37)\].

### Final Frame Geometric Interaction Profiling

A retained custom MDAnalysis script summarised final-frame contacts using atom names beginning with C within 4.0 Å, retaining the shortest contact per residue. Its N/O/S/F polar-proximity search used a 3.5 Å cutoff without a donor–hydrogen–acceptor angle, sometimes estimating hydrogen distance. C* patterns can also include chlorine atom names. These historical geometric assignments are distinguished from chemically validated PLIP interactions \[[38](#reference-38)\] and from the newly calculated time-resolved hydrogen bonds. They describe individual configurations and do not establish interaction persistence.

### Binding Free Energy (MM/GBSA) Calculation

Endpoint energy components were calculated with gmx_MMPBSA 1.6.1 using generalised Born OBC2 (igb = 5) \[[8](#reference-8), [9](#reference-9)\]. All twelve raw outputs confirm 51 analysed frames. The input specifies startframe = 500, endframe = 1000 and interval = 10; these are frame indices, not common physical times across systems with different output spacing. With the retained spacing, these indices correspond approximately to 50–100 ns for 100 ps output and 25–50 ns for 50 ps output, subject to the tool frame-origin convention. Unequal physical sampling windows limit cross-system comparisons. The endpoint quantity is the sum of van der Waals, electrostatic, polar solvation and nonpolar solvation contributions:

\[\Delta G_{\mathrm{endpoint}}=\Delta E_{\mathrm{vdW}}+\Delta E_{\mathrm{elec}}+\Delta G_{\mathrm{GB}}+\Delta G_{\mathrm{nonpolar}}.\]

No configurational entropy correction was reported. Therefore the numerical results are described as endpoint MM/GBSA estimates, not experimental free energies, and no direct conversion to dissociation constants is attempted. Standard deviations in the supplied tables describe variation among sampled frames and do not by themselves represent statistical uncertainty between independent simulation replicates. Comparative estimates within each site are interpreted cautiously.

### Density Functional Theory (DFT) Analysis

ORCA single-point inputs and normally terminated outputs were inspected \[[39](#reference-39), [40](#reference-40)\]. B3LYP \[[41](#reference-41), [42](#reference-42)\] with 6-31G* \[[43](#reference-43)\] was used for compounds 11569386, 76358219 and 2961621; AM251 used B3LYP/def2-SVP with def2/J \[[44](#reference-44)\], including its retained optimisation input. All four single-point inputs specify charge 0 and multiplicity 1. Descriptors were recalculated from the highest occupied molecular orbital (HOMO) and lowest unoccupied molecular orbital (LUMO) energies: $\mathrm{gap}=E_{\mathrm{LUMO}}-E_{\mathrm{HOMO}}$, hardness $\eta=\frac{\mathrm{gap}}{2}$, softness $\sigma=\frac{1}{2\eta}$, and electrophilicity $\omega=\frac{\left[\frac{E_{\mathrm{HOMO}}+E_{\mathrm{LUMO}}}{2}\right]^2}{2\eta}$ \[[45](#reference-45), [46](#reference-46)\]. Isolated-ligand descriptors obtained with different basis sets are not directly comparable measures of binding or activity.

## Results

### High-Throughput Virtual Screening

The documented initial library contains 10,940 compounds, and the final-stage CSV retains 372 site-associated results ([Table 2](#table-2)). [Table 5](#table-5) orders only the nine compounds selected for MD within their site cohorts; it does not identify the globally highest-scoring library compounds. At P0, compound 11569386 scored −12.3 kcal/mol compared with −9.8 kcal/mol for AM251. This more favourable docking score was not preserved by endpoint MM/GBSA.

### Predicted Physicochemical and Toxicity Properties

The original SwissADME CSV supports the nine candidate entries in [Table 6](#table-6); compound 76358219 has six hydrogen-bond acceptors and predicted low gastrointestinal absorption. The AM251 SwissADME prediction row was not recovered and is omitted from that prediction table. Source and descriptor definitions matter: modern RDKit acceptor counts differ for some structures, so they do not replace the SwissADME output. All nine selected candidates fall below the operational 0.60 Ames/hERG threshold, while DILI probabilities range from 0.758 to 0.992 ([Table 7](#table-7)). These are model predictions and do not establish safety.

### Molecular Dynamics Descriptors

The original GROMACS protein descriptor outputs were replotted without the invalid ligand RMSD overlay ([Figure 4](#figure-4), [Figure 5](#figure-5), [Figure 6](#figure-6), [Figure 7](#figure-7), [Figure 8](#figure-8)). The receptor-only systems and the larger interface preparations have different energy, size and exposed-area scales. Backbone RMSD is reported separately from ligand displacement. Residue ordering was checked before selecting the receptor-only RMSF segment of interface outputs. No common plateau or receptor inactivation is inferred from these traces.

Matched-atom interaction analysis covered 14,012 saved frames across twelve systems ([Figure 9](#figure-9), [Figure 10](#figure-10), [Figure 11](#figure-11); [Supplementary Table S1](Supplementary_Information.md#table-s1)). Mean minimum protein–ligand heavy-atom distances ranged from 0.297 to 2.678 nm, mean atom-pair counts below 0.6 nm ranged from 0 to 2,168.20, and mean hydrogen-bond counts ranged from 0 to 0.558 under the stated chemical and angular criteria. Six systems lacked a heavy-atom contact below 0.6 nm in their first saved production frame: AM251 (P3), CHEMBL432162 (PPI), 121547889 (PPI), 3992081 (P3), 45803381 (P3), 92261630 (PPI). These starting separations prevent an initially occupied contact pocket from being defined and limit intended-site comparisons. Production data alone do not identify when the separation arose. Compound 2961621 lost all contacts to its initial pocket residues during 55.6–57.0 ns; that finite contact loss does not establish irreversible dissociation. Receptor-aligned ligand configurations ([Figure 12](#figure-12)) and RMSD ([Supplementary Figure S1](Supplementary_Information.md#figure-s1)) distinguish ligand displacement from whole-protein proximity.

Recomputed receptor dynamic cross correlations and separate-system PC1–PC2 occupancy maps are shown in [Figure 13](#figure-13) and [Figure 14](#figure-14). The maps summarise sampled receptor displacement correlations and conformations under the stated finite-trajectory definitions. Their axes are independently derived for each system and are not common reaction coordinates. These analyses do not establish antagonist activity, receptor inactivation or a converged binding free-energy landscape.


<a id="table-5"></a>

### Table 5 Site-Specific Docking Scores for the Selected MD Candidates (AutoDock Vina)



| Order within selected cohort | Compound ID | Target Site | Vina Score (kcal/mol) | Selected for MD |
| --- | --- | --- | --- | --- |
| Reference | AM251 | P0 | −9.8 | Yes (reference) |
| 1 | **11569386** | P0 (Orthosteric) | **−12.3** | Yes |
| 2 | 76358219 | P0 (Orthosteric) | −11.1 | Yes |
| 3 | 5505049 | P0 (Orthosteric) | −11.1 | Yes |
| Reference | AM251 | P3 | −8.1 | Yes (reference) |
| 1 | **3992081** | P3 (candidate region) | −8.5 | Yes |
| 2 | 45803381 | P3 (candidate region) | −8.2 | Yes |
| 3 | **2961621** | P3 (candidate region) | −8.1 | Yes |
| Reference | AM251 | PPI | −8.4 | Yes (reference) |
| 1 | CHEMBL432162 | PPI (Interface) | −9.6 | Yes |
| 2 | 92261630 | PPI (Interface) | −9.1 | Yes |
| 3 | 121547889 | PPI (Interface) | −8.6 | Yes |

*Ordering applies only to compounds selected for MD. Other recorded orthosteric entries include 124138019 (−11.4 kcal/mol) and 73952742 (−11.3 kcal/mol), ahead of selected compound 76358219. Selection and global docking rank are different quantities.*


<a id="table-6"></a>

### Table 6 Reported Physicochemical and Pharmacokinetic Estimates for the Selected Compounds



| Compound | Site | MW (Da) | Consensus logP | HBD | HBA | TPSA (Å²) | Predicted GI absorption | Predicted BBB permeation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 11569386 | P0 | 488.88 | 3.62 | 1 | 6 | 108.36 | High | No |
| 76358219 | P0 | 412.42 | 2.04 | 4 | 6 | 149.94 | Low | No |
| 5505049 | P0 | 456.92 | 4.52 | 0 | 4 | 58.97 | High | Yes |
| 3992081 | P3 | 369.38 | 1.99 | 2 | 4 | 108.03 | High | No |
| 45803381 | P3 | 338.36 | 1.82 | 2 | 4 | 76.66 | High | No |
| 2961621 | P3 | 375.39 | 4.14 | 0 | 4 | 46.61 | High | Yes |
| CHEMBL432162 | PPI | 411.46 | 3.20 | 1 | 6 | 100.55 | High | No |
| 92261630 | PPI | 386.40 | 1.91 | 1 | 4 | 83.55 | High | No |
| 121547889 | PPI | 381.47 | 2.51 | 1 | 4 | 82.43 | High | No |

*Values reproduce the site-matched original SwissADME CSV. Compound 76358219 has six acceptors under that source definition. AM251 predictions are omitted because its raw row was not recovered. MW, molecular weight; HBD, hydrogen-bond donors; HBA, hydrogen-bond acceptors; TPSA, topological polar surface area; GI, gastrointestinal; BBB, blood–brain barrier. GI absorption and BBB permeation are predictions, not measurements of transport.*


<a id="table-7"></a>

### Table 7 ADMET-AI Toxicological Profiles: Final MD Candidate Panel



| Compound | Target Site | Ames probability | hERG probability | DILI probability | Status |
| --- | --- | --- | --- | --- | --- |
| **11569386** | P0 | 0.062 | 0.485 | 0.992 | Below screening threshold |
| 76358219 | P0 | 0.532 | 0.518 | 0.982 | Below screening threshold |
| 5505049 | P0 | 0.433 | 0.493 | 0.974 | Below screening threshold |
| **3992081** | P3 | 0.077 | 0.289 | 0.979 | Below screening threshold |
| 45803381 | P3 | 0.114 | 0.407 | 0.758 | Below screening threshold |
| **2961621** | P3 | 0.182 | 0.287 | 0.931 | Below screening threshold |
| CHEMBL432162 | PPI | 0.282 | 0.559 | 0.931 | Below screening threshold |
| 92261630 | PPI | 0.283 | 0.074 | 0.917 | Below screening threshold |
| 121547889 | PPI | 0.097 | 0.417 | 0.764 | Below screening threshold |

*The 0.60 threshold applies only to Ames mutagenicity and hERG inhibition predictions. DILI denotes drug-induced liver injury. DILI probabilities are retained as predicted liabilities; no entry is classified as safe.*

<a id="figure-4"></a>

### Figure 4. Potential energy trajectories


**Figure 4.** Original GROMACS potential-energy XVG traces replotted over 100 ns for all twelve systems. Panels A–D show P0, E–H P3 and I–L PPI. Different total system sizes preclude comparison of absolute energies as ligand rankings. A plateau alone does not demonstrate equilibration.

[PNG](figures/Figure_04_Potential_energy.png) · [TIFF](figures/Figure_04_Potential_energy.tif) · [SVG](figures/Figure_04_Potential_energy.svg) · [Figure index](Figure_Index.md#figure-4)

<a id="figure-5"></a>

### Figure 5. Protein backbone RMSD


**Figure 5.** Original protein backbone RMSD XVG traces replotted for twelve systems. The ligand self-fitted RMSD overlay has been removed. Interface preparations contain additional protein components and use the original protein selection. Backbone RMSD is distinct from the receptor-aligned ligand RMSD in [Supplementary Figure S1](Supplementary_Information.md#figure-s1). Panel order matches [Figure 4](#figure-4).

[PNG](figures/Figure_05_Protein_backbone_RMSD.png) · [TIFF](figures/Figure_05_Protein_backbone_RMSD.tif) · [SVG](figures/Figure_05_Protein_backbone_RMSD.svg) · [Figure index](Figure_Index.md#figure-5)

<a id="figure-6"></a>

### Figure 6. Protein radius of gyration


**Figure 6.** Protein radius of gyration from original GROMACS XVG outputs. Interface preparations include additional retained protein components and differ in size from receptor-only systems. These traces describe the selected protein assembly, not ligand affinity. Panel order matches [Figure 4](#figure-4).

[PNG](figures/Figure_06_Protein_radius_of_gyration.png) · [TIFF](figures/Figure_06_Protein_radius_of_gyration.tif) · [SVG](figures/Figure_06_Protein_radius_of_gyration.svg) · [Figure index](Figure_Index.md#figure-6)

<a id="figure-7"></a>

### Figure 7. Protein solvent accessible surface area


**Figure 7.** Protein solvent-accessible surface area from original GROMACS XVG outputs. Receptor-only and interface preparations have different protein selections and exposed areas. No common plateau is inferred. Panel order matches [Figure 4](#figure-4).

[PNG](figures/Figure_07_Protein_SASA.png) · [TIFF](figures/Figure_07_Protein_SASA.tif) · [SVG](figures/Figure_07_Protein_SASA.svg) · [Figure index](Figure_Index.md#figure-7)

<a id="figure-8"></a>

### Figure 8. Receptor backbone RMSF


**Figure 8.** Per-residue GPR55 backbone RMSF from the original GROMACS outputs. Reference-PDB chain and residue order identify receptor residues 15–294, including the receptor segment of interface traces. These are backbone residue averages, not a newly calculated Cα-only analysis. Panel order matches [Figure 4](#figure-4).

[PNG](figures/Figure_08_Receptor_backbone_RMSF.png) · [TIFF](figures/Figure_08_Receptor_backbone_RMSF.tif) · [SVG](figures/Figure_08_Receptor_backbone_RMSF.svg) · [Figure index](Figure_Index.md#figure-8)

<a id="figure-9"></a>

### Figure 9. Minimum protein ligand heavy atom distance


**Figure 9.** Minimum protein–ligand heavy-atom distances recalculated with matching reduced trajectories, topologies and periodic boundary conditions. All protein components in each reduced complex are included. Panels A–D show P0, E–H P3 and I–L PPI. The dashed 0.35 nm line is a geometric reference rather than a dissociation criterion. Six systems begin without a contact within 0.6 nm.

[PNG](figures/Figure_09_Minimum_protein_ligand_distance.png) · [TIFF](figures/Figure_09_Minimum_protein_ligand_distance.tif) · [SVG](figures/Figure_09_Minimum_protein_ligand_distance.svg) · [Figure index](Figure_Index.md#figure-9)

<a id="figure-10"></a>

### Figure 10. Protein ligand atom pair contacts


**Figure 10.** Recalculated protein–ligand atom-pair counts below 0.6 nm. Explicit hydrogen atoms are included, and multiple pairs involving the same residue are counted separately. These are atom-pair counts, not residue contacts or binding energies. Panel order matches [Figure 9](#figure-9).

[PNG](figures/Figure_10_Protein_ligand_atom_pair_contacts.png) · [TIFF](figures/Figure_10_Protein_ligand_atom_pair_contacts.tif) · [SVG](figures/Figure_10_Protein_ligand_atom_pair_contacts.svg) · [Figure index](Figure_Index.md#figure-10)

<a id="figure-11"></a>

### Figure 11. Protein ligand hydrogen bonds


**Figure 11.** Recalculated protein–ligand hydrogen-bond counts. Each typed donor–hydrogen–acceptor triplet requires donor–acceptor distance <0.35 nm, hydrogen–acceptor distance <0.25 nm and donor–hydrogen–acceptor angle >150°. Traces use every saved frame without smoothing. Chemical typing rules are given in Methods and supplementary code. Panel order matches [Figure 9](#figure-9).

[PNG](figures/Figure_11_Protein_ligand_hydrogen_bonds.png) · [TIFF](figures/Figure_11_Protein_ligand_hydrogen_bonds.tif) · [SVG](figures/Figure_11_Protein_ligand_hydrogen_bonds.svg) · [Figure index](Figure_Index.md#figure-11)

<a id="figure-12"></a>

### Figure 12. Ligand configurations during molecular dynamics


**Figure 12.** Ligand configurations extracted from the retained trajectories at 0, 25, 50, 75 and 100 ns for A, AM251 P0; B, 11569386 P0; C, 76358219 P0; D, 2961621 P3. Grey lines show the first-frame receptor Cα trace. Ligand heavy-atom bonds use time-dependent colours. Coordinates use molecular reconstruction, periodic-image placement near the initial receptor region and receptor Cα fitting to the first frame. These views do not prove continuous site residence.

[PNG](figures/Figure_12_Ligand_configurations.png) · [TIFF](figures/Figure_12_Ligand_configurations.tif) · [SVG](figures/Figure_12_Ligand_configurations.svg) · [Figure index](Figure_Index.md#figure-12)

<a id="figure-13"></a>

### Figure 13. Receptor dynamic cross correlations


**Figure 13.** Recomputed GPR55 Cα displacement correlation matrices for A, AM251 P0; B, 11569386 P0; C, 76358219 P0; D, 2961621 P3. Each trajectory is fitted to its first frame. Red indicates positive correlation and blue negative correlation on a common −1 to +1 scale. Correlation does not establish receptor activation or inhibition.

[PNG](figures/Figure_13_Receptor_dynamic_cross_correlations.png) · [TIFF](figures/Figure_13_Receptor_dynamic_cross_correlations.tif) · [SVG](figures/Figure_13_Receptor_dynamic_cross_correlations.svg) · [Figure index](Figure_Index.md#figure-13)

<a id="figure-14"></a>

### Figure 14. Principal component sampling and projected energy


**Figure 14.** Recomputed PC1–PC2 receptor conformational occupancy maps for the systems in [Figure 13](#figure-13). Separate PCA bases are fitted per system. Relative projected energies use $-RT\ln\left(\frac{n}{n_{\mathrm{max}}}\right)$, 303.15 K and 30 × 30 occupancy bins; empty bins are masked. Axes cannot be compared as common reaction coordinates. These projections are not converged ligand binding free energies.

[PNG](figures/Figure_14_PCA_projected_free_energy.png) · [TIFF](figures/Figure_14_PCA_projected_free_energy.tif) · [SVG](figures/Figure_14_PCA_projected_free_energy.svg) · [Figure index](Figure_Index.md#figure-14)

### MM/GBSA Endpoint Energy Estimates

#### Orthosteric site (P0)

AM251 had the most negative P0 endpoint MM/GBSA estimate (−35.06 ± 4.33 kcal/mol), followed by compound 11569386 (−26.30 ± 1.94 kcal/mol), compound 76358219 (−17.19 ± 2.52 kcal/mol), and compound 5505049 (−8.88 ± 1.30 kcal/mol; [Table 8](#table-8)). Thus, the reference value was 8.76 kcal/mol more negative than the best newly screened candidate, despite the latter having a more negative docking score. The reported van der Waals component was −46.58 kcal/mol for AM251 and −34.26 kcal/mol for compound 11569386. These are components of the chosen endpoint model, not direct measurements of affinity.

#### Proposed extracellular site (P3)

Docking ranked compounds 3992081 (−8.5 kcal/mol) and 45803381 (−8.2 kcal/mol) ahead of compound 2961621 (−8.1 kcal/mol). MM/GBSA changed the order: compound 2961621 yielded −7.42 ± 2.42 kcal/mol, compared with −6.72 ± 2.40 kcal/mol for AM251, +0.51 ± 0.13 kcal/mol for compound 3992081, and +0.06 ± 0.03 kcal/mol for compound 45803381 ([Table 9](#table-9)). The 0.70 kcal/mol difference between compound 2961621 and AM251 is small relative to the reported frame-level variability. No claim of statistically demonstrated superiority is made. Positive or near-zero endpoint estimates lower the priority of the other two docking hits under this specific calculation but do not prove that they cannot bind experimentally.

#### Intracellular interface region (PPI)

The reference AM251 placement gave an estimate of −13.03 ± 2.14 kcal/mol, while the three newly screened compounds returned −3.79 ± 4.94, −1.45 ± 3.81, and +0.04 ± 0.23 kcal/mol for CHEMBL432162, 121547889, and 92261630, respectively ([Table 10](#table-10)). These findings do not support prioritising the selected compounds over the reference at this modelled site. They do not show that the entire interface is intrinsically inaccessible to small molecules, nor do they demonstrate disruption of G protein coupling.


<a id="table-8"></a>

### Table 8 MM/GBSA Endpoint Components at P0 in kcal per mol



| Compound | ΔEvdW | ΔEelec | ΔGGB | ΔGnp | ΔGbind (Total) |
| --- | --- | --- | --- | --- | --- |
| AM251 (reference) | −46.58 ± 4.00 | −18.62 ± 7.86 | +35.79 ± 5.52 | −5.65 ± 0.41 | **−35.06 ± 4.33** |
| **11569386** | **−34.26 ± 2.48** | −5.14 ± 1.66 | +17.09 ± 1.80 | −3.99 ± 0.19 | **−26.30 ± 1.94** |
| 76358219 | −24.54 ± 2.90 | −8.73 ± 3.03 | +19.59 ± 2.96 | −3.51 ± 0.35 | **−17.19 ± 2.52** |
| 5505049 | −13.48 ± 1.84 | −4.30 ± 1.34 | +10.47 ± 0.79 | −1.57 ± 0.18 | **−8.88 ± 1.30** |




<a id="table-9"></a>

### Table 9 MM/GBSA Endpoint Components at the Proposed Secondary Site P3 (kcal/mol)



| Compound | Vina Score | ΔEvdW | ΔEelec | ΔGGB | ΔGnp | ΔGbind (Total) | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AM251 (reference) | −8.1 | −9.66 ± 3.14 | +0.10 ± 1.93 | +4.08 ± 2.17 | −1.24 ± 0.37 | **−6.72 ± 2.40** | Reference estimate |
| **2961621** | −8.1 | **−10.05 ± 2.52** | +0.47 ± 1.35 | +3.52 ± 1.27 | −1.36 ± 0.29 | **−7.42 ± 2.42** | Prioritised estimate |
| 45803381 | −8.2 | −0.05 ± 0.01 | +0.07 ± 0.44 | +0.04 ± 0.47 | +0.00 ± 0.00 | **+0.06 ± 0.03** | Deprioritised under MM/GBSA |
| 3992081 | −8.5 | −0.35 ± 0.18 | +1.90 ± 0.86 | −1.04 ± 0.86 | −0.00 ± 0.01 | **+0.51 ± 0.13** | Deprioritised under MM/GBSA |




<a id="table-10"></a>

### Table 10 MM/GBSA Endpoint Estimates for the Intracellular Interface Region



| Compound | Vina Score (kcal/mol) | ΔGbind (kcal/mol) | Status |
| --- | --- | --- | --- |
| AM251 (reference) | −8.4 | −13.03 ± 2.14 | Reference estimate |
| CHEMBL432162 | −9.6 | −3.79 ± 4.94 | Lower-priority estimate |
| 121547889 | −8.6 | −1.45 ± 3.81 | Lower-priority estimate |
| 92261630 | −9.1 | +0.04 ± 0.23 | Deprioritised estimate |



### Protein–Ligand Interaction Analysis

The retained custom final-frame contact summary lists six C* contact residues for AM251, six for compound 11569386, seven for compound 76358219 and two for compound 2961621 ([Table 11](#table-11); [Figure 15](#figure-15)). For compound 2961621, SER227A and TYR226A occur at 3.41 and 3.49 Å, with a separate reported SER227A polar proximity at 3.08 Å. Direct recalculation from its final PDB reproduced the two C* contacts. These single-frame historical assignments are not chemically validated hydrogen bonds, and no second extracellular loop (ECL2) assignment or persistent interaction is inferred.

### Density Functional Theory Descriptors

ORCA output energies give HOMO–LUMO gaps of 4.0835 eV for 76358219, 4.1679 eV for 11569386, 4.6958 eV for AM251 and 4.7390 eV for 2961621 ([Table 12](#table-12); [Figure 16](#figure-16)). Compound 76358219 has the smallest calculated gap. Compound 11569386 has an electrophilicity of 3.3696 eV under the stated definition. AM251 used a different basis, limiting numerical comparisons. Electrostatic surfaces depict isolated-ligand potentials ([Figure 17](#figure-17)) and do not establish charge transfer to GPR55 or pharmacological activity.

### Candidate Prioritisation

Compounds 11569386 and 76358219 are conditional P0 candidates for experimental testing. Compound 2961621 is the most favourable selected P3 candidate under the endpoint model, but its 0.70 kcal/mol difference from AM251 does not establish superiority ([Table 13](#table-13)). Initial contact failures in several comparator systems further limit site-specific ranking. AM251 remains more favourable than every selected P0 candidate under the reported MM/GBSA calculation.


<a id="table-11"></a>

### Table 11 Reported Geometric Contacts in the Final-Frame Interaction Analysis



| Compound | Reported polar proximity | Reported distance (Å) | Residues in saved custom C* contact summary |
| --- | --- | --- | --- |
| AM251 | LYS80A (reported in both directions) | 2.77 | LEU270A, PHE246A, MET274A, GLN249A, PHE169A, VAL242A (6) |
| 11569386 | None reported | Not reported | TRP146A, TRP150A, TYR157A, LEU96A, VAL149A, VAL103A (6) |
| 76358219 | SER92A | 3.31 | SER92A, TRP150A, SER153A, LEU93A, LEU96A, ILE154A, CYS99A (7) |
| 2961621 | SER227A | 3.08 | SER227A, TYR226A (2) |

These are transcribed custom geometric assignments, not independently validated PLIP interactions. The algorithm uses C* atom names, and some listed ligand atoms are labelled CL. Its reported hydrogen-bond labels are downgraded to polar proximity because chemical typing and angular tests were not enforced.


<a id="table-12"></a>

### Table 12 Computed frontier-orbital descriptors: B3LYP/6-31G* for candidates; B3LYP/def2-SVP with def2/J for AM251.



| Compound | HOMO (eV) | LUMO (eV) | Gap (eV) | Hardness (eV) | Softness (eV⁻¹) | Electrophilicity (eV) | Dipole (D) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AM251 | −6.0324 | −1.3366 | 4.6958 | 2.3479 | 0.2130 | 2.8910 | 2.6211 |
| 11569386 | −5.8315 | −1.6636 | 4.1679 | 2.0840 | 0.2399 | 3.3696 | 3.6208 |
| 2961621 | −5.8660 | −1.1270 | 4.7390 | 2.3695 | 0.2110 | 2.5798 | 3.8847 |
| 76358219 | −5.7485 | −1.6650 | 4.0835 | 2.0417 | 0.2449 | 3.3648 | 13.7656 |

$\mathrm{Gap}=L-H$; $\mathrm{hardness}=\frac{\mathrm{gap}}{2}$; $\mathrm{softness}=\frac{1}{2\times\mathrm{hardness}}$; $\mathrm{electrophilicity}=\frac{\left[\frac{H+L}{2}\right]^2}{2\times\mathrm{hardness}}$. H and L denote the HOMO and LUMO energies, respectively. Dipole moments agree with the original single-point output values.


<a id="table-13"></a>

### Table 13 Cross-Method Prioritisation Summary



| Compound | Target site | Endpoint MM/GBSA estimate (kcal/mol) | HOMO–LUMO gap (eV) | Interpretation in this study |
| --- | --- | --- | --- | --- |
| AM251 (reference) | P0 | −35.06 ± 4.33 | 4.6958 | Most negative P0 estimate; known GPR55-active structural ligand |
| 11569386 | P0 | −26.30 ± 1.94 | 4.1679 | First newly screened P0 candidate by MM/GBSA |
| 76358219 | P0 | −17.19 ± 2.52 | 4.0835 | Secondary newly screened P0 candidate |
| 5505049 | P0 | −8.88 ± 1.30 | Not calculated | Lower-priority screened P0 candidate |
| 2961621 | P3 | −7.42 ± 2.42 | 4.7390 | Most negative selected P3 estimate; difference from reference unresolved |
| AM251 (reference) | P3 | −6.72 ± 2.40 | 4.6958 | P3 reference placement |
| 45803381 | P3 | +0.06 ± 0.03 | Not calculated | Deprioritised after endpoint calculation |
| 3992081 | P3 | +0.51 ± 0.13 | Not calculated | Deprioritised after endpoint calculation |
| AM251 (reference) | PPI | −13.03 ± 2.14 | 4.6958 | Interface reference placement |
| CHEMBL432162 | PPI | −3.79 ± 4.94 | Not calculated | Lower-priority screened interface candidate |
| 121547889 | PPI | −1.45 ± 3.81 | Not calculated | Lower-priority screened interface candidate |
| 92261630 | PPI | +0.04 ± 0.23 | Not calculated | Deprioritised after endpoint calculation |

*Values are endpoint MM/GBSA mean ± reported frame-level standard deviation. No entry is classified as an experimentally validated antagonist or non-binder. Site P3 remains a putative secondary region, not a pharmacologically established allosteric site.*

<a id="figure-15"></a>

### Figure 15. Final frame geometric interaction views


**Figure 15.** Original final-frame geometric interaction views reassembled with correct compound/site labels: A, AM251 P0; B, 11569386 P0; C, 76358219 P0; D, 2961621 P3. Displayed proximity marks derive from the historical custom contact pipeline. They are not validated PLIP hydrogen bonds, interaction occupancies or pharmacophores. Numeric custom contact results are distinguished from the corrected hydrogen-bond traces in [Figure 11](#figure-11).

[PNG](figures/Figure_15_Final_frame_geometric_contacts.png) · [TIFF](figures/Figure_15_Final_frame_geometric_contacts.tif) · [SVG](figures/Figure_15_Final_frame_geometric_contacts.svg) · [Figure index](Figure_Index.md#figure-15)

<a id="figure-16"></a>

### Figure 16. Ligand frontier molecular orbitals


**Figure 16.** Original HOMO and LUMO renderings reassembled for AM251, 11569386, 76358219 and 2961621, with gaps recalculated from normally terminated ORCA outputs. Candidate calculations use B3LYP/6-31G*; AM251 uses B3LYP/def2-SVP with def2/J. The different basis sets limit direct comparisons. Orbital surfaces characterize isolated ligands rather than receptor–ligand charge transfer.

[PNG](figures/Figure_16_Frontier_molecular_orbitals.png) · [TIFF](figures/Figure_16_Frontier_molecular_orbitals.tif) · [SVG](figures/Figure_16_Frontier_molecular_orbitals.svg) · [Figure index](Figure_Index.md#figure-16)

<a id="figure-17"></a>

### Figure 17. Ligand electrostatic potential surfaces


**Figure 17.** Original molecular electrostatic potential renderings of A, AM251; B, 11569386; C, 76358219; D, 2961621. Original per-panel colour scales are retained; red and blue depict negative and positive potential. The maps describe isolated-ligand calculations with the basis choices in [Figure 16](#figure-16). They do not establish charge transfer to GPR55.

[PNG](figures/Figure_17_Electrostatic_potential_surfaces.png) · [TIFF](figures/Figure_17_Electrostatic_potential_surfaces.tif) · [SVG](figures/Figure_17_Electrostatic_potential_surfaces.svg) · [Figure index](Figure_Index.md#figure-17)

## Discussion

The principal result of this study is a change in candidate ranking between docking and trajectory-derived MM/GBSA estimates. The most favourable orthosteric docking score among the selected cohort was obtained for compound 11569386, but the AM251 reference had a more favourable endpoint estimate at that site. At P3, compound 2961621 was third in the selected docking list and first among the newly screened candidates by MM/GBSA. This comparison argues against choosing an experimental shortlist solely by docking score. It does not establish that either computational scoring method reproduces experimental binding affinities.

An important distinction concerns the role of AM251. Its deposited pose provides a structure-based reference for GPR55, and the study reports it alongside screened compounds at each site. In the primary structural report, however, AM251 activates GPR55 under the tested G13-signalling conditions \[[3](#reference-3)\]. A molecule remaining in the orthosteric pocket during simulation cannot be classified as an antagonist based on that observation alone. Likewise, a predicted contact near the extracellular loop does not demonstrate negative allosteric modulation. Receptor activity would require direct functional experiments, ideally including agonist-dependent concentration-response curves and appropriate receptor-negative controls.

The P3 rank change requires care. Endpoint estimates depend on force field, implicit solvent, receptor configuration, sampled frames and omitted configurational entropy \[[8](#reference-8), [9](#reference-9)\]. Corrected traces show that compounds 3992081 and 45803381 already lacked a contact within 0.6 nm in the first saved frame, so their near-zero estimates cannot be treated as clean comparisons between equally prepared bound poses. AM251 at P3 also starts without such a contact. The 0.70 kcal/mol comparison is unresolved by single trajectories and frame-level standard deviations. Independent replicas from verified bound configurations or stronger free-energy designs would be required for comparative affinity claims.

The physical system also limits generalisation. All receptor conformations trace back to one active-state structure. Most simulations involved an isolated GPR55 receptor embedded in a simplified POPC membrane, while the PPI systems retained the receptor–miniGα13 complex. Neither comparison reproduces the full physiological lipid composition or the ensemble of active and inactive receptor states. This matters especially when describing putative allosteric sites and receptor function. The analysis did not measure CB1 or CB2 selectivity, even though off-target pharmacology is an important consideration for compounds intended to probe GPR55.

ADMET predictions provide triage information rather than safety evidence. Candidate SwissADME values were checked against source CSV rows; the missing AM251 prediction row is left unreported. High DILI probabilities remain liabilities requiring further evaluation, not a demonstrated universal model artefact. Differences between RDKit and SwissADME acceptor counts illustrate the need to retain the actual input structures and descriptor definitions.

The interpretation of electronic descriptors also has limits. Frontier-orbital gaps and electrophilicity indices describe calculated properties of individual ligands under a chosen DFT model. They cannot demonstrate charge transfer with particular receptor residues without explicit receptor–ligand electronic calculations. In this manuscript they are presented as structural characterisation to support future design work, not as independent proof that the MM/GBSA ranking is correct.

Reproducibility limits remain. An experimental-reference AM251 redocking RMSD is absent; historical cached docking settings are incompletely traceable; full force-field combination rules and ligand mass treatment require production-input review. Some saved MDP files conflict with executed log timesteps, so log values and observed frame spacing are reported separately. The corrected proximity analysis removes invalid atom selections but cannot repair initial preparation errors or certify that endpoint frames represent the intended site. The study is therefore a conditional computational prioritisation analysis, with experimental binding, receptor selectivity and pharmacological mechanism unresolved.

## Conclusion

A three-region computational screen against GPR55 produced candidate rankings that changed under endpoint MM/GBSA analysis of 100 ns trajectories. At P0, AM251 remained more favourable than compound 11569386 (−35.06 versus −26.30 kcal/mol), a difference of 8.76 kcal/mol. At P3, compound 2961621 gave −7.42 kcal/mol versus −6.72 kcal/mol for AM251; superiority is not demonstrated. Corrected atom-matched analysis identified initial protein–ligand separation in six systems, limiting intended-site comparisons. Compounds 11569386, 76358219 and 2961621 remain candidates requiring verification from valid starting configurations and direct binding and signalling assays. Neither docking, endpoint estimates nor isolated-ligand electronic descriptors establish antagonism or anticancer efficacy.

## Funding Sources

This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.

## Acknowledgements

This project was performed at Amity Institute of Biotechnology, Amity University Chhattisgarh, Raipur, India.

## Declaration of Generative AI and AI-Assisted Technologies in the Manuscript Preparation Process

During preparation of this manuscript, the author used ChatGPT (OpenAI) and Claude (Anthropic) for language revision, organisation, consistency checks and assistance with analysis and document-generation code. The use of ChatGPT for the corrected computational workflow is described in Methods. The author is responsible for reviewing the content, code, references and conclusions and for the final submitted version.

## CRediT Authorship Contribution Statement

**Ayush Kumar Dewangan:** Conceptualization, Methodology, Software, Investigation, Data curation, Formal analysis, Visualization, Writing - original draft, Writing - review and editing.

## Declaration of Competing Interest

The author declares no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## Data Availability

The manuscript, figure files, corrected per-frame interaction metrics, system summaries, analysis definitions, source-file checksums and analysis scripts are available in the project repository at https://github.com/Aayush-ob/GPR55-Antagonist-Discovery. This repository accompanies a manuscript derived from the author’s thesis and existing project data; the thesis document is not deposited there. Full production topologies and trajectories are retained by the author and are available on reasonable request. The repository includes historical project files separately from the corrected publication package.

## References

<a id="reference-1"></a>

[1] Andradas C, Caffarel MM, Pérez-Gómez E, Salazar M, Lorente M, Velasco G, et al. The orphan G protein-coupled receptor GPR55 promotes cancer cell proliferation via ERK. Oncogene 2011;30:245–252. https://doi.org/10.1038/onc.2010.402.

<a id="reference-2"></a>

[2] Ferro R, Adamska A, Lattanzio R, Mavrommati I, Edling CE, Arifin SA, et al. GPR55 signalling promotes proliferation of pancreatic cancer cells and tumour growth in mice, and its inhibition increases effects of gemcitabine. Oncogene 2018;37:6368-6382. https://doi.org/10.1038/s41388-018-0390-1.

<a id="reference-3"></a>

[3] Xia R, Yuan Q, Wang N, Hou L, Abe J, Song J, et al. Structural insight into GPR55 ligand recognition and G-protein coupling. Cell Research 2025;35:76–79. https://doi.org/10.1038/s41422-024-01044-w.

<a id="reference-4"></a>

[4] Berman HM, Westbrook J, Feng Z, Gilliland G, Bhat TN, Weissig H, et al. The Protein Data Bank. Nucleic Acids Research 2000;28:235–242. https://doi.org/10.1093/nar/28.1.235.

<a id="reference-5"></a>

[5] Claff T, Ebenhoch R, Kley JT, Magarkar A, Nar H, Weichert D. Structural basis for lipid-mediated activation of G protein-coupled receptor GPR55. Nature Communications 2025;16:1973. https://doi.org/10.1038/s41467-025-57204-y.

<a id="reference-6"></a>

[6] Eberhardt J, Santos-Martins D, Tillack AF, Forli S. AutoDock Vina 1.2.0: New Docking Methods, Expanded Force Field, and Python Bindings. Journal of Chemical Information and Modeling 2021;61:3891-3898. https://doi.org/10.1021/acs.jcim.1c00203.

<a id="reference-7"></a>

[7] Trott O, Olson AJ. AutoDock Vina: Improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. Journal of Computational Chemistry 2010;31:455-461. https://doi.org/10.1002/jcc.21334.

<a id="reference-8"></a>

[8] Valdés-Tresanco MS, Valdés-Tresanco ME, Valiente PA, Moreno E. gmx_MMPBSA: A New Tool to Perform End-State Free Energy Calculations with GROMACS. Journal of Chemical Theory and Computation 2021;17:6281-6291. https://doi.org/10.1021/acs.jctc.1c00645.

<a id="reference-9"></a>

[9] Onufriev A, Bashford D, Case DA. Exploring protein native states and large‐scale conformational changes with a modified generalized born model. Proteins: Structure, Function, and Bioinformatics 2004;55:383-394. https://doi.org/10.1002/prot.20033.

<a id="reference-10"></a>

[10] Jo S, Kim T, Iyer VG, Im W. CHARMM‐GUI: A web‐based graphical user interface for CHARMM. Journal of Computational Chemistry 2008;29:1859-1865. https://doi.org/10.1002/jcc.20945.

<a id="reference-11"></a>

[11] Olsson MHM, Søndergaard CR, Rostkowski M, Jensen JH. PROPKA3: Consistent Treatment of Internal and Surface Residues in Empirical pKa Predictions. Journal of Chemical Theory and Computation 2011;7:525-537. https://doi.org/10.1021/ct100578z.

<a id="reference-12"></a>

[12] Morris GM, Huey R, Lindstrom W, Sanner MF, Belew RK, Goodsell DS, et al. AutoDock4 and AutoDockTools4: Automated docking with selective receptor flexibility. Journal of Computational Chemistry 2009;30:2785-2791. https://doi.org/10.1002/jcc.21256.

<a id="reference-13"></a>

[13] Mendez D, Gaulton A, Bento AP, Chambers J, De Veij M, Félix E, et al. ChEMBL: towards direct deposition of bioassay data. Nucleic Acids Research 2019;47:D930-D940. https://doi.org/10.1093/nar/gky1075.

<a id="reference-14"></a>

[14] Kim S, Chen J, Cheng T, Gindulyte A, He J, He S, et al. PubChem 2023 update. Nucleic Acids Research 2023;51:D1373-D1380. https://doi.org/10.1093/nar/gkac956.

<a id="reference-15"></a>

[15] Lipinski CA, Lombardo F, Dominy BW, Feeney PJ. Experimental and computational approaches to estimate solubility and permeability in drug discovery and development settings. Advanced Drug Delivery Reviews 1997;23:3-25. https://doi.org/10.1016/s0169-409x(96)00423-1.

<a id="reference-16"></a>

[16] RDKit. RDKit open source cheminformatics software. https://www.rdkit.org/. Accessed 17 October 2026.

<a id="reference-17"></a>

[17] Halgren TA. Merck molecular force field. I. Basis, form, scope, parameterization, and performance of MMFF94. Journal of Computational Chemistry 1996;17:490-519. https://doi.org/10.1002/(sici)1096-987x(199604)17:5/6%3C490::aid-jcc1%3E3.0.co;2-p.

<a id="reference-18"></a>

[18] Gasteiger J, Marsili M. Iterative partial equalization of orbital electronegativity–a rapid access to atomic charges. Tetrahedron 1980;36:3219-3228. https://doi.org/10.1016/0040-4020(80)80168-2.

<a id="reference-19"></a>

[19] Daina A, Michielin O, Zoete V. SwissADME: a free web tool to evaluate pharmacokinetics, drug-likeness and medicinal chemistry friendliness of small molecules. Scientific Reports 2017;7:42717. https://doi.org/10.1038/srep42717.

<a id="reference-20"></a>

[20] Swanson K, Walther P, Leitz J, Mukherjee S, Wu JC, Shivnaraine RV, et al. ADMET-AI: a machine learning ADMET platform for evaluation of large-scale chemical libraries. Bioinformatics 2024;40:btae416. https://doi.org/10.1093/bioinformatics/btae416.

<a id="reference-21"></a>

[21] Sousa da Silva AW, Vranken WF. ACPYPE - AnteChamber PYthon Parser interfacE. BMC Research Notes 2012;5:367. https://doi.org/10.1186/1756-0500-5-367.

<a id="reference-22"></a>

[22] Wang J, Wolf RM, Caldwell JW, Kollman PA, Case DA. Development and testing of a general amber force field. Journal of Computational Chemistry 2004;25:1157-1174. https://doi.org/10.1002/jcc.20035.

<a id="reference-23"></a>

[23] Jakalian A, Bush BL, Jack DB, Bayly CI. Fast, efficient generation of high-quality atomic charges. AM1-BCC model: I. Method. Journal of Computational Chemistry 2000;21:132-146. https://doi.org/10.1002/(sici)1096-987x(20000130)21:2%3C132::aid-jcc5%3E3.0.co;2-p.

<a id="reference-24"></a>

[24] Wu EL, Cheng X, Jo S, Rui H, Song KC, Dávila-Contreras EM, et al. CHARMM-GUI Membrane Builder toward realistic biological membrane simulations. Journal of Computational Chemistry 2014;35:1997-2004. https://doi.org/10.1002/jcc.23702.

<a id="reference-25"></a>

[25] Jorgensen WL, Chandrasekhar J, Madura JD, Impey RW, Klein ML. Comparison of simple potential functions for simulating liquid water. The Journal of Chemical Physics 1983;79:926-935. https://doi.org/10.1063/1.445869.

<a id="reference-26"></a>

[26] Kabsch W. A solution for the best rotation to relate two sets of vectors. Acta Crystallographica Section A 1976;32:922-923. https://doi.org/10.1107/s0567739476001873.

<a id="reference-27"></a>

[27] Michaud‐Agrawal N, Denning EJ, Woolf TB, Beckstein O. MDAnalysis: A toolkit for the analysis of molecular dynamics simulations. Journal of Computational Chemistry 2011;32:2319-2327. https://doi.org/10.1002/jcc.21787.

<a id="reference-28"></a>

[28] Gowers R, Linke M, Barnoud J, Reddy T, Melo M, Seyler S, et al. MDAnalysis: A Python Package for the Rapid Analysis of Molecular Dynamics Simulations. Proceedings of the Python in Science Conference 2016:98-105. https://doi.org/10.25080/majora-629e541a-00e.

<a id="reference-29"></a>

[29] Abraham MJ, Murtola T, Schulz R, Páll S, Smith JC, Hess B, et al. GROMACS: High performance molecular simulations through multi-level parallelism from laptops to supercomputers. SoftwareX 2015;1-2:19-25. https://doi.org/10.1016/j.softx.2015.06.001.

<a id="reference-30"></a>

[30] Bussi G, Donadio D, Parrinello M. Canonical sampling through velocity rescaling. The Journal of Chemical Physics 2007;126:014101. https://doi.org/10.1063/1.2408420.

<a id="reference-31"></a>

[31] Bernetti M, Bussi G. Pressure control using stochastic cell rescaling. The Journal of Chemical Physics 2020;153:114107. https://doi.org/10.1063/5.0020514.

<a id="reference-32"></a>

[32] Hopkins CW, Le Grand S, Walker RC, Roitberg AE. Long-Time-Step Molecular Dynamics through Hydrogen Mass Repartitioning. Journal of Chemical Theory and Computation 2015;11:1864-1874. https://doi.org/10.1021/ct5010406.

<a id="reference-33"></a>

[33] Darden T, York D, Pedersen L. Particle mesh Ewald: An N·log(N) method for Ewald sums in large systems. The Journal of Chemical Physics 1993;98:10089-10092. https://doi.org/10.1063/1.464397.

<a id="reference-34"></a>

[34] Hess B, Bekker H, Berendsen HJC, Fraaije JGEM. LINCS: A linear constraint solver for molecular simulations. Journal of Computational Chemistry 1997;18:1463-1472. https://doi.org/10.1002/(sici)1096-987x(199709)18:12%3C1463::aid-jcc4%3E3.0.co;2-h.

<a id="reference-35"></a>

[35] Huang J, Rauscher S, Nawrocki G, Ran T, Feig M, de Groot BL, et al. CHARMM36m: an improved force field for folded and intrinsically disordered proteins. Nature Methods 2017;14:71-73. https://doi.org/10.1038/nmeth.4067.

<a id="reference-36"></a>

[36] McGibbon RT, Beauchamp KA, Harrigan MP, Klein C, Swails JM, Hernández CX, et al. MDTraj: A Modern Open Library for the Analysis of Molecular Dynamics Trajectories. Biophysical Journal 2015;109:1528–1532. https://doi.org/10.1016/j.bpj.2015.08.015.

<a id="reference-37"></a>

[37] Schrödinger LLC. The PyMOL Molecular Graphics System. https://pymol.org/. Accessed 17 October 2026.

<a id="reference-38"></a>

[38] Adasme MF, Linnemann KL, Bolz SN, Kaiser F, Salentin S, Haupt VJ, et al. PLIP 2021: expanding the scope of the protein–ligand interaction profiler to DNA and RNA. Nucleic Acids Research 2021;49:W530-W534. https://doi.org/10.1093/nar/gkab294.

<a id="reference-39"></a>

[39] Neese F. The ORCA program system. WIREs Computational Molecular Science 2012;2:73-78. https://doi.org/10.1002/wcms.81.

<a id="reference-40"></a>

[40] Neese F. Software update: The ORCA program system–Version 5.0. WIREs Computational Molecular Science 2022;12:e1606. https://doi.org/10.1002/wcms.1606.

<a id="reference-41"></a>

[41] Becke AD. Density-functional thermochemistry. III. The role of exact exchange. The Journal of Chemical Physics 1993;98:5648–5652. https://doi.org/10.1063/1.464913.

<a id="reference-42"></a>

[42] Lee C, Yang W, Parr RG. Development of the Colle-Salvetti correlation-energy formula into a functional of the electron density. Physical Review B 1988;37:785-789. https://doi.org/10.1103/physrevb.37.785.

<a id="reference-43"></a>

[43] Hehre WJ, Ditchfield R, Pople JA. Self-Consistent Molecular Orbital Methods. XII. Further Extensions of Gaussian-Type Basis Sets for Use in Molecular Orbital Studies of Organic Molecules. The Journal of Chemical Physics 1972;56:2257-2261. https://doi.org/10.1063/1.1677527.

<a id="reference-44"></a>

[44] Weigend F, Ahlrichs R. Balanced basis sets of split valence, triple zeta valence and quadruple zeta valence quality for H to Rn: Design and assessment of accuracy. Physical Chemistry Chemical Physics 2005;7:3297–3305. https://doi.org/10.1039/B508541A.

<a id="reference-45"></a>

[45] Koopmans T. Über die Zuordnung von Wellenfunktionen und Eigenwerten zu den Einzelnen Elektronen Eines Atoms. Physica 1934;1:104-113. https://doi.org/10.1016/s0031-8914(34)90011-2.

<a id="reference-46"></a>

[46] Parr RG, Szentpály LV, Liu S. Electrophilicity Index. Journal of the American Chemical Society 1999;121:1922-1924. https://doi.org/10.1021/ja983494x.

