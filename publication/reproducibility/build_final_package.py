from pathlib import Path
import re,json,html,shutil,hashlib,zipfile,urllib.request,urllib.parse
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.enum.section import WD_SECTION_START,WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image
ROOT=Path(r'E:\Thesis\_PUBLICATION_PACKAGE\submission');OUT=ROOT/'FINAL_SUBMISSION_PACKAGE';WORK=ROOT/'_build_work'
OUT.mkdir(exist_ok=True);(OUT/'supporting').mkdir(exist_ok=True);(OUT/'reproducibility').mkdir(exist_ok=True)
src=(ROOT/'GPR55_Manuscript_AUDITED_V2_SOURCE_COPY.md').read_text(encoding='utf8');text=src
def replace(prefix,after):
 global text
 blocks=text.split('\n\n');ix=[i for i,p in enumerate(blocks) if p.startswith(prefix)];assert len(ix)==1,(prefix,len(ix));blocks[ix[0]]=after;text='\n\n'.join(blocks)
changes=json.loads((ROOT/'proposed_changes.json').read_text(encoding='utf8'))
for c in changes:
 if c['before'] in text and not c['location'].startswith('**Fig.') and c['location']!='Simulation count qualification':
  text=text.replace(c['before'],c['after'])
# Complete the final editorial pass from the reviewed source and verified primary outputs.
replace('**Keywords:**','**Keywords:** GPR55; virtual screening; molecular dynamics; MM/GBSA; molecular docking; ligand prioritization')
replace('The G protein-coupled receptor GPR55 is implicated',
'GPR55 is implicated in cancer-associated signalling, but docking-based candidate selection requires evaluation beyond docking scores. A reported library of 10,940 compounds was screened at the orthosteric pocket P0, a candidate extracellular region P3 and the intracellular interface of the AM251-bound GPR55 complex with engineered miniGα13 (PDB 8ZX5). Nine selected compounds and three AM251 reference placements were examined in twelve 100 ns membrane simulations. Endpoint MM/GBSA estimates used 51 frames per system. At P0, AM251 was more favourable than compound 11569386 (−35.06 ± 4.33 versus −26.30 ± 1.94 kcal/mol). At P3, compound 2961621 gave −7.42 ± 2.42 kcal/mol versus −6.72 ± 2.40 kcal/mol for AM251; this 0.70 kcal/mol difference does not establish superiority. Two higher-ranked P3 docking candidates returned near-zero positive estimates. Matched-atom reanalysis of 14,012 production frames found that six systems lacked a protein–ligand heavy-atom contact within 0.6 nm in the first saved frame, limiting interpretation of intended-site residence and site-specific endpoint comparisons. Electronic descriptors were obtained for four ligands, with a different basis set for AM251. The results support conditional computational prioritization and illustrate disagreement between docking and endpoint rankings. They do not establish binding affinity, receptor modulation or anticancer activity.')
replace('The AM251-bound human GPR55 complex containing',
'The AM251-bound human GPR55 complex with engineered miniGα13 (PDB 8ZX5) supplied the structural template (Fig. 1) [3,4]. Its prepared receptor retains author-chain R residues 15–294, with 2,151 ATOM coordinates matching the deposited CIF. Receptor-only analysis renames this chain A; reduced interface analysis contains miniGα13 as chain A and receptor as chain B. The deposited complex includes additional Gβ1 and Gγ2 components, whereas the retained reduced interface trajectories contain receptor and miniGα13. CHARMM-GUI preparation included receptor processing and reported protonation treatment [10,11]; docking inputs were converted with AutoDock Tools [12]. The experimental AM251 pose supplies a potential redocking reference, but an experimental-reference pose RMSD was not documented.')
replace('The screening design considered',
'Three regions were considered (Fig. 2): the orthosteric transmembrane pocket P0, candidate extracellular region P3 and intracellular receptor–miniGα13 interface PPI. Saved Python docking scripts specify grid centres of (110.02, 111.68, 81.10), (105.58, 102.05, 107.35) and (112.678, 92.605, 112.545) Å, with cubic dimensions of 22, 20 and 25 Å, respectively [12]. A separate stage-one shell script uses alternative grids, so the saved settings do not establish a unique execution history for every docking job. P3 and PPI are computationally proposed regions without demonstrated allosteric modulation or G protein uncoupling.')
replace('A chemically diverse drug-like library',
'Project records describe a drug-like library of 10,940 compounds assembled from ChEMBL34 [13] and PubChem [14] after Lipinski filtering of 34,660 raw entries (MW ≤ 500 Da, logP ≤ 5, HBD ≤ 5, HBA ≤ 10) [15]. These initial library counts were not reconstructed from every original record. Reported ligand preparation used RDKit ETKDGv3 conformers [16], MMFF94 minimization [17], Gasteiger charges [18] and PDBQT conversion. AM251 was prepared as a reference at each region. The ten retained SDF structures were used for chemical depictions (Fig. 3); the nine candidate structures match screening SMILES connectivity and formal charge, with some SDF stereochemical assignments more specific than the CSV SMILES. Only the P0 AM251 pose has an experimental structural reference; P3 and PPI placements are computational comparators.')
replace('Screening used AutoDock',
'AutoDock Vina 1.2.5 was reported for screening [6,7]. Saved Python scripts pass sequential exhaustiveness values of 8, 16 and 64, with five output modes at stage two and fifteen modes and a 4 kcal/mol energy range at stage three. The stage-three script prints an inconsistent 32/nine-mode banner and permits cached-output reuse. The constants establish intended settings, but cached historical jobs cannot all be authenticated from that code. The log records 571 candidate ligands and 723 planned site-associated jobs; the final CSV contains 372 result rows (169 P0, 87 P3 and 116 interface). These are distinct counting units, and 372 rows are not presented as a verified accepted-hit count (Table 4).')
replace('The available files describe screening-stage',
'Repeated AM251 docking calculations are retained in the validation directory. The Vina RMSD lower and upper bounds describe deviation from its best docked mode; they are not deviations from the deposited experimental ligand. A symmetry-corrected heavy-atom comparison with the cryo-EM reference pose was not documented. Docking-stage consistency and subsequent MD therefore do not validate experimental pose recovery. No redocking success rate or experimental-reference RMSD is reported.')
replace('SwissADME was used',
'SwissADME estimates were obtained for selected candidates [19], and ADMET-AI probabilities informed operational triage [20]. Predicted Ames mutagenicity or hERG inhibition probability above 0.60 was used as an exclusion rule. Nine candidates, three per region, were selected for MD. This model threshold is not a clinical safety criterion. DILI, CYP and transport predictions were retained as liabilities for later evaluation. Site-matched prediction rows and input SMILES are identified in the supplementary evidence.')
replace('Custom ligand topologies',
'Ligand topologies were generated using ACPYPE [21], reported GAFF2 parameters [22] and AM1-BCC charges [23]. GROMACS coordinate and topology files were retained with the project. Matching ligand connectivity, element identity and hydrogen counts were verified between the reduced analysis topology and the original SDF structures before interaction reanalysis. The GAFF reference describes the force-field family; the exact GAFF2 parameter files remain part of the topology provenance needed for reproduction.')
replace('Membrane environments were constructed',
'CHARMM-GUI Membrane Builder supplied POPC membrane systems with explicit TIP3P water and reported 0.15 M NaCl [10,24,25]. P0 and P3 simulations included the membrane receptor and approximately 62,000–63,000 atoms; interface simulations used larger preparations of approximately 225,000 atoms. Reported component assignments are summarized in Table 2. Protein/lipid CHARMM and separately generated ligand parameters require explicit force-field combination rules; complete production topology include files are needed to reproduce those rules. Reduced analysis complexes omit solvent and lipids, and interface complexes retain only receptor and miniGα13.')
replace('During membrane system preparation',
'A local coordinate-placement procedure addressed reference-frame differences between docked ligands and oriented membrane receptors. It used Cα-based Kabsch superposition [26], transfer of the rotation and translation to the ligand, RDKit heavy-atom matching [16], and MDAnalysis-based removal of waters within a reported 1.8 Å clearance [27,28]. Seven post-orientation corrected coordinate artifacts were located, but the retained artifacts do not establish the previously stated exact count of eleven corrected systems. Twelve production systems are retained. Because several first production frames lack ligand–protein contact, this procedure cannot be assumed to have established a valid bound starting pose in every case.')
replace('The reported production data comprise',
'Twelve production trajectories cover 0–100 ns, comprising nine candidate systems and three AM251 placements. GROMACS 2025.4 was used [29]. The reported preparation schedule contains energy minimization and six restrained stages (Table 3). Saved settings specify 303.15 K, 1 bar, velocity-rescaling temperature coupling [30] and stochastic cell-rescaling pressure coupling [31]. Executed production logs record 4 fs steps for AM251 at all sites, all three P0 candidates and interface compound 121547889; 2 fs steps were used for the three P3 candidates, CHEMBL432162 and interface compound 92261630. Reduced Amber topologies contain protein hydrogen masses of 3.024 Da and ligand hydrogen masses of 1.008 Da. Thus mass repartitioning is evident for protein but is not assumed for every ligand [32]. PME and LINCS were reported [33,34]. Saved frame spacing is 100 ps for ten systems and 50 ps for CHEMBL432162 and 92261630 at PPI. System-specific logs, trace counts and topology limitations are listed in Supplementary Table S2.')
replace('Trajectory processing was intended',
'Original protein descriptor XVG outputs were replotted for potential energy, backbone RMSD, radius of gyration, SASA and per-residue backbone RMSF (Figs. 4–8). Protein descriptors for interface preparations include the retained protein components of the original selection; receptor RMSF was isolated by mapping the XVG residue order to the 280-residue GPR55 chain in the reference PDB. These descriptors report finite-trajectory fluctuations and do not establish equilibrium convergence or ligand affinity.\n\nProtein–ligand interactions were recalculated from matching reduced XTC trajectories, Amber topologies and reference PDBs after verifying atom ordering and ligand connectivity. MDTraj 1.11.2 [45], RDKit 2026.09.1 [16], NumPy 2.5.3 and SciPy 1.18.1 were used. Minimum heavy-atom distances and atom-pair contacts below 0.6 nm used periodic boundary conditions. Hydrogen bonds required a bonded donor–hydrogen pair, a typed acceptor, donor–acceptor distance <0.35 nm, hydrogen–acceptor distance <0.25 nm and donor–hydrogen–acceptor angle >150°. Ligand features followed RDKit NumHBA v2.0.2 and NumHBD v2.0.1 definitions; protein acceptors were oxygen atoms excluding protonated carboxylic oxygen and unprotonated histidine ring nitrogens, and protein donors were N/O/S atoms bonded to hydrogen. Distinct donor–hydrogen–acceptor triplets were counted. Ligand heavy-atom RMSD used molecular reconstruction, periodic-image placement and receptor Cα fitting to the first frame (Supplementary Fig. S1). All saved frames were analysed. Independent first/middle/final-frame checks in all twelve systems reproduced distances, contact counts, angles and receptor-fit RMSD. Code assistance used ChatGPT (OpenAI); analysis definitions and numerical outputs were explicitly checked.')
replace('The manuscript additionally describes',
'For four selected receptor-only systems, Cα coordinates of GPR55 residues 15–294 were reconstructed and fitted to the first frame. Dynamic cross correlations were calculated as Cij = ⟨Δri·Δrj⟩/[⟨|Δri|²⟩⟨|Δrj|²⟩]½. Principal components were obtained separately for each system by singular-value decomposition of mean-centred aligned coordinates. A 30 × 30 histogram of PC1 and PC2 defined F = −RT ln(n/nmax) at 303.15 K; empty bins were masked without pseudocounts or smoothing. This replaces the original 310 K post-processing scale. Independent principal-component bases prevent direct coordinate-by-coordinate comparisons across systems. These are receptor conformational projections rather than ligand binding free energies or tests of receptor activation. Molecular renderings used PyMOL [44].')
text=text.replace('### PLIP-Based Protein–Ligand Interaction Profiling','### Final Frame Geometric Interaction Profiling')
replace('Final-frame geometric contacts were reported',
'A retained custom MDAnalysis script summarized final-frame contacts using atom names beginning with C within 4.0 Å, retaining the shortest contact per residue. Its N/O/S/F polar-proximity search used a 3.5 Å cutoff without a donor–hydrogen–acceptor angle, sometimes estimating hydrogen distance. C* patterns can also include chlorine atom names. These historical geometric assignments are distinguished from chemically validated PLIP interactions [35] and from the newly calculated time-resolved hydrogen bonds. They describe individual configurations and do not establish interaction persistence.')
replace('Binding-energy components were estimated',
'Endpoint energy components were calculated with gmx_MMPBSA 1.6.1 using generalized Born OBC2 (igb = 5) [8,9]. All twelve raw outputs confirm 51 analysed frames. The input specifies startframe = 500, endframe = 1000 and interval = 10; these are frame indices, not common physical times across systems with different output spacing. With the retained spacing, these indices correspond approximately to 50–100 ns for 100 ps output and 25–50 ns for 50 ps output, subject to the tool frame-origin convention. Unequal physical sampling windows limit cross-system comparisons. The endpoint quantity is the sum of van der Waals, electrostatic, polar solvation and nonpolar solvation contributions:')
replace('The saved ORCA single-point inputs use',
'ORCA single-point inputs and normally terminated outputs were inspected [36,37]. B3LYP [38,39] with 6-31G* [40] was used for compounds 11569386, 76358219 and 2961621; AM251 used B3LYP/def2-SVP with def2/J [46], including its retained optimization input. All four single-point inputs specify charge 0 and multiplicity 1. Descriptors were recalculated from the output orbital energies: gap = ELUMO − EHOMO, hardness η = gap/2, softness σ = 1/(2η), and electrophilicity ω = [(EHOMO + ELUMO)/2]²/(2η) [41,42]. Isolated-ligand descriptors obtained with different basis sets are not uniform-level binding or activity comparisons.')
replace('The reported campaign screened',
'The documented initial library contains 10,940 compounds, and the final-stage CSV retains 372 site-associated results (Table 4). Table 5 orders only the nine compounds selected for MD within their site cohorts; it does not identify the globally highest-scoring library compounds. At P0, compound 11569386 scored −12.3 kcal/mol compared with −9.8 kcal/mol for AM251. This more favourable docking score was not preserved by endpoint MM/GBSA.')
replace('The original SwissADME CSV supports',
'The original SwissADME CSV supports the nine candidate entries in Table 6; compound 76358219 has six hydrogen-bond acceptors and predicted low gastrointestinal absorption. The AM251 SwissADME prediction row was not recovered and is omitted from that prediction table. Source and descriptor definitions matter: modern RDKit acceptor counts differ for some structures, so they do not replace the SwissADME output. All nine selected candidates fall below the operational 0.60 Ames/hERG threshold, while DILI probabilities range from 0.758 to 0.992 (Table 7). These are model predictions and do not establish safety.')
replace('The study reports twelve',
'The original GROMACS protein descriptor outputs were replotted without the invalid ligand RMSD overlay (Figs. 4–8). The receptor-only systems and the larger interface preparations have different energy, size and exposed-area scales. Backbone RMSD is reported separately from ligand displacement. Residue ordering was checked before selecting the receptor-only RMSF segment of interface outputs. No common plateau or receptor inactivation is inferred from these traces.')
replace('The retained analysis package contains',
'Matched-atom interaction analysis covered 14,012 saved frames across twelve systems (Figs. 9–11; Supplementary Table S1). Mean minimum protein–ligand heavy-atom distances ranged from 0.297 to 2.678 nm, mean atom-pair counts below 0.6 nm from 0 to 2168.20, and mean hydrogen-bond counts from 0 to 0.558 under the stated chemical and angular criteria. Six systems lacked a heavy-atom contact below 0.6 nm in their first saved production frame: AM251 at P3 and interface, CHEMBL432162 at interface, compounds 3992081 and 45803381 at P3, and compounds 121547889 and 92261630 at interface. [STARTING_CASE_COUNT_CHECK] These starting separations prevent an initially occupied contact pocket from being defined and limit intended-site comparisons. Production data alone do not identify when the separation arose. Compound 2961621 lost all contacts to its initial pocket residues during 55.6–57.0 ns; that finite contact loss does not establish irreversible dissociation. Receptor-aligned ligand configurations (Fig. 12) and RMSD (Supplementary Fig. S1) distinguish ligand displacement from whole-protein proximity.')
# The actual six cases are read directly from the validated summary rather than a hand-built list.
summaries=[json.loads(p.read_text()) for p in sorted((ROOT/'corrected_analysis').glob('*/summary.json'))]
for s in summaries:s.setdefault('initial_pocket_defined',bool(s['initial_pocket_residues']))
noinit=[s['system'] for s in summaries if not s['initial_pocket_defined']]
def label(s):return ('AM251' if s.startswith('AM251') else s.split('_')[1] if s.startswith('compound') else 'CHEMBL432162')+' ('+('PPI' if 'Interface' in s else 'P3' if 'P3' in s else 'P0')+')'
text=re.sub(r'Six systems lacked a heavy-atom contact.*?\[STARTING_CASE_COUNT_CHECK\]',f'{len(noinit)} systems lacked a heavy-atom contact below 0.6 nm in their first saved production frame: '+', '.join(label(s) for s in noinit)+'.',text,flags=re.S)
replace('DCCM and projected FEL assessments',
'Recomputed receptor dynamic cross correlations and separate-system PC1–PC2 occupancy maps are shown in Figs. 13 and 14. The maps summarize sampled receptor displacement correlations and conformations under the stated finite-trajectory definitions. Their axes are independently derived for each system and are not common reaction coordinates. They provide no evidence of antagonist activity, receptor inactivation or a converged binding free-energy landscape.')
replace('The saved custom final-frame summary lists',
'The retained custom final-frame contact summary lists six C* contact residues for AM251, six for compound 11569386, seven for compound 76358219 and two for compound 2961621 (Table 11; Fig. 15). For compound 2961621, SER227A and TYR226A occur at 3.41 and 3.49 Å, with a separate reported SER227A polar proximity at 3.08 Å. Direct recalculation from its final PDB reproduced the two C* contacts. These single-frame historical assignments are not chemically validated hydrogen bonds, and no ECL2 assignment or persistent interaction is inferred.')
replace('Recalculation from the ORCA',
'ORCA output energies give HOMO–LUMO gaps of 4.0835 eV for 76358219, 4.1679 eV for 11569386, 4.6958 eV for AM251 and 4.7390 eV for 2961621 (Table 12; Fig. 16). Compound 76358219 has the smallest calculated gap. Compound 11569386 has electrophilicity 3.3696 eV under the stated definition. AM251 used a different basis, limiting numerical comparisons. Electrostatic surfaces depict isolated-ligand potentials (Fig. 17) and do not establish charge transfer to GPR55 or pharmacological activity.')
replace('The cross-method results support',
'Compounds 11569386 and 76358219 are conditional P0 candidates for experimental testing. Compound 2961621 is the most favourable screened P3 candidate under the endpoint model, but its 0.70 kcal/mol difference from AM251 does not establish superiority (Table 13). Initial contact failures in several comparator systems further limit site-specific ranking. AM251 remains more favourable than every screened P0 candidate under the reported MM/GBSA calculation.')
replace('The calculated P3 rank change',
'The P3 rank change requires care. Endpoint estimates depend on force field, implicit solvent, receptor configuration, sampled frames and omitted configurational entropy [8,9]. Corrected traces show that compounds 3992081 and 45803381 already lacked a contact within 0.6 nm in the first saved frame, so their near-zero estimates cannot be treated as clean comparisons between equally prepared bound poses. AM251 at P3 also starts without such a contact. The 0.70 kcal/mol comparison is unresolved by single trajectories and frame-level standard deviations. Independent replicas from verified bound configurations or stronger free-energy designs would be required for comparative affinity claims.')
replace('The ADMET screening supplied',
'ADMET predictions provide triage information rather than safety evidence. Candidate SwissADME values were checked against source CSV rows; the missing AM251 prediction row is left unreported. High DILI probabilities remain liabilities requiring further evaluation, not a demonstrated universal model artefact. Differences between RDKit and SwissADME acceptor counts illustrate the need to retain the actual input structures and descriptor definitions.')
replace('Finally, the absence',
'Reproducibility limits remain. An experimental-reference AM251 redocking RMSD is absent; historical cached docking settings are incompletely traceable; full force-field combination rules and ligand mass treatment require production-input review. Some saved MDP files conflict with executed log timesteps, so log values and observed frame spacing are reported separately. The corrected proximity analysis removes invalid atom selections but cannot repair initial preparation errors or certify that endpoint frames represent the intended site. The study is therefore a conditional computational prioritization analysis, with experimental binding, receptor selectivity and pharmacological mechanism unresolved.')
replace('A three-site computational screen',
'A three-region computational screen against GPR55 produced candidate rankings that changed under endpoint MM/GBSA analysis of 100 ns trajectories. At P0, AM251 remained more favourable than compound 11569386 (−35.06 versus −26.30 kcal/mol), a difference of 8.76 kcal/mol. At P3, compound 2961621 gave −7.42 kcal/mol versus −6.72 kcal/mol for AM251; superiority is not demonstrated. Corrected atom-matched analysis identified initial protein–ligand separation in six systems, limiting intended-site comparisons. Compounds 11569386, 76358219 and 2961621 remain candidates requiring verification from valid starting configurations and direct binding and signalling assays. Neither docking, endpoint estimates nor isolated-ligand electronic descriptors establish antagonism or anticancer efficacy.')
replace('During preparation of this manuscript',
'During preparation of this manuscript, the author used ChatGPT (OpenAI) and Claude (Anthropic) for language revision, organization, consistency checks and assistance with analysis and document-generation code. The use of ChatGPT for the corrected computational workflow is described in Methods. The author is responsible for reviewing the content, code, references and conclusions and for the final submitted version.')
replace('Data will be made available',
'The supplementary package contains corrected per-frame interaction metrics, system summaries, analysis definitions, source-file checksums and analysis scripts. Original structures, docking inputs, production topologies and trajectories are retained by the author and are available on reasonable request. No public repository accession has been assigned.')
# Tables and declarations are finalized without editing original files.
text=text.replace('P3 (Allosteric)','P3 (candidate region)').replace('AM251 (control)','AM251 (reference)').replace('Control | AM251','Reference | AM251')
text=text.replace('| ACPYPE / AmberTools | Current |','| ACPYPE / AmberTools | Exact historical build unrecorded |')
text=text.replace('| RDKit | 2023.09 |','| RDKit | 2023.09 reported; 2026.09.1 reanalysis |')
text=text.replace('| MDAnalysis | 2.x | Trajectory analysis, DCCM/FEL, Kabsch injection |','| MDAnalysis | 2.x reported | Original analyses and placement scripts |\n| MDTraj | 1.11.2 | Corrected interactions and receptor PCA/DCCM |')
text=text.replace('| ORCA | 5.0 |','| ORCA | 5.0 reported |').replace('| PyMOL | 3.x |','| PyMOL | 3.x reported |')
text=text.replace('### Table 3: Six-Stage','### Table 3: Reported Six-Stage').replace('### Table 4: Reported Virtual Screening Summary','### Table 4: Screening Records and Counting Units')
text=text.replace('### Table 8: MM/GBSA Binding Free Energy Decomposition: Orthosteric Site P0 (kcal/mol)','### Table 8: MM/GBSA Endpoint Components at P0 in kcal per mol')
text=text.replace('### Table 12: Computed Frontier-Orbital and Conceptual DFT Descriptors (B3LYP/6-31G*)','### Table 12: Frontier Orbital and Conceptual DFT Descriptors')
text=re.sub(r'^\| AM251 \(reference\) \| P0, P3, PPI \|.*\n','',text,flags=re.M)
replace('*Novel-candidate entries were checked',
'*Values reproduce the site-matched original SwissADME CSV. Compound 76358219 has six acceptors under that source definition. AM251 predictions are omitted because its raw row was not recovered. GI absorption and BBB permeation are predictions, not measured transport.*')
replace('*The 0.60 cut-off', '*The 0.60 threshold concerns Ames and hERG computational triage only. DILI probabilities are retained as predicted liabilities; no entry is classified as safe.*')
replace('*Ordering refers only', '*Ordering applies only to compounds selected for MD. Other recorded orthosteric entries include 124138019 (−11.4 kcal/mol) and 73952742 (−11.3 kcal/mol), ahead of selected compound 76358219. Selection and global docking rank are different quantities.*')
text=text.replace('Table 13: 76358219 gap 4.0835; 11569386 gap 4.1679; AM251 gap 4.6958; 2961621 gap 4.7390.','')
for a,b in [(' | 4.696 |',' | 4.6958 |'),(' | 4.168 |',' | 4.1679 |'),(' | 4.083 |',' | 4.0835 |'),(' | 4.739 |',' | 4.7390 |')]:text=text.replace(a,b)
# Extract main body, tables and reference metadata into one canonical content model.
body=text.split('\n## Tables\n')[0].strip()
body=body.replace('**Keywords:**','**Corresponding author email:** [EMAIL]\n\n**Keywords:**',1)
def expand_figures(s):
 s=re.sub(r'Figs\. (\d+)[–−-](\d+)',lambda m:', '.join('Figure '+str(n) for n in range(int(m[1]),int(m[2])+1)),s)
 s=re.sub(r'Figs\. (\d+) and (\d+)',lambda m:'Figure '+m[1]+' and Figure '+m[2],s)
 return s
