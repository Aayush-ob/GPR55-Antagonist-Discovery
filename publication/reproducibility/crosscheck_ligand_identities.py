from pathlib import Path
import sys,json
ROOT=Path(r'E:\Thesis\_PUBLICATION_PACKAGE\submission');sys.path.insert(0,str(ROOT/'analysis_runtime'))
from rdkit import Chem
from rdkit.Chem import rdMolDescriptors
rows=json.loads((ROOT/'chemistry_evidence.json').read_text())['swissadme_combined_organized.csv'];results=[];seen=set()
for r in rows:
 ident=r['Ligand_ID']
 if ident in seen:continue
 seen.add(ident);name=ident+'.sdf';p=ROOT/'ligand_inputs'/name
 if not p.exists():continue
 m=Chem.RemoveHs(Chem.SDMolSupplier(str(p),removeHs=False)[0]);q=Chem.MolFromSmiles(r['SMILES']);ms=Chem.MolToSmiles(m);qs=Chem.MolToSmiles(q);Chem.RemoveStereochemistry(m);Chem.RemoveStereochemistry(q)
 z=dict(ligand=ident,sdf=str(p),screening_smiles=r['SMILES'],same_connectivity_and_charge=Chem.MolToSmiles(m)==Chem.MolToSmiles(q),same_isomeric_smiles=ms==qs,rdkit_SDF_HBA=rdMolDescriptors.CalcNumHBA(m),rdkit_CSV_HBA=rdMolDescriptors.CalcNumHBA(q),swissadme_reported_HBA=r['#H-bond acceptors']);results.append(z);print(z['ligand'],z['same_connectivity_and_charge'],'HBA',z['rdkit_SDF_HBA'],z['rdkit_CSV_HBA'],z['swissadme_reported_HBA'],flush=True)
(ROOT/'corrected_analysis/ligand_identity_crosscheck.json').write_text(json.dumps(results,indent=2))
