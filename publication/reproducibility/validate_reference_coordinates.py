from pathlib import Path
import sys,json
ROOT=Path(r'E:\Thesis\_PUBLICATION_PACKAGE\submission');sys.path.insert(0,str(ROOT/'analysis_runtime'));import mdtraj as md,numpy as np
results=[]
for x in json.loads((ROOT/'trajectory_index_check.json').read_text()):
 s=x['system'];p=ROOT/'analysis_inputs'/s;top=md.load_prmtop(str(p/'COM.prmtop'));ref=md.load_pdb(str(p/'complex_ref.pdb'));tr=md.load_frame(str(p/'complex.xtc'),0,top=top);v=tr.xyz[0]-ref.xyz[0];box=tr.unitcell_vectors[0];v=(v@np.linalg.inv(box)-np.rint(v@np.linalg.inv(box)))@box;delta=np.linalg.norm(v,axis=1);res=dict(system=s,atoms=top.n_atoms,max_first_frame_reference_difference_nm=float(delta.max()),status='PASS' if delta.max()<.001 else 'INVESTIGATE');results.append(res);print(s,res['status'],res['max_first_frame_reference_difference_nm'],flush=True)
(ROOT/'corrected_analysis/reference_coordinate_validation.json').write_text(json.dumps(results,indent=2));assert all(x['status']=='PASS' for x in results)