body=expand_figures(body)
tablesection=text.split('\n## Tables\n')[1].split('\n## References\n')[0]
tables=[]
for m in re.finditer(r'### Table (\d+): ([^\n]+)\n(.*?)(?=\n### Table |\Z)',tablesection,re.S):
 n=int(m[1]);content=m[3].strip();lines=content.splitlines();start=next(i for i,l in enumerate(lines) if l.startswith('|'));pre='\n'.join(lines[:start]).strip();rows=[];j=start
 while j<len(lines) and lines[j].startswith('|'):
  row=[x.strip() for x in lines[j].strip().strip('|').split('|')]
  if not all(re.fullmatch(r'[-: ]+',c) for c in row):rows.append(row)
  j+=1
 rows=[[v.replace('compound_','').replace('—','Not reported') for v in row] for row in rows]
 notes='\n'.join(lines[j:]).replace('---','').strip();tables.append(dict(number=n,title=m[2],pre=pre,rows=rows,notes=notes))
assert [t['number'] for t in tables]==list(range(1,14))
# Remove obsolete audit-style framing and malformed side effects.
body=body.replace('strongest orthosteric docking score','most favourable orthosteric docking score among the selected cohort').replace('Crystallographic','Experimental-reference').replace('crystallographic','experimental-reference')
body=body.replace('the larger G protein complex','the retained receptor–miniGα13 complex')
body=body.replace('retained the retained receptor','retained the receptor').replace('6 systems lacked','Six systems lacked')
body=body.replace('protein acceptors were oxygen atoms excluding protonated carboxylic oxygen and unprotonated histidine ring nitrogens','protein acceptors comprised oxygen atoms other than protonated carboxylic oxygen, together with unprotonated histidine ring nitrogens')
captions={
1:'AM251-bound GPR55 complex from PDB 8ZX5, containing engineered miniGα13 together with Gβ1 and Gγ2 in the deposited assembly. The structure is a template for the computational preparations; reduced interface trajectories retain receptor and miniGα13. RCSB reports 3.03 Å deposited resolution, whereas the primary publication describes the AM251 reconstruction at 3.19 Å [3,4].',
2:'Molecular views of the three docking regions: A, orthosteric pocket P0; B, candidate extracellular region P3; C, candidate intracellular receptor–miniGα13 interface PPI. These depictions do not establish allosteric function. Exact saved grid centres and dimensions are reported in Methods. The views reuse the original source renderings.',
3:'Two-dimensional depictions of AM251 and the nine screened compounds selected for simulation, generated from the retained SDF structures with RDKit [16]. Numeric identifiers are PubChem compound identifiers as used in the project; CHEMBL432162 retains its ChEMBL identifier. Depictions preserve supplied connectivity and stereochemical assignments; they are chemical structures rather than docking-pose images.',
4:'Original GROMACS potential-energy XVG traces replotted over 100 ns for all twelve systems. Panels A–D show P0, E–H P3 and I–L PPI. Different total system sizes preclude comparison of absolute energies as ligand rankings. A plateau alone does not demonstrate equilibration.',
5:'Original protein backbone RMSD XVG traces replotted for twelve systems. The ligand self-fitted RMSD overlay has been removed. Interface preparations contain additional protein components and use the original protein selection. Backbone RMSD is distinct from the receptor-aligned ligand RMSD in Supplementary Fig. S1. Panel order matches Fig. 4.',
6:'Protein radius of gyration from original GROMACS XVG outputs. Interface preparations include additional retained protein components and differ in size from receptor-only systems. These traces describe the selected protein assembly, not ligand affinity. Panel order matches Fig. 4.',
7:'Protein solvent-accessible surface area from original GROMACS XVG outputs. Receptor-only and interface preparations have different protein selections and exposed areas. No universal common plateau is inferred. Panel order matches Fig. 4.',
8:'Per-residue GPR55 backbone RMSF from the original GROMACS outputs. Reference-PDB chain and residue order identify receptor residues 15–294, including the receptor segment of interface traces. These are backbone residue averages, not a newly calculated Cα-only analysis. Panel order matches Fig. 4.',
9:'Minimum protein–ligand heavy-atom distances recalculated with matching reduced trajectories, topologies and periodic boundary conditions. All protein components in each reduced complex are included. Panels A–D show P0, E–H P3 and I–L PPI. The dashed 0.35 nm line is a geometric reference rather than a dissociation criterion. Six systems begin without a contact within 0.6 nm.',
10:'Recalculated protein–ligand atom-pair counts below 0.6 nm. Explicit hydrogen atoms are included, and multiple pairs involving the same residue are counted separately. These are atom-pair counts, not residue contacts or binding energies. Panel order matches Fig. 9.',
11:'Recalculated protein–ligand hydrogen-bond counts. Each typed donor–hydrogen–acceptor triplet requires donor–acceptor distance <0.35 nm, hydrogen–acceptor distance <0.25 nm and donor–hydrogen–acceptor angle >150°. Traces use every saved frame without smoothing. Chemical typing rules are given in Methods and supplementary code. Panel order matches Fig. 9.',
12:'Regenerated ligand configurations at 0, 25, 50, 75 and 100 ns for A, AM251 P0; B, 11569386 P0; C, 76358219 P0; D, 2961621 P3. Grey lines show the first-frame receptor Cα trace. Ligand heavy-atom bonds use time-dependent colours. Coordinates use molecular reconstruction, periodic-image placement near the initial receptor region and receptor Cα fitting to the first frame. These views do not prove continuous site residence.',
13:'Recomputed GPR55 Cα displacement correlation matrices for A, AM251 P0; B, 11569386 P0; C, 76358219 P0; D, 2961621 P3. Each trajectory is fitted to its first frame. Red indicates positive correlation and blue negative correlation on a common −1 to +1 scale. Correlation does not establish receptor activation or inhibition.',
14:'Recomputed PC1–PC2 receptor conformational occupancy maps for the systems in Fig. 13. Separate PCA bases are fitted per system. Relative projected energies use −RT ln(n/nmax), 303.15 K and 30 × 30 occupancy bins; empty bins are masked. Axes cannot be compared as common reaction coordinates. These projections are not converged ligand binding free energies.',
15:'Original final-frame geometric interaction views reassembled with correct compound/site labels: A, AM251 P0; B, 11569386 P0; C, 76358219 P0; D, 2961621 P3. Displayed proximity marks derive from the historical custom contact pipeline. They are not validated PLIP hydrogen bonds, interaction occupancies or pharmacophores. Numeric custom contact results are distinguished from the corrected hydrogen-bond traces in Fig. 11.',
16:'Original HOMO and LUMO renderings reassembled for AM251, 11569386, 76358219 and 2961621, with gaps recalculated from normally terminated ORCA outputs. Candidate calculations use B3LYP/6-31G*; AM251 uses B3LYP/def2-SVP with def2/J. The different basis sets limit direct comparisons. Orbital surfaces characterize isolated ligands rather than receptor–ligand charge transfer.',
17:'Original molecular electrostatic potential renderings of A, AM251; B, 11569386; C, 76358219; D, 2961621. Original per-panel colour scales are retained; red and blue depict negative and positive potential. The maps describe isolated-ligand calculations with the basis choices in Fig. 16. They do not establish electronic transfer to GPR55.',
'S1':'Ligand heavy-atom RMSD after molecular reconstruction, periodic-image placement and GPR55 Cα alignment to the first saved frame. Panels A–D show P0, E–H P3 and I–L PPI. Ligands are not separately fitted to themselves. RMSD measures displacement relative to the initial configuration and does not by itself define dissociation.'}
refs={}
for n,r in re.findall(r'^\[(\d+)\] (.+)$',src.split('## References')[1].split('## List of Figures')[0],re.M):refs[int(n)]=r
metadata=json.loads((WORK/'reference_verification.json').read_text())
def clean(s):
 s=' '.join(re.sub('<[^>]+>','',html.unescape(s)).replace('—','–').split())
 return re.sub(r'\bp\s+K\s+a\b','pKa',s)
