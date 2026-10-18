from pathlib import Path
import sys,json,csv
ROOT=Path(r'E:\Thesis\_PUBLICATION_PACKAGE\submission');sys.path.insert(0,str(ROOT));import recalculate_interactions as calc
import numpy as np,mdtraj as md
checks=[]
for system in (sys.argv[1:] or [x['system'] for x in json.loads((ROOT/'trajectory_index_check.json').read_text())]):
 src=ROOT/'analysis_inputs'/system;out=ROOT/'corrected_analysis'/system;s=json.loads((out/'summary.json').read_text());data=np.genfromtxt(out/'corrected_metrics.csv',delimiter=',',names=True);top=md.load_prmtop(str(src/'COM.prmtop'));atoms=list(top.atoms);lig=np.array([a.index for a in atoms if a.residue.name=='UNL']);protein=np.array([a.index for a in atoms if a.residue.name!='UNL']);lh=[i for i in lig if atoms[i].element.symbol!='H'];ph=[i for i in protein if atoms[i].element.symbol!='H'];sdf='AM251_pubchem_2125.sdf' if system.startswith('AM251') else 'CHEMBL432162.sdf' if system.startswith('CHEMBL') else calc.re_sdf(system);trips,chem=calc.chemistry(top,ROOT/'ligand_inputs'/sdf,lig)
 def pbc(v,box):return (v@np.linalg.inv(box)-np.rint(v@np.linalg.inv(box)))@box
 ref=md.load_pdb(str(src/'complex_ref.pdb'));ca=np.array([a.index for a in ref.topology.atoms if a.name=='CA' and a.residue.chain.chain_id==s['receptor_chain_id']]);initial=md.load_frame(str(src/'complex.xtc'),0,top=top);initial.make_molecules_whole(inplace=True)
 pocket=set(s['initial_pocket_residues']);pca=np.array([i for i in ca if calc.residue_label(ref,i) in pocket])
 if len(pca)<3:
  vals=pbc(initial.xyz[0,ca,None,:]-initial.xyz[0,lh][None,:,:],initial.unitcell_vectors[0]);nearest=np.linalg.norm(vals,axis=2).min(1);pca=ca[np.argsort(nearest)[:8]]
 def image_lig(tr):
  tr.make_molecules_whole(inplace=True);box=tr.unitcell_vectors[0].astype(float);delta=tr.xyz[0,pca].mean(0)-tr.xyz[0,lh].mean(0);tr.xyz[0,lig]+=np.rint(delta@np.linalg.inv(box))@box;return tr
 initial=image_lig(initial);ref_center=initial.xyz[0,ca].astype(float).mean(0)

 for frame in [0,len(data)//2,len(data)-1]:
  tr=md.load_frame(str(src/'complex.xtc'),frame,top=top);xyz=tr.xyz[0].astype(float);box=tr.unitcell_vectors[0].astype(float);assert np.allclose(box,np.diag(np.diag(box)),atol=1e-5),'Nonorthogonal cell needs independent nearest-lattice search'
  vectors=xyz[protein,None,:]-xyz[lig][None,:,:];dist=np.linalg.norm(pbc(vectors,box),axis=2);heavy=np.linalg.norm(pbc(xyz[ph,None,:]-xyz[lh][None,:,:],box),axis=2)
  assert abs(dist.min()-data['minimum_all_atoms_nm'][frame])<2e-5
  assert abs(heavy.min()-data['minimum_heavy_atoms_nm'][frame])<2e-5
  assert (dist<.6).sum()==data['atom_pairs_lt_0p6nm'][frame]
  assert (dist<.35).sum()==data['atom_pairs_lt_0p35nm'][frame]
  n=0
  for donor,h,acc in trips:
   dh=pbc(xyz[donor]-xyz[h],box);ah=pbc(xyz[acc]-xyz[h],box);da=pbc(xyz[donor]-xyz[acc],box);cos=np.dot(dh,ah)/(np.linalg.norm(dh)*np.linalg.norm(ah));angle=np.degrees(np.arccos(np.clip(cos,-1,1)))
   n+=int(np.linalg.norm(ah)<.25 and np.linalg.norm(da)<.35 and angle>150)
  assert n==data['hydrogen_bonds'][frame],(system,frame,n,data['hydrogen_bonds'][frame])
  aligned=image_lig(tr);mobile=aligned.xyz[0,ca].astype(float);mobile_center=mobile.mean(0);u,sv,vt=np.linalg.svd((mobile-mobile_center).T@(initial.xyz[0,ca].astype(float)-ref_center));rotation=u@vt
  if np.linalg.det(rotation)<0:u[:,-1]*=-1;rotation=u@vt
  fitted=(aligned.xyz[0,lh].astype(float)-mobile_center)@rotation+ref_center;rmsd=np.sqrt(np.mean(np.sum((fitted-initial.xyz[0,lh])**2,axis=1)))
  assert abs(rmsd-data['receptor_fitted_ligand_heavy_rmsd_nm'][frame])<1e-4,(system,frame,'RMSD mismatch',rmsd,data['receptor_fitted_ligand_heavy_rmsd_nm'][frame])
  checks.append(dict(system=system,frame=frame,time_ns=float(data['time_ns'][frame]),minimum_all_nm=float(dist.min()),minimum_heavy_nm=float(heavy.min()),contacts_0p6nm=int((dist<.6).sum()),hydrogen_bonds=n,independent_ligand_rmsd_nm=float(rmsd),result='PASS'))
 assert abs(data['receptor_fitted_ligand_heavy_rmsd_nm'][0])<1e-4
 assert len(data)==s['frames'] and data['time_ns'][0]==0 and data['time_ns'][-1]==100
 print('PASS',system,flush=True)
(ROOT/('corrected_analysis/independent_validation.json' if len(checks)==36 else 'corrected_analysis/independent_validation_partial.json')).write_text(json.dumps(dict(method='Independent NumPy periodic distances, dot-product hydrogen-bond angles and SVD receptor-fit ligand RMSD on first/middle/final frames; compared with all production metrics; 36 frame checks',checks=checks),indent=2))
print('ALL',len(checks),'FRAME CHECKS PASSED',flush=True)

