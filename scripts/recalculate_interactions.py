from pathlib import Path
import os,sys
os.environ.setdefault('OMP_NUM_THREADS','1')
import argparse
parser=argparse.ArgumentParser(description='Recompute corrected GPR55 interaction metrics from local reduced trajectories; no downloads.')
parser.add_argument('--input-root',type=Path,required=True,help='Directory containing analysis_inputs/ and ligand_inputs/')
parser.add_argument('--output',type=Path,required=True,help='Destination directory for system results')
parser.add_argument('--recompute',action='store_true',help='Recompute systems with an existing summary')
parser.add_argument('systems',nargs='*',help='System directory names; default all local analysis input directories')
args=parser.parse_args()
ROOT=args.input_root.resolve()
import mdtraj as md,numpy as np,json,csv,hashlib,time
from rdkit import Chem
from rdkit.Chem import Lipinski,rdMolDescriptors
from collections import Counter,defaultdict
from scipy.spatial import cKDTree
OUT=args.output.resolve();OUT.mkdir(parents=True,exist_ok=True)

def element_graph(mol):
 rw=Chem.RWMol();old=[]
 for a in mol.GetAtoms():
  if a.GetAtomicNum()==1:continue
  z=Chem.Atom(a.GetAtomicNum());z.SetNoImplicit(True);z.SetIsotope(1+sum(n.GetAtomicNum()==1 for n in a.GetNeighbors()));rw.AddAtom(z);old.append(a.GetIdx())
 idx={a:i for i,a in enumerate(old)}
 for bond in mol.GetBonds():
  a,b=bond.GetBeginAtomIdx(),bond.GetEndAtomIdx()
  if a in idx and b in idx:rw.AddBond(idx[a],idx[b],Chem.BondType.SINGLE)
 return rw.GetMol(),old

def chemistry(top,sdf,ligand):
 atoms=list(top.atoms);adj=defaultdict(list)
 for a,b in top.bonds:adj[a.index].append(b.index);adj[b.index].append(a.index)
 rw=Chem.RWMol();local={}
 for i in ligand:
  a=atoms[i];z=Chem.Atom(a.element.atomic_number);z.SetNoImplicit(True);local[i]=rw.AddAtom(z)
 for a,b in top.bonds:
  if a.index in local and b.index in local:rw.AddBond(local[a.index],local[b.index],Chem.BondType.SINGLE)
 tmol=rw.GetMol();smol=Chem.SDMolSupplier(str(sdf),removeHs=False)[0]
 assert smol is not None,'Invalid SDF'
 smol=Chem.AddHs(smol,addCoords=True)
 tg,tidx=element_graph(tmol);sg,sidx=element_graph(smol)
 assert tg.GetNumAtoms()==sg.GetNumAtoms(),f'Ligand heavy atom mismatch {tg.GetNumAtoms()} vs {sg.GetNumAtoms()}'
 query=sg
 matches=tg.GetSubstructMatches(query,uniquify=False,maxMatches=1000)
 assert matches,'Ligand connectivity or hydrogenation does not match SDF'
 assert len(matches)<1000,'Graph mapping enumeration limit reached'
 donors=set(i for t in Lipinski._HDonors(smol) for i in t)
 # Modern RDKit NumHBA SMARTS v2.0.2 (Lipinski.cpp); excludes aromatic n with X3.
 acceptor_query=Chem.MolFromSmarts('[$([O,S;H1;v2]-[!$(*=[O,N,P,S])]),$([O,S;H0;v2]),$([O,S;-]),$([N;v3;!$(N-*=!@[O,N,P,S])]),$([nH0X2,o,s;+0])]')
 acceptors=set(i for t in smol.GetSubstructMatches(acceptor_query) for i in t)
 assert len(acceptors)==rdMolDescriptors.CalcNumHBA(smol),'Acceptor feature/count mismatch'
 assert len(donors)==rdMolDescriptors.CalcNumHBD(smol),'Donor feature/count mismatch'
 global_by_local={j:i for i,j in local.items()};feature_sets=[]
 for match in matches:
  mapping={sidx[j]:global_by_local[tidx[k]] for j,k in enumerate(match)}
  feature_sets.append((frozenset(mapping[i] for i in donors),frozenset(mapping[i] for i in acceptors)))
 assert len(set(feature_sets))==1,'Chemically ambiguous atom mapping affects donor/acceptor sets'
 ld,la=feature_sets[0]
 # Explicit protein acceptor identities; backbone/amide/guanidinium/protonated N excluded.
 pa=set()
 for a in atoms:
  if a.index in local:continue
  if a.element.symbol=='O':
   if a.residue.name in ['ASH','GLH'] and any(atoms[k].element.symbol=='H' for k in adj[a.index]):continue
   pa.add(a.index)
  if a.element.symbol=='N' and a.residue.name in ['HIS','HID','HIE','HSD','HSE'] and a.name in ['ND1','NE2']:
   if not any(atoms[k].element.symbol=='H' for k in adj[a.index]):pa.add(a.index)
 pd=set(a.index for a in atoms if a.index not in local and a.element.symbol in ['N','O','S'] and any(atoms[k].element.symbol=='H' for k in adj[a.index]))
 triplets=[]
 for ds,acc in [(ld,pa),(pd,la)]:
  for di in ds:
   for hi in adj[di]:
    if atoms[hi].element.symbol=='H':triplets.extend((di,hi,ai) for ai in acc)
 return np.asarray(triplets,dtype=np.int32).reshape(-1,3),dict(ligand_donors=sorted(ld),ligand_acceptors=sorted(la),protein_donors=len(pd),protein_acceptors=len(pa),graph_mappings=len(matches),sdf=str(sdf))