for r in metadata:
 if r['status']!='Crossref record retrieved':continue
 d=r['full'];auth=[]
 for a in d.get('author',[])[:6]:auth.append(a.get('family','')+' '+''.join(x[0] for x in re.findall(r'[A-Za-zÀ-ÿ]+',a.get('given',''))))
 if len(d.get('author',[]))>6:auth.append('et al')
 # Issue year, not necessarily the online-first year.
 year=d.get('published-print',{}).get('date-parts',[[None]])[0][0] or int(re.search(r'\b(19|20)\d{2}\b',r['original'])[0])
 journal=(d.get('container-title') or [''])[0];vol=d.get('volume','');pages=d.get('page') or d.get('article-number') or r.get('article_number') or ''
 encoded_doi=urllib.parse.quote(d['DOI'],safe='/():;.-_%')
 refs[r['number']]=clean(', '.join(auth)+'. '+d['title'][0]+'. '+journal+f' {year}'+(';' +vol if vol else '')+(':'+str(pages) if pages else '')+'. https://doi.org/'+encoded_doi+'.')
refs[4]='Berman HM, Westbrook J, Feng Z, Gilliland G, Bhat TN, Weissig H, et al. The Protein Data Bank. Nucleic Acids Research 2000;28:235–242. https://doi.org/10.1093/nar/28.1.235.'
refs[3]=refs[3].replace('Cell Res 2025','Cell Research 2025')
refs[16]='RDKit. RDKit open source cheminformatics software. https://www.rdkit.org/. Accessed 17 October 2026.'
refs[44]='Schrödinger LLC. The PyMOL Molecular Graphics System. https://pymol.org/. Accessed 17 October 2026.'
refs[38]='Becke AD. Density-functional thermochemistry. III. The role of exact exchange. The Journal of Chemical Physics 1993;98:5648–5652. https://doi.org/10.1063/1.464913.'
refs[45]='McGibbon RT, Beauchamp KA, Harrigan MP, Klein C, Swails JM, Hernández CX, et al. MDTraj: A Modern Open Library for the Analysis of Molecular Dynamics Trajectories. Biophysical Journal 2015;109:1528–1532. https://doi.org/10.1016/j.bpj.2015.08.015.'
refs[46]='Weigend F, Ahlrichs R. Balanced basis sets of split valence, triple zeta valence and quadruple zeta valence quality for H to Rn: Design and assessment of accuracy. Physical Chemistry Chemical Physics 2005;7:3297–3305. https://doi.org/10.1039/B508541A.'
alltext=body+'\n'+'\n'.join(json.dumps(t,ensure_ascii=False) for t in tables)+'\n'+'\n'.join(captions.values())
order=[]
for m in re.finditer(r'\[(\d+(?:,\d+)*)\]',alltext):
 for n in map(int,m[1].split(',')):
  if n not in order:order.append(n)
