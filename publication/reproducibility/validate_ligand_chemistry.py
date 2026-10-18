from pathlib import Path
import sys,json
ROOT=Path(r'E:\Thesis\_PUBLICATION_PACKAGE\submission');sys.path.insert(0,str(ROOT));import recalculate_interactions as c
results=[]
for v in json.loads((ROOT/'trajectory_index_check.json').read_text()):
 s=v['system'];top=c.md.load_prmtop(str(ROOT/'analysis_inputs'/s/'COM.prmtop'));lig=[a.index for a in top.atoms if a.residue.name=='UNL'];name='AM251_pubchem_2125.sdf' if s.startswith('AM251') else 'CHEMBL432162.sdf' if s.startswith('CHEMBL') else c.re_sdf(s)
 try:
  trips,chem=c.chemistry(top,ROOT/'ligand_inputs'/name,lig);results.append(dict(system=s,status='PASS',triplets=len(trips),chemistry=chem));print(s,'chemical mapping PASS','donors',len(chem['ligand_donors']),'acceptors',len(chem['ligand_acceptors']),flush=True)
 except Exception as ex:results.append(dict(system=s,status='FAIL',error=str(ex)));print(s,'FAIL',str(ex),flush=True)
(ROOT/'corrected_analysis/chemical_mapping_validation.json').write_text(json.dumps(results,indent=2,default=lambda v:v.item()))
assert all(v['status']=='PASS' for v in results)
