from pathlib import Path
from collections import Counter
import json,re,zipfile,shutil,hashlib
from lxml import etree as E
BASE=Path(__file__).resolve().parents[1]
OUT=BASE/'outputs/GPR55_Publication_Package_Proofread'
SOURCE=BASE/'outputs/GPR55_Publication_Package_Equations'
NS={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
W='{'+NS['w']+'}'
CHANGES=[
 ('Materials and Methodology','Materials and Methods','Section terminology'),
 ('Endpoint MM/GBSA estimates used','Endpoint molecular mechanics/generalised Born surface area (MM/GBSA) estimates used','Define MM/GBSA in the abstract'),
 ('100 ns membrane-embedded simulations','100 ns membrane-embedded molecular dynamics (MD) simulations','Define MD in the main text'),
 ('ADMET profiling','absorption, distribution, metabolism, excretion and toxicity (ADMET) profiling','Define ADMET'),
 ('the intracellular GPR55-G13 contact surface (PPI)','the intracellular GPR55–miniGα13 protein–protein interface (PPI)','Clarify interface nomenclature'),
 ('End-point molecular mechanics','Endpoint molecular mechanics','Consistent endpoint terminology'),
 ('end-point model','endpoint model','Consistent endpoint terminology'),
 ('an experimental-reference pose RMSD was not documented','a root-mean-square deviation (RMSD) from the experimental reference pose was not documented','Define RMSD and clarify the missing benchmark'),
 ('cached historical jobs cannot all be authenticated from that code','the executed settings of all historical cached jobs cannot be verified from the code alone','Clarify cached-job provenance'),
 ('cached-job settings and missing result unresolved','cached-job settings and missing results unresolved','Grammar'),
 ('Predicted Ames mutagenicity or hERG inhibition probability','Predicted Ames mutagenicity or human ether-à-go-go-related gene (hERG) channel inhibition probability','Define hERG'),
 ('DILI, CYP and transport predictions','Drug-induced liver injury (DILI), cytochrome P450 (CYP) and transport predictions','Define DILI and CYP'),
 ('radius of gyration, SASA and per-residue backbone RMSF','radius of gyration, solvent-accessible surface area (SASA) and per-residue backbone root-mean-square fluctuation (RMSF)','Define trajectory descriptors'),
 ('Dynamic cross correlations were calculated as','Dynamic cross-correlation matrix (DCCM) elements were calculated as','Define DCCM'),
 ('Principal components were obtained separately for each system','The displacement vectors are measured relative to each atom’s trajectory mean, and angle brackets denote averages over saved frames. Principal component analysis (PCA) was performed separately for each system','Explain correlation notation and define PCA'),
 ('at 303.15 K; empty bins were masked','at 303.15 K. The occupancy ratio compares each occupied bin with the most populated bin, and R denotes the molar gas constant; empty bins were masked','Explain occupancy equation notation'),
 ('Descriptors were recalculated from the output orbital energies:','Descriptors were recalculated from the highest occupied molecular orbital (HOMO) and lowest unoccupied molecular orbital (LUMO) energies:','Define frontier orbitals'),
 ('not uniform-level binding or activity comparisons','not directly comparable measures of binding or activity','Clarify basis-set limitation'),
 ('High-throughput virtual screening and precision docking','Molecular docking and virtual screening','Remove undefined precision-docking label'),
 ('Corrected interactions and receptor PCA/DCCM','Corrected interactions and receptor principal component and correlation analyses','Clarify software role'),
 ('DFT optimisation, FMO analysis, MEP surfaces','DFT optimisation, frontier orbitals and electrostatic potentials','Clarify software role'),
 ('GI absorption and BBB permeation are predictions, not measured transport.','MW, molecular weight; HBD, hydrogen-bond donors; HBA, hydrogen-bond acceptors; TPSA, topological polar surface area; GI, gastrointestinal; BBB, blood–brain barrier. GI absorption and BBB permeation are predictions, not measurements of transport.','Define physicochemical table abbreviations'),
 ('0.532*','0.532','Remove unexplained Table 7 asterisk without changing its value'),
 ('AMES Prob.','Ames probability','Consistent assay label'),
 ('hERG Prob.','hERG probability','Expand table heading'),
 ('DILI Prob.','DILI probability','Expand table heading'),
 ('The 0.60 threshold concerns Ames and hERG computational triage only.','The 0.60 threshold applies only to Ames mutagenicity and hERG inhibition predictions. DILI denotes drug-induced liver injury.','Clarify Table 7 threshold scope'),
 ('mean atom-pair counts below 0.6 nm from 0 to 2168.20','mean atom-pair counts below 0.6 nm ranged from 0 to 2,168.20','Parallel construction and number punctuation'),
 ('and mean hydrogen-bond counts from 0 to 0.558','and mean hydrogen-bond counts ranged from 0 to 0.558','Parallel construction'),
 ('They provide no evidence of antagonist activity','These analyses do not establish antagonist activity','Keep inference within the analysis scope'),
 ('every screened P0 candidate','every selected P0 candidate','Restrict endpoint comparisons to the simulated cohort'),
 ('all screened orthosteric candidates','all selected orthosteric candidates','Restrict highlight to the simulated cohort'),
 ('most favourable screened P3 candidate','most favourable selected P3 candidate','Restrict endpoint ranking to the simulated cohort'),
 ('Most negative screened P3 estimate','Most negative selected P3 estimate','Restrict summary to the simulated cohort'),
 ('no ECL2 assignment','no second extracellular loop (ECL2) assignment','Define ECL2'),
 ('Compound 11569386 has electrophilicity','Compound 11569386 has an electrophilicity of','Grammar'),
 ('No universal common plateau is inferred.','No common plateau is inferred.','Remove redundant wording'),
 ('Regenerated ligand configurations at','Ligand configurations extracted from the retained trajectories at','Clarify figure content'),
 ('They do not establish electronic transfer to GPR55.','They do not establish charge transfer to GPR55.','Consistent electronic terminology'),
 ('Dipoles agree with the original single-point output values.','H and L denote the HOMO and LUMO energies, respectively. Dipole moments agree with the original single-point output values.','Define Table 12 symbols'),
 ('Mean min heavy distance nm','Mean minimum heavy-atom distance (nm)','Clarify supplementary table heading'),
 ('Mean atom pairs <0.6 nm','Mean atom-pair count (<0.6 nm)','Clarify supplementary table heading'),
 ('Final ligand RMSD nm','Final ligand RMSD (nm)','Standard unit notation'),
 ('Initial pocket defined','Initial contact pocket defined','Clarify supplementary table heading'),
 ('Executed dt fs','Executed timestep (fs)','Clarify supplementary table heading'),
 ('Saved spacing ps','Saved frame spacing (ps)','Standard unit notation'),
 ('Temperature K','Temperature (K)','Standard unit notation'),
 ('the first, middle and final frame of all twelve systems','the first, middle and final frames of all twelve systems','Plural agreement'),
 ('Dear Editor in Chief,','Dear Editor-in-Chief,','Cover-letter salutation'),
 ('article in Journal of Molecular Graphics and Modelling','article in the Journal of Molecular Graphics and Modelling','Grammar'),
 ('The main result is that the docking-derived order did not survive endpoint evaluation.','The main result is that candidate rankings changed between docking and endpoint evaluation.','Clear cover-letter result'),
 ('Matched atom analysis','Atom-matched analysis','Consistent highlight terminology'),
 ('for protein but is not assumed for every ligand','for the protein but is not assumed for every ligand','Grammar'),
 ('principal component sampling and projected free energy','principal component sampling and projected energy','Avoid overstating occupancy-derived energies'),
 ('Principal component sampling and projected free energy','Principal component sampling and projected energy','Consistent Figure 14 title'),
 ('Receptor aligned ligand heavy atom RMSD','Receptor-aligned ligand heavy-atom RMSD','Consistent figure terminology'),
 ('Protein-Ligand Interaction Analysis','Protein–Ligand Interaction Analysis','Consistent typography'),
 ('HOMO-LUMO gap','HOMO–LUMO gap','Consistent orbital-gap typography'),
 ('ligand-receptor systems','ligand–receptor systems','Consistent typography'),
 ('receptor-ligand electronic calculations','receptor–ligand electronic calculations','Consistent typography'),
]
SPELL={'Reprioritization':'Reprioritisation','Prioritization':'Prioritisation','prioritization':'prioritisation','prioritizing':'prioritising','prioritized':'prioritised','Prioritized':'Prioritised','Deprioritized':'Deprioritised','Deprioritization':'Deprioritisation','characterized':'characterised','characterization':'characterisation','summarized':'summarised','summarize':'summarise','generalization':'generalisation','generalized':'generalised','parameterized':'parameterised','minimization':'minimisation','optimization':'optimisation','modeled':'modelled','normalized':'normalised','organization':'organisation','visualization':'visualisation','Visualization':'Visualisation','artifacts':'artefacts','Artifact':'Artefact'}
BIB={'Szentpály Lv':'Szentpály LV','An N ⋅log( N )':'An N·log(N)','Self–Consistent':'Self-Consistent','Gaussian–Type':'Gaussian-Type'}
def proofread(s,bibliography=False):
 if bibliography:
  for a,b in BIB.items():s=s.replace(a,b)
  # Standardise page and volume ranges without changing DOI URLs.
  before,sep,url=s.partition('https:');return re.sub(r'(?<=\d)-(?=\d)','–',before)+sep+url
 for a,b,_ in CHANGES:s=s.replace(a,b)
 for a,b in SPELL.items():s=re.sub(r'\b'+re.escape(a)+r'\b',b,s)
 return s.replace('Formal analysis, Visualisation, Writing','Formal analysis, Visualization, Writing')
def replace_text(p,new):
 nodes=list(p.iter(W+'t'));old=''.join(n.text or '' for n in nodes)
 # Replace only changed spans, preserving fields, links, subscript runs and math.
 import difflib
 for op,i,j,a,b in reversed(list(difflib.SequenceMatcher(a=old,b=new,autojunk=False).get_opcodes())):
  if op=='equal':continue
  offset=0;targets=[]
  for n in nodes:
   t=n.text or '';left=offset;right=offset+len(t);offset=right
   if (right>i and left<j) or (i==j and left<=i<=right):targets.append((n,left,right,t))
  if not targets:continue
  if i==j:targets=targets[:1]
  for index,(n,left,right,t) in enumerate(targets):
   n.text=t[:max(0,i-left)]+(new[a:b] if index==0 else '')+t[max(0,j-left):]
   n.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
  # Later edits operate at earlier offsets; refresh node values, not their order.
def transform_object(value,key=''):
 if isinstance(value,dict):
  if 'number' in value and 'text' in value and key=='references':
   return {k:proofread(v,True) if k=='text' else v for k,v in value.items()}
  return {k:transform_object(v,k) for k,v in value.items()}
 if isinstance(value,list):return [transform_object(v,key) for v in value]
 if isinstance(value,str):return proofread(value)
 return value
def main():
 if not OUT.exists():shutil.copytree(SOURCE,OUT)
 changes=[];invariants=[]
 for path in OUT.glob('*.docx'):
  with zipfile.ZipFile(path) as z:data={n:z.read(n) for n in z.namelist()}
  root=E.fromstring(data['word/document.xml'])
  original_math=[E.tostring(x) for x in root.xpath('//m:oMath',namespaces=NS)]
  original_links=[E.tostring(x) for x in root.xpath('//w:hyperlink',namespaces=NS)]
  count=0
  for p in root.xpath('//w:p',namespaces=NS):
   s=''.join(n.text or '' for n in p.iter(W+'t'))
   bib=bool(p.xpath('.//w:bookmarkStart[starts-with(@w:name,"ref_")]',namespaces=NS))
   new=proofread(s,bib)
   if s!=new:replace_text(p,new);count+=1;changes.append(dict(file=path.name,before=s,after=new))
  # Unicode mathematical minus signs in the DFT numeric table.
  for t in root.xpath('//w:tbl',namespaces=NS):
   header=''.join(t.xpath('./w:tr[1]//w:t/text()',namespaces=NS))
   if 'HOMO' in header and 'LUMO' in header:
    for n in t.xpath('./w:tr[position()>1]//w:t',namespaces=NS):
     if re.match(r'^-\d',n.text or ''):n.text='−'+n.text[1:]
  assert original_math==[E.tostring(x) for x in root.xpath('//m:oMath',namespaces=NS)],path.name+' equation changed'
  anchors=lambda x:[h.get(W+'anchor') or h.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id') for h in x.xpath('//w:hyperlink',namespaces=NS)]
  with zipfile.ZipFile(path) as z:oldroot=E.fromstring(z.read('word/document.xml'))
  assert anchors(oldroot)==anchors(root),path.name+' hyperlink targets changed'
  if count or path.name=='GPR55_Manuscript_Final.docx':
   data['word/document.xml']=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
   temp=path.with_suffix('.proofreading.docx')
   with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED) as z:
    for n,b in data.items():z.writestr(n,b)
   temp.replace(path)
  invariants.append(dict(file=path.name,edited_paragraphs=count,equations_preserved=len(original_math),hyperlink_targets_preserved=len(original_links)))
 for path in [*OUT.glob('*.md'),OUT/'Highlights.txt']:
  s=path.read_text(encoding='utf8');head,sep,refs=s.partition('## References')
  s=proofread(head)+sep+(proofread(refs,True) if sep else '')
  if path.name=='GPR55_Manuscript_Final.md':s=re.sub(r'(?<=\| )-(?=\d)','−',s)
  path.write_text(s,encoding='utf8')
 modelpath=OUT/'supporting/final_content_model.json';model=transform_object(json.loads(modelpath.read_text(encoding='utf8')))
 for t in model['tables']:
  if t['number']==12:t['rows']=[[re.sub(r'^-(?=\d)','−',v) for v in row] for row in t['rows']]
 modelpath.write_text(json.dumps(model,ensure_ascii=False,indent=2),encoding='utf8')
 (OUT/'figure_manifest.json').write_text(json.dumps(model['figures'],ensure_ascii=False,indent=2),encoding='utf8')
 shutil.copy2(BASE/'work/reference_metadata_proofread.json',OUT/'supporting/REFERENCE_METADATA_PROOFREAD.json')
 (OUT/'supporting/PROOFREADING_CHANGE_LOG.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2),encoding='utf8')
 (OUT/'supporting/PROOFREADING_INVARIANTS.json').write_text(json.dumps(invariants,indent=2),encoding='utf8')
 print(json.dumps(invariants,indent=2))
if __name__=='__main__':main()