assert set(order)==set(refs),(set(refs)-set(order),set(order)-set(refs))
renumber={n:i+1 for i,n in enumerate(order)}
def renum(s):return re.sub(r'\[(\d+(?:,\d+)*)\]',lambda m:'['+','.join(str(renumber[int(n)]) for n in m[1].split(','))+']',s)
body=renum(body);captions={n:renum(c) for n,c in captions.items()};tables=json.loads(renum(json.dumps(tables,ensure_ascii=False)))
refrows=[dict(number=renumber[n],text=refs[n],original_number=n) for n in order]
manifest=json.loads((OUT/'figure_manifest.json').read_text(encoding='utf8'));manifest.sort(key=lambda f:99 if f['number']=='S1' else f['number'])
for f in manifest:
 if f['number']==1:f['title']='Figure 1. GPR55 complex with engineered miniGα13'
for f in manifest:f['caption']=captions[f['number']]
(OUT/'figure_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
model=dict(body=body,tables=tables,references=refrows,figures=manifest)
(WORK/'final_content_model.json').write_text(json.dumps(model,ensure_ascii=False,indent=2),encoding='utf8')
# Markdown links resolve locally and keep the figure number as the common identifier.
def mdlinks(s):
 s=re.sub(r'\b(?:Fig\.|Figure) (\d+)\b',lambda m:f'[Figure {m[1]}](#figure-{m[1]})',s)
 s=re.sub(r'\bTable (\d+)\b',lambda m:f'[Table {m[1]}](#table-{m[1]})',s)
 s=re.sub(r'\[(\d+(?:,\d+)*)\]',lambda m:', '.join(f'[{n}](#reference-{n})' for n in m[1].split(',')),s)
 s=s.replace('Supplementary Fig. S1','[Supplementary Figure S1](Supplementary_Information.md#figure-s1)').replace('Supplementary Table S1','[Supplementary Table S1](Supplementary_Information.md#table-s1)').replace('Supplementary Table S2','[Supplementary Table S2](Supplementary_Information.md#table-s2)')
 return s
md=mdlinks(body)+'\n\n## Tables\n'
for t in tables:
 md+=f'\n<a id="table-{t["number"]}"></a>\n\n### Table {t["number"]} {t["title"]}\n\n'+mdlinks(t['pre'])+'\n\n'
 md+='| '+' | '.join(mdlinks(v) for v in t['rows'][0])+' |\n| '+' | '.join(['---']*len(t['rows'][0]))+' |\n'
 for row in t['rows'][1:]:md+='| '+' | '.join(mdlinks(v) for v in row)+' |\n'
 md+='\n'+mdlinks(t['notes'])+'\n'
md+='\n## References\n\n'
for r in refrows:md+=f'<a id="reference-{r["number"]}"></a>\n\n[{r["number"]}] {r["text"]}\n\n'
md+='## Figures\n\n[Open the figure index](Figure_Index.md) for individual PNG, TIFF and SVG links and source provenance.\n'
for f in manifest:
 if f['number']=='S1':continue
 md+=f'\n<a id="figure-{f["number"]}"></a>\n\n### {f["title"]}\n\n![{f["title"]}]({f["png"]})\n\n**Figure {f["number"]}.** '+mdlinks(f['caption'])+f'\n\n[PNG]({f["png"]}) · [TIFF]({f["tiff"]}) · [SVG]({f["svg"]}) · [Figure index](Figure_Index.md#figure-{f["number"]})\n'
md=md.replace('—',';')
(OUT/'GPR55_Manuscript_Final.md').write_text(md,encoding='utf8')
index='# GPR55 figure index\n\nEvery file, title, panel label and manuscript link uses the same figure identifier. PNG files are embedded in the manuscript; TIFF files are separate upload assets; SVG files retain vector labels and plotted lines where applicable. Raster molecular renderings remain raster within SVG containers.\n\n[Main manuscript](GPR55_Manuscript_Final.md) · [Supplementary information](Supplementary_Information.md)\n\n'
for f in manifest:
 n=f['number'];linkedcaption=mdlinks(f['caption']).replace('](#reference-','](GPR55_Manuscript_Final.md#reference-').replace('](#figure-','](GPR55_Manuscript_Final.md#figure-').replace('](#table-','](GPR55_Manuscript_Final.md#table-');index+=f'<a id="figure-{n}"></a>\n\n## {f["title"]}\n\n[Manuscript caption](GPR55_Manuscript_Final.md#figure-{n})'+(f'\n\n' if n!='S1' else ' (see supplementary information for S1)\n\n')+f'[PNG]({f["png"]}) · [TIFF]({f["tiff"]}) · [SVG]({f["svg"]})\n\n'+linkedcaption+'\n\nSources: '+ '; '.join('`'+s+'`' for s in f['sources'])+'\n\nAssembly: '+f['method']+'.\n\n'
index=index.replace('[Manuscript caption](GPR55_Manuscript_Final.md#figure-S1) (see supplementary information for S1)','[Supplementary caption](Supplementary_Information.md#figure-s1)')
(OUT/'Figure_Index.md').write_text(index,encoding='utf8')
# Native Word tables, bookmarks and internal clickable references.
bookmark_id=0
def bookmark(p,key):
 global bookmark_id
 bookmark_id+=1;a=OxmlElement('w:bookmarkStart');a.set(qn('w:id'),str(bookmark_id));a.set(qn('w:name'),key);b=OxmlElement('w:bookmarkEnd');b.set(qn('w:id'),str(bookmark_id));p._p.insert(1 if p._p.pPr is not None else 0,a);p._p.append(b)
def link(p,label,anchor=None,url=None):
 h=OxmlElement('w:hyperlink')
 if anchor:h.set(qn('w:anchor'),anchor)
 if url:
  from docx.opc.constants import RELATIONSHIP_TYPE as RT
  h.set(qn('r:id'),p.part.relate_to(url,RT.HYPERLINK,is_external=True))
 r=OxmlElement('w:r');pr=OxmlElement('w:rPr');color=OxmlElement('w:color');color.set(qn('w:val'),'244A68');pr.append(color);r.append(pr);t=OxmlElement('w:t');t.text=label;r.append(t);h.append(r);p._p.append(h)
def inline(p,s):
 s=s.replace('**','').replace('—',';')
 if s.startswith('*') and s.endswith('*'):s=s[1:-1]
 s=s.replace('*In Silico*','In Silico')
 pattern=r'(https?://[^\s]+|Supplementary (?:Fig\.|Figure|Table) S[12]|\[(?:\d+,)*\d+\]|\b(?:Fig\.|Figure|Table) \d+\b)';last=0
 for m in re.finditer(pattern,s):
  p.add_run(s[last:m.start()]);v=m[0]
  if v.startswith('http'):link(p,v.rstrip('.'),url=v.rstrip('.'))
  elif v.startswith('Supplementary '):
   key=('table_' if 'Table' in v else 'figure_')+re.search(r'S[12]',v)[0];link(p,v,url='Supplementary_Information.docx#'+key)
  elif v.startswith('['):
   p.add_run('[')
   for j,n in enumerate(v[1:-1].split(',')):
    if j:p.add_run(',')
    link(p,n,anchor='ref_'+n)
   p.add_run(']')
  else:
   n=re.search(r'\d+',v)[0];link(p,v,anchor=('table_' if v.startswith('Table') else 'figure_')+n)
  last=m.end()
 p.add_run(s[last:])
def docbase(short=False):
 d=Document();sec=d.sections[0];sec.page_width=Inches(8.27);sec.page_height=Inches(11.69);sec.top_margin=sec.bottom_margin=Inches(.75);sec.left_margin=sec.right_margin=Inches(.75)
 for style in d.styles:
  if style.type==1:
   style.font.name='Times New Roman';style.font.color.rgb=RGBColor(0,0,0)
 normal=d.styles['Normal'];normal.font.size=Pt(11.5);normal.paragraph_format.line_spacing=1.25;normal.paragraph_format.space_after=Pt(6)
 for key,size in [('Title',18),('Heading 1',14),('Heading 2',12),('Heading 3',11.5)]:
  d.styles[key].font.size=Pt(size);d.styles[key].font.bold=True;d.styles[key].paragraph_format.space_before=Pt(12);d.styles[key].paragraph_format.space_after=Pt(6)
 d.styles['Title'].paragraph_format.space_before=Pt(0)
 d.styles['Caption'].font.name='Times New Roman';d.styles['Caption'].font.size=Pt(9.5);d.styles['Caption'].font.bold=False;d.styles['Caption'].font.italic=False;d.styles['Caption'].font.color.rgb=RGBColor(0,0,0);d.styles['Caption'].paragraph_format.line_spacing=1.05
 p=sec.footer.paragraphs[0];p.alignment=WD_ALIGN_PARAGRAPH.CENTER;r=p.add_run();field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');r._r.addnext(field)
 d.core_properties.author='Ayush Kumar Dewangan';d.core_properties.subject='GPR55 computational ligand prioritization';return d
def para(d,s,style=None):p=d.add_paragraph(style=style);inline(p,s);return p
def addtable(d,rows):
 cols=len(rows[0]);assert all(len(r)==cols for r in rows),(cols,[len(r) for r in rows])
 table=d.add_table(rows=0,cols=cols);table.autofit=False
 available=9.7 if d.sections[-1].orientation==WD_ORIENT.LANDSCAPE else 6.77
 weights=[max(8,min(38,max(len(re.sub(r'\*','',r[j])) for r in rows))) for j in range(cols)]
 if cols==9:weights=[17,7,8,13,6,6,10,21,21]
 total=sum(weights)
 for j,col in enumerate(table.columns):col.width=Inches(available*weights[j]/total)
 for i,row in enumerate(rows):
  cells=table.add_row().cells
  for j,(cell,value) in enumerate(zip(cells,row)):
   cell.width=Inches(available*weights[j]/total);cell.vertical_alignment=1
   tcpr=cell._tc.get_or_add_tcPr();sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'D9E2E8' if i==0 else ('F5F7F9' if i%2==0 else 'FFFFFF'));tcpr.append(sh)
   borders=OxmlElement('w:tcBorders')
   for side in ['top','left','bottom','right']:
    el=OxmlElement('w:'+side);el.set(qn('w:val'),'single');el.set(qn('w:sz'),'4');el.set(qn('w:color'),'D9D9D9');borders.append(el)
   tcpr.append(borders);marg=OxmlElement('w:tcMar')
   for side in ['top','left','bottom','right']:
    el=OxmlElement('w:'+side);el.set(qn('w:w'),'85');el.set(qn('w:type'),'dxa');marg.append(el)
   tcpr.append(marg);p=cell.paragraphs[0];p.paragraph_format.line_spacing=1.05;p.paragraph_format.space_after=Pt(2);p.paragraph_format.space_before=Pt(2)
   inline(p,value);p.alignment=WD_ALIGN_PARAGRAPH.CENTER if len(value)<24 else WD_ALIGN_PARAGRAPH.LEFT
   for r in p.runs:r.font.size=Pt(9.5);r.bold=i==0
  if i==0:
   repeat=OxmlElement('w:tblHeader');table.rows[i]._tr.get_or_add_trPr().append(repeat)
  # Allow rows to split only when a long row genuinely needs it.
 para(d,'')
 return table