def residue_label(pdb,i):
 a=pdb.topology.atom(int(i));return f'{a.residue.name}{a.residue.resSeq}:{a.residue.chain.chain_id}'

def main(system):
 started=time.time();src=ROOT/'analysis_inputs'/system;dest=OUT/system;dest.mkdir(exist_ok=True)
 top=md.load_prmtop(str(src/'COM.prmtop'));ref=md.load_pdb(str(src/'complex_ref.pdb'))
 assert top.n_atoms==ref.n_atoms
 assert all(a.name==b.name for a,b in zip(top.atoms,ref.topology.atoms)),'Atom order mismatch'
 atoms=list(top.atoms);lig=np.array([a.index for a in atoms if a.residue.name=='UNL'],dtype=int);protein=np.array([a.index for a in atoms if a.residue.name!='UNL'],dtype=int)
 assert len(lig)>0
 ca_chains=Counter(a.residue.chain.index for a in ref.topology.atoms if a.name=='CA' and a.residue.name!='UNL');receptor_chain=[k for k,v in ca_chains.items() if v==280];assert len(receptor_chain)==1,ca_chains
 rec=np.array([a.index for a in ref.topology.atoms if a.residue.chain.index==receptor_chain[0] and a.residue.name!='UNL'],dtype=int)
 ca=np.array([a.index for a in ref.topology.atoms if a.index in set(rec) and a.name=='CA'],dtype=int)
 lh=np.array([i for i in lig if atoms[i].element.symbol!='H']);ph=np.array([i for i in protein if atoms[i].element.symbol!='H'])
 recset=set(rec);allpairs=np.array([(i,j) for i in protein for j in lig],dtype=np.int32);heavy_mask=np.array([atoms[i].element.symbol!='H' and atoms[j].element.symbol!='H' for i,j in allpairs]);rec_mask=np.array([i in recset for i,j in allpairs]);hrec_mask=heavy_mask & rec_mask
 sdfname='AM251_pubchem_2125.sdf' if system.startswith('AM251') else ('CHEMBL432162.sdf' if system.startswith('CHEMBL') else re_sdf(system))
 triplets,chem=chemistry(top,ROOT/'ligand_inputs'/sdfname,lig)
 initial=md.load_frame(str(src/'complex.xtc'),0,top=top);initial.make_molecules_whole(inplace=True)
 firstdist=md.compute_distances(initial,allpairs,periodic=True)[0]
 pocket_res={atoms[i].residue.index for (i,j),v in zip(allpairs[heavy_mask],firstdist[heavy_mask]) if v<.6}
 initial_pocket_defined=bool(pocket_res)
 pocket_ca=np.array([i for i in ca if atoms[i].residue.index in pocket_res])
 if len(pocket_ca)<3:
  ca_pairs=np.array([(i,j) for i in ca for j in lh],dtype=np.int32);cd=md.compute_distances(initial,ca_pairs,periodic=True)[0].reshape(len(ca),len(lh)).min(1);pocket_ca=ca[np.argsort(cd)[:8]]
  print(system,'initial pocket contacts',len(pocket_res),'minimum heavy distance',float(firstdist[heavy_mask].min()),'using nearest CAs for periodic image only',flush=True)
 pocket_mask=heavy_mask & np.array([atoms[i].residue.index in pocket_res for i,j in allpairs])
 # Put ligand in the periodic image nearest the initial receptor pocket.
 def whole_image(tr):
  tr.make_molecules_whole(inplace=True)
  for f in range(tr.n_frames):
   box=tr.unitcell_vectors[f];delta=tr.xyz[f,pocket_ca].mean(0)-tr.xyz[f,lh].mean(0);shift=np.rint(delta@np.linalg.inv(box))@box;tr.xyz[f,lig]+=shift
  return tr
 initial=whole_image(initial);lig0=initial.xyz[0,lh].copy();rows=[];hb_occup=np.zeros(len(triplets),dtype=int)
 for tr in md.iterload(str(src/'complex.xtc'),top=top,chunk=50):
  mind_all=[];mind_heavy=[];mind_rec=[];contacts=[];close=[];pocket_contacts=[];nres=[]
  rec_heavy=np.array([i for i in ph if i in recset]);pocket_heavy=np.array([i for i in ph if atoms[i].residue.index in pocket_res],dtype=int)
  for f in range(tr.n_frames):
   box=tr.unitcell_vectors[f].astype(float);assert np.allclose(box,np.diag(np.diag(box)),atol=1e-5),'Periodic spatial search requires an orthogonal box'
   lengths=np.diag(box);coords=np.mod(tr.xyz[f].astype(float),lengths)
   ptree=cKDTree(coords[protein],boxsize=lengths);htree=cKDTree(coords[ph],boxsize=lengths);rtree=cKDTree(coords[rec_heavy],boxsize=lengths)
   mind_all.append(ptree.query(coords[lig])[0].min());mind_heavy.append(htree.query(coords[lh])[0].min());mind_rec.append(rtree.query(coords[lh])[0].min())
   contacts.append(ptree.query_ball_point(coords[lig],np.nextafter(.6,0),return_length=True).sum());close.append(ptree.query_ball_point(coords[lig],np.nextafter(.35,0),return_length=True).sum())
   near=htree.query_ball_point(coords[lh],np.nextafter(.6,0));nres.append(len({atoms[ph[j]].residue.index for neighbors in near for j in neighbors}))
   pocket_contacts.append(cKDTree(coords[pocket_heavy],boxsize=lengths).query_ball_point(coords[lh],np.nextafter(.6,0),return_length=True).sum() if len(pocket_heavy) else 0)
  if len(triplets):
   ha=md.compute_distances(tr,triplets[:,[1,2]],periodic=True);da=md.compute_distances(tr,triplets[:,[0,2]],periodic=True);ang=md.compute_angles(tr,triplets,periodic=True)
   hb=(ha<.25)&(da<.35)&(ang>np.deg2rad(150));hbn=hb.sum(1);hb_occup+=hb.sum(0)
  else:hbn=np.zeros(tr.n_frames,dtype=int)
  tr=whole_image(tr);tr.superpose(initial,atom_indices=ca,ref_atom_indices=ca,parallel=False)
  lr=np.sqrt(np.mean(np.sum((tr.xyz[:,lh]-lig0)**2,axis=2),axis=1));com=np.linalg.norm(tr.xyz[:,lh].mean(1)-lig0.mean(0),axis=1)
  for f in range(tr.n_frames):rows.append([float(tr.time[f]/1000),float(mind_all[f]),float(mind_heavy[f]),float(mind_rec[f]),int(contacts[f]),int(close[f]),int(nres[f]),int(pocket_contacts[f]),int(hbn[f]),float(lr[f]),float(com[f])])
 print(system,'frames processed',len(rows),flush=True)
 headers=['time_ns','minimum_all_atoms_nm','minimum_heavy_atoms_nm','minimum_receptor_heavy_nm','atom_pairs_lt_0p6nm','atom_pairs_lt_0p35nm','contacted_protein_residues_lt_0p6nm','initial_pocket_heavy_pairs_lt_0p6nm','hydrogen_bonds','receptor_fitted_ligand_heavy_rmsd_nm','ligand_centroid_displacement_nm']
 arr=np.asarray(rows);assert np.all(np.isfinite(arr));assert np.all(np.diff(arr[:,0])>0)
 assert abs(arr[0,9])<1e-4,'First-frame ligand RMSD must be zero'
 with (dest/'corrected_metrics.csv').open('w',newline='') as f:w=csv.writer(f);w.writerow(headers);w.writerows(rows)
 hbdetail=[]
 for q,occ in zip(triplets,hb_occup):
  if occ:hbdetail.append(dict(donor_index=int(q[0]),hydrogen_index=int(q[1]),acceptor_index=int(q[2]),donor=residue_label(ref,q[0])+':'+atoms[q[0]].name,acceptor=residue_label(ref,q[2])+':'+atoms[q[2]].name,occupancy_fraction=float(occ/len(rows))))
 intervals=[];start=None
 for i in range(len(rows)):
  if initial_pocket_defined and arr[i,7]==0 and start is None:start=i
  if start is not None and (arr[i,7]>0 or i==len(rows)-1):
   stop=i-1 if arr[i,7]>0 else i
   if arr[stop,0]-arr[start,0]>=1:intervals.append([float(arr[start,0]),float(arr[stop,0])])
   start=None
 summary=dict(system=system,frames=len(rows),start_ns=float(arr[0,0]),end_ns=float(arr[-1,0]),atom_count=top.n_atoms,ligand_atoms=len(lig),ligand_heavy_atoms=len(lh),receptor_ca_atoms=len(ca),receptor_chain_id=ref.topology.chain(receptor_chain[0]).chain_id,initial_pocket_defined=initial_pocket_defined,initial_pocket_residues=sorted({residue_label(ref,i) for i in ph if atoms[i].residue.index in pocket_res}),metrics={h:dict(mean=float(arr[:,k].mean()),sd=float(arr[:,k].std(ddof=1)),min=float(arr[:,k].min()),max=float(arr[:,k].max()),final=float(arr[-1,k])) for k,h in enumerate(headers) if k},loss_of_initial_pocket_contacts_ge_1ns=intervals,hydrogen_bond_chemistry=chem,hydrogen_bond_definition='Bonded donor-H (typed ligand donors; protein N/O/S with H); chemically typed ligand acceptors, protein oxygen and unprotonated histidine N; D-A<0.35 nm, H-A<0.25 nm, D-H-A>150 degrees; intermolecular only; PBC applied',hydrogen_bond_occupancies=hbdetail,input_sha256={n:hashlib.sha256((src/n).read_bytes()).hexdigest() for n in ['COM.prmtop','complex_ref.pdb','complex.xtc']},elapsed_seconds=time.time()-started)
 (dest/'summary.json').write_text(json.dumps(summary,indent=2,default=lambda v:v.item()),encoding='utf8');print(system,'DONE',len(rows),'HB',round(arr[:,8].mean(),3),'minD',round(arr[:,2].mean(),3),'RMSDfinal',round(arr[-1,9],3),'seconds',round(time.time()-started,1),flush=True)
 return summary

def re_sdf(s):
 ident=s.split('_')[1];return 'compound_'+ident+'_3d.sdf'
if __name__=='__main__':
 force=args.recompute
 systems=args.systems or sorted(p.name for p in (ROOT/'analysis_inputs').iterdir() if p.is_dir())
 for s in systems:
  if (OUT/s/'summary.json').exists() and not force:print('SKIP',s,flush=True);continue
  main(s)