def landscape(d):
 sec=d.add_section(WD_SECTION_START.NEW_PAGE);sec.orientation=WD_ORIENT.LANDSCAPE;sec.page_width=Inches(11.69);sec.page_height=Inches(8.27);sec.top_margin=sec.bottom_margin=Inches(.5);sec.left_margin=sec.right_margin=Inches(.75);return sec
def figure(d,f):
 p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;bookmark(p,'figure_'+str(f['number']))
 imagepath=OUT/f['png'];im=Image.open(imagepath);w,h=im.size;im.close();width=min(9.7,5.55*w/h)
 # Use a print-quality embedding proxy to keep the editable document practical.
 proxy=WORK/(f['stem']+'_word.png')
 with Image.open(imagepath) as im:im.thumbnail((3300,2100));im.save(proxy)
 p.add_run().add_picture(str(proxy),width=Inches(width));p.paragraph_format.space_after=Pt(3)
 para(d,f'Figure {f["number"]}. '+f['caption'],'Caption')
def save_doc(d,filename):
 for root in [d._element,d.styles.element]:
  for border in list(root.iter(qn('w:pBdr'))):border.getparent().remove(border)
 d.save(OUT/filename);print('DOCX',filename,flush=True)
d=docbase();d.core_properties.title=re.sub(r'^# ','',body.splitlines()[0]);
for block in body.split('\n\n'):
 if block.strip() in ['','---']:continue
 if block.startswith('# '):p=d.add_paragraph(block[2:],'Title');continue
 if block.startswith('## '):d.add_heading(block[3:].replace('–',' '),1);continue
 if block.startswith('### '):d.add_heading(block[4:].replace('*',''),2);continue
 if block.startswith('#### '):d.add_heading(block[5:],3);continue
 if block.startswith('\\['):
  p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER
  math=OxmlElement('m:oMath');r=OxmlElement('m:r');t=OxmlElement('m:t');t.text='ΔGendpoint = ΔEvdW + ΔEelec + ΔGGB + ΔGnonpolar';r.append(t);math.append(r);p._p.append(math);continue
 para(d,block)
d.add_page_break();d.add_heading('References',1)
for r in refrows:
 p=para(d,f'[{r["number"]}] '+r['text']);bookmark(p,'ref_'+str(r['number']));p.paragraph_format.line_spacing=1.0;p.paragraph_format.space_after=Pt(5)
 for run in p.runs:run.font.size=Pt(10.5)
 for rpr in p._p.iter(qn('w:rPr')):
  size=OxmlElement('w:sz');size.set(qn('w:val'),'21');rpr.append(size)
landscape(d)
for i,t in enumerate(tables):
 if t['number'] in [2,4,5,6,7,8,10,11,13]:d.add_page_break()
 p=d.add_heading(f'Table {t["number"]} {t["title"]}',2);bookmark(p,'table_'+str(t['number']))
 if t['pre']:para(d,t['pre'],'Caption')
 addtable(d,t['rows'])
 if t['notes']:para(d,t['notes'],'Caption')
for f in manifest:
 if f['number']=='S1':continue
 d.add_page_break();figure(d,f)
save_doc(d,'GPR55_Manuscript_Final.docx')
title=re.sub(r'^# ','',body.splitlines()[0]);aff='Amity Institute of Biotechnology, Amity University Chhattisgarh, Raipur, India'
highlights=['Docking and endpoint MM/GBSA produced different GPR55 candidate rankings.','AM251 remained more favourable than all screened orthosteric candidates.','The P3 difference of 0.70 kcal/mol did not establish candidate superiority.','Matched atom analysis identified initial separation in six MD systems.']
assert all(len(h)<=85 for h in highlights)
cover=f'''Dear Editor in Chief,\n\nPlease consider the manuscript “{title}” for publication as a research article in Journal of Molecular Graphics and Modelling. The work combines structure-based screening at three GPR55 regions, twelve 100 ns molecular dynamics systems, endpoint MM/GBSA estimates and isolated-ligand electronic descriptors. It addresses the interpretation of molecular modelling results when different computational rankings disagree.\n\nThe main result is that the docking-derived order did not survive endpoint evaluation. AM251 was more favourable than compound 11569386 at P0 by 8.76 kcal/mol. The 0.70 kcal/mol P3 difference does not establish superiority. Corrected atom-matched trajectory analysis also identified initial separation in six systems, which is disclosed as a limitation of intended-site comparisons. No experimentally confirmed antagonism, binding affinity or anticancer efficacy is claimed.\n\nI am the sole author. The work received no specific funding, and I declare no known competing interests. AI-assisted language, consistency checking and coding support are disclosed in the manuscript; I am responsible for the final submitted content. This letter accompanies a package prepared for author review before submission.\n\nSincerely,\nAyush Kumar Dewangan\n{aff}\nCorrespondence: [EMAIL]'''
declarations='\n\n'.join(body.split('## Funding Sources')[1].split('## Tables')[0].split('\n\n'))
declarations='## Funding Sources'+declarations
check='''# GPR55 submission checklist

The manuscript and linked assets are prepared for author review. The package has not been submitted. Several scientific provenance and journal-specific checks remain; the existence of final files does not resolve them.

## Files prepared

- GPR55_Manuscript_Final.docx and GPR55_Manuscript_Final.md: matching manuscript content, thirteen editable tables and seventeen numbered figure captions; figure images are supplied separately.
- Title_Page.docx: sole author, institutional affiliation and [EMAIL] placeholder.
- Highlights.docx and Highlights.txt: four bullets of no more than 85 characters each.
- Cover_Letter.docx: factual scope and results; no prior-publication or exclusive-submission certification invented.
- Declarations.docx: funding, institution-only acknowledgement, AI, CRediT, competing interest and data availability.
- Figure_Captions.docx and Figure_Index.md: matched captions, filenames, panel identities and local links.
- Supplementary_Information.docx and Supplementary_Information.md: corrected system metrics, production settings and Figure S1.
- figures: seventeen main figures and one supplementary figure, each as PNG, TIFF and SVG.
- Graphical_Abstract.png and Graphical_Abstract.svg: original data diagram drawn with code.
- supporting and reproducibility: numerical metrics, evidence, scripts and provenance; no complete trajectory or software-runtime download duplicated here.

## Author actions before any upload

- Replace [EMAIL] in title page, manuscript metadata and cover letter; confirm the exact correspondence address.
- Read and approve the final scientific interpretation and the AI, CRediT, funding and interest statements.
- Decide whether initial unbound/separated systems and their resulting site-specific MM/GBSA estimates are suitable for journal review. The manuscript discloses them; analysis correction does not repair initial configurations.
- Review the 4 fs production runs with ligand hydrogen masses of 1.008 Da against the full production TPR/topology and constraint settings. Repartitioning of protein hydrogen does not establish ligand integration validity.
- Resolve historical cached docking arguments, alternative grids and the incomplete executed-job ledger if full screening reproducibility is required.
- Review unequal physical MM/GBSA sampling windows caused by applying the same frame indices to 50 ps and 100 ps output. Reported endpoint values are preserved; they have not been silently recalculated or treated as identical time windows.
- Supply a symmetry-corrected AM251 redocking RMSD against the experimental pose, or retain the explicit absence of this benchmark.
- Confirm the full production force-field combination rules and original topology include files. The equilibration schedule remains reported rather than an independently replayed protocol.
- Confirm orbital/ESP rendering provenance if the journal requires exact surface isovalues and potential units; these were not independently certified from cube files.
- Confirm original publication status, permission to publish, exclusive submission and any preprint posting. These certifications must be made by the author, not inferred.
- Open the current JMGM Guide for Authors and portal. Its current page returned HTTP 403 here. Exact abstract limit, review model, mandatory upload categories and preprint exceptions remain unverified for this journal.
- Select the subscription publication route if offered. No payment or licence commitment has been made.
- Choose a repository and accession if a public data deposit is desired or required. Data are currently offered on reasonable request.

## Journal rules and policy evidence

Current JMGM-specific guide access was unsuccessful: https://www.sciencedirect.com/journal/journal-of-molecular-graphics-and-modelling/publish/guide-for-authors . The package uses a conventional numbered-reference research format, a concise abstract, separate Results and Discussion, six keywords, editable tables and separate figure assets. These are preparation choices, not a claim that every current portal rule was verified.

General Elsevier highlights guidance specifies three to five bullets and a maximum of 85 characters per bullet: https://www.elsevier.com/researcher/author/tools-and-resources/highlights . Four compliant bullets are supplied.

General graphical-abstract guidance is at https://www.elsevier.com/researcher/author/tools-and-resources/graphical-abstract . The supplied diagram is drawn with plotting code, without generative image synthesis. Pixel size is 3984 by 1593.

General AI policy is at https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals . AI-assisted coding is identified in Methods and manuscript preparation assistance is declared. The author must approve the final account of actual use.

Elsevier's general sharing policy permits preprint sharing, subject to exceptions and journal rules: https://www.elsevier.com/about/policies-and-standards/sharing . A definitive JMGM-specific ChemRxiv/bioRxiv eligibility statement could not be verified. Do not treat a publisher-wide policy as confirmation of repository scope or the current journal exception list.

CRediT roles follow https://credit.niso.org/contributor-roles-defined/ . Software references were checked at https://www.rdkit.org/ and https://pymol.org/ . The 8ZX5 publication was checked at https://www.nature.com/articles/s41422-024-01044-w and https://www.rcsb.org/structure/8ZX5 . Access date: 17 October 2026.
'''
documents=[('Title_Page.docx','GPR55 manuscript title page',title+'\n\nAyush Kumar Dewangan\n\n'+aff+'\n\nSole author and corresponding author\n\nEmail: [EMAIL]\n\nTarget journal: Journal of Molecular Graphics and Modelling\n\nRequested route: subscription'),('Highlights.docx','GPR55 research highlights','\n\n'.join('• '+h for h in highlights)),('Cover_Letter.docx','GPR55 manuscript cover letter',cover),('Declarations.docx','GPR55 manuscript declarations',declarations),('Submission_Checklist.docx','GPR55 submission checklist',check)]
for filename,heading,content in documents:
 doc=docbase(short=True);doc.add_paragraph(heading,'Title')
 for block in content.split('\n\n'):
  if block.strip() in ['', '---']:continue
  if block.startswith('# '):continue
  if block.startswith('## '):doc.add_heading(block[3:],1)
  elif block.startswith('- '):
   for l in block.splitlines():para(doc,l.removeprefix('- '),'List Bullet')
  else:para(doc,block)
 save_doc(doc,filename)
(OUT/'Highlights.txt').write_text('\n'.join(highlights)+'\n',encoding='utf8');(OUT/'Cover_Letter.md').write_text('# GPR55 manuscript cover letter\n\n'+cover,encoding='utf8');(OUT/'Submission_Checklist.md').write_text(check,encoding='utf8')
doc=docbase();doc.add_paragraph('GPR55 figure captions','Title')
for f in manifest:
 p=doc.add_heading(f['title'],2);bookmark(p,'figure_'+str(f['number']));para(doc,f['caption']);para(doc,'File: '+f['png'],'Caption')
doc.add_heading('References cited in captions',1)
captionrefs=set(int(n) for c in captions.values() for m in re.finditer(r'\[(\d+(?:,\d+)*)\]',c) for n in m[1].split(','))
for r in refrows:
 if r['number'] in captionrefs:p=para(doc,f'[{r["number"]}] '+r['text']);bookmark(p,'ref_'+str(r['number']))
save_doc(doc,'Figure_Captions.docx')
# Supplementary metrics are generated from source summaries, never manually transcribed.
rows=[['Compound and site','Frames','Mean min heavy distance nm','Mean atom pairs <0.6 nm','Mean hydrogen bonds','Final ligand RMSD nm','Initial pocket defined']]
for s in summaries:
 m=s['metrics'];rows.append([label(s['system']),str(s['frames']),f'{m["minimum_heavy_atoms_nm"]["mean"]:.3f}',f'{m["atom_pairs_lt_0p6nm"]["mean"]:.2f}',f'{m["hydrogen_bonds"]["mean"]:.3f}',f'{m["receptor_fitted_ligand_heavy_rmsd_nm"]["final"]:.3f}','Yes' if s['initial_pocket_defined'] else 'No'])
settings=json.loads((WORK/'production_settings.json').read_text());settingrows=[['Compound and site','Executed dt fs','Trajectory frames','Saved spacing ps','Temperature K']]
for z in settings:
 s=next(v for v in summaries if v['system']==z['system']);logs='\n'.join(z.get('log_settings',[]));match=re.search(r'\bdt\s*=\s*([.\d]+)',logs);dt=float(match[1])*1000 if match else None;assert dt in [2,4]
 settingrows.append([label(s['system']),str(round(dt)),str(s['frames']),str(round(100000/(s['frames']-1))),'303.15'])
supp='# GPR55 supplementary information\n\n[Main manuscript](GPR55_Manuscript_Final.md) · [Figure index](Figure_Index.md)\n\nThe supplementary records define corrected interaction metrics and distinguish executed production settings from mutable saved MDP files. These records support interpretation of the retained trajectories and do not repair initial ligand placement or replace full production inputs.\n\n'
doc=docbase();doc.add_paragraph('GPR55 supplementary information','Title');para(doc,'Corrected interaction metrics and executed production settings for the twelve retained systems. Initial contact failures limit intended-site interpretation; full atom ordering, chemistry and geometry definitions accompany the numerical data.')
landscape(doc)
for n,heading,r in [('S1','Corrected trajectory interaction metrics',rows),('S2','Executed production settings and observed frame spacing',settingrows)]:
 p=doc.add_heading('Table '+n+' '+heading,2);bookmark(p,'table_'+n);addtable(doc,r)
 if n=='S1':para(doc,'Means use every saved production frame. Atom-pair counts include explicit hydrogen. An initial pocket requires a protein–ligand heavy-atom contact below 0.6 nm in the first saved frame. Final ligand RMSD uses receptor Cα alignment and is relative to that initial configuration.','Caption')
 else:para(doc,'Executed log timesteps take precedence over inconsistent saved MDP files. AM251 P0 includes a documented shorter segment followed by retained trajectory extension to 100 ns. Reduced topologies show protein hydrogen masses of 3.024 Da and ligand hydrogen masses of 1.008 Da. Full production constraints and mass treatment require review before certifying integration validity.','Caption')
 supp+=f'<a id="table-{n.lower()}"></a>\n\n## Table {n} {heading}\n\n| '+' | '.join(r[0])+' |\n| '+' | '.join(['---']*len(r[0]))+' |\n'+'\n'.join('| '+' | '.join(v)+' |' for v in r[1:])+'\n\n'
 doc.add_page_break()
sf=next(f for f in manifest if f['number']=='S1');figure(doc,sf);save_doc(doc,'Supplementary_Information.docx')
supp+='<a id="figure-s1"></a>\n\n## '+sf['title']+'\n\n!['+sf['title']+']('+sf['png']+')\n\n'+sf['caption']+'\n\nInitial-pocket and hydrogen-bond definitions follow the main Methods. Independent numerical checks passed for the first, middle and final frame of all twelve systems.\n'
(OUT/'Supplementary_Information.md').write_text(supp,encoding='utf8')
for f in ['all_systems_summary.csv','all_systems_summary.json','CORRECTED_ANALYSIS_REPORT.md','FINAL_QA.json']:
 shutil.copy2(ROOT/'corrected_analysis'/f,OUT/'supporting'/f)
for s in summaries:
 target=OUT/'supporting'/s['system'];target.mkdir(exist_ok=True)
 for f in ['corrected_metrics.csv','summary.json']:shutil.copy2(ROOT/'corrected_analysis'/s['system']/f,target/f)
for f in ['proposed_changes.json','UPDATED_PROPOSED_CHANGES.md','mmgbsa_audit.json','dft_evidence.json','chemistry_evidence.json','provenance_evidence.json']:
 shutil.copy2(ROOT/f,OUT/'supporting'/f)
for f in ['recalculate_interactions.py','validate_corrected_analysis.py','validate_reference_coordinates.py','validate_ligand_chemistry.py','crosscheck_ligand_identities.py','RUN_CORRECTED_ANALYSIS.ps1','FETCH_REQUIRED_INPUTS.ps1','analysis_software_versions.txt','required_analysis_files.txt']:
 shutil.copy2(ROOT/f,OUT/'reproducibility'/f)
for f in ['production_settings.json','descriptor_stats.json','PCA_DCCM_methods.json','reference_verification.json']:
 shutil.copy2(WORK/f,OUT/'supporting'/f)
shutil.copytree(WORK/'descriptor_inputs',OUT/'supporting'/'original_protein_descriptors',dirs_exist_ok=True)
shutil.copytree(ROOT/'ligand_inputs',OUT/'supporting'/'ligand_structures',dirs_exist_ok=True)
for p in WORK.glob('*_receptor_PCA_DCCM.npz'):shutil.copy2(p,OUT/'supporting'/p.name)
for p in Path(__file__).parent.glob('*.py'):
 if p.name not in ['build_final_figures.py','build_final_package.py','validate_final_package.py','render_packaged_adapter.py']:continue
 target=OUT/'reproducibility'/p.name
 if p.resolve()!=target.resolve():shutil.copy2(p,target)
for p in Path(__file__).parent.glob('*final*.ps1'):
 target=OUT/'reproducibility'/p.name
 if p.resolve()!=target.resolve():shutil.copy2(p,target)
readme='''# GPR55 final manuscript package

Start with [the Word manuscript](GPR55_Manuscript_Final.docx) or [the linked Markdown manuscript](GPR55_Manuscript_Final.md). The [figure index](Figure_Index.md) maps every figure number to its exact file, caption, panel identity and primary source. Keep this folder structure intact so relative Markdown links continue to work.

Read the [submission checklist](Submission_Checklist.md) before uploading. Final author review, the [EMAIL] placeholder, current journal portal rules and stated scientific provenance limitations remain. The package has not been submitted and is not certified submission-ready.

The sole author is Ayush Kumar Dewangan. The acknowledgement states only where the project was performed. No supervisor is named.

Figures 4–11 are plotted from retained numerical outputs; Figures 12–14 were regenerated from matching reduced trajectories. Figure 14 now uses the actual MD temperature of 303.15 K. Original molecular renders are assembled with corrected labels for Figures 1, 2 and 15–17. Every figure has PNG, TIFF and SVG assets. Vector labels do not turn underlying molecular raster renderings into vector images.

Reanalysis input trajectories remain in the parent submission folder, avoiding duplicate large downloads. Reproducibility scripts retain the original absolute ROOT and data locations; change these constants to relocate the workflow. Historical original simulation input files remain on G: and have not been modified. The package's supporting folder contains numerical metrics, checksums, metadata and the retained per-system summaries. No MD simulation was rerun.

The canonical content model is final_content_model.json in the build work folder. build_final_figures.py creates assets and the figure manifest; build_final_package.py builds Markdown and eight editable Word documents from the same names and content. The original audited V2 remains unchanged.
'''
(OUT/'README.md').write_text(readme,encoding='utf8')
(OUT/'supporting'/'final_content_model.json').write_text(json.dumps(model,ensure_ascii=False,indent=2),encoding='utf8')
fileindex='# GPR55 package file index\n\n[Start here](README.md) · [Main manuscript](GPR55_Manuscript_Final.md) · [Figure index](Figure_Index.md) · [Submission checklist](Submission_Checklist.md)\n\n'
for folder,heading in [('', 'Documents and navigation'),('figures','Scientific figures'),('supporting','Data and provenance'),('reproducibility','Commands and source code')]:
 fileindex+='## '+heading+'\n\n'
 paths=sorted((OUT/folder).glob('*')) if not folder else sorted((OUT/folder).rglob('*'))
 for p in paths:
  if p.is_file() and p.name!='File_Index.md':
   relative=p.relative_to(OUT).as_posix();fileindex+='- ['+relative+']('+relative+')\n'
 fileindex+='\n'
(OUT/'File_Index.md').write_text(fileindex,encoding='utf8')
# All changes remain reviewable, including the completed final pass.
import difflib
diff=''.join(difflib.unified_diff(src.splitlines(True),md.splitlines(True),fromfile='Audited_V2_read_only',tofile='Final_manuscript_linked'))
(OUT/'supporting'/'Manuscript_Before_After.diff').write_text(diff,encoding='utf8')
print('MANUSCRIPT_WORDS',len(re.findall(r'\b\w+\b',md)),'ABSTRACT_WORDS',len(body.split('## Abstract')[1].split('## Introduction')[0].split()),'FIGURES',len(manifest),'REFERENCES',len(refrows),'NO_INITIAL',noinit,flush=True)
