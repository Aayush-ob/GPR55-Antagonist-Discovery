from pathlib import Path
import sys, json, re, collections, os
os.environ['OMP_NUM_THREADS']='1'
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
ROOT=Path(r'E:\Thesis\_PUBLICATION_PACKAGE\submission')
sys.path.insert(0,str(ROOT/'analysis_runtime'))
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
from PIL import Image, ImageDraw, ImageFont
from rdkit import Chem
from rdkit.Chem import Draw
import mdtraj as md
from scipy.sparse.linalg import svds
Image.MAX_IMAGE_PIXELS=None
OUT=ROOT/'FINAL_SUBMISSION_PACKAGE'; FIG=OUT/'figures';FIG.mkdir(parents=True,exist_ok=True)
WORK=ROOT/'_build_work'; SRC=Path(r'E:\Thesis\Figures')
GROUPS=[('P0',['AM251_P0','compound_11569386_3d_P0','compound_76358219_3d_P0','compound_5505049_3d_P0']),('P3',['AM251_P3','compound_2961621_3d_P3','compound_3992081_3d_P3','compound_45803381_3d_P3']),('PPI',['AM251_Interface','CHEMBL432162_Interface','compound_121547889_Interface','compound_92261630_Interface'])]
TITLES=['GPR55 complex with engineered miniGα13','Docking regions P0 P3 and PPI','Chemical structures of AM251 and screened compounds','Potential energy trajectories','Protein backbone RMSD','Protein radius of gyration','Protein solvent accessible surface area','Receptor backbone RMSF','Minimum protein ligand heavy atom distance','Protein ligand atom pair contacts','Protein ligand hydrogen bonds','Ligand configurations during molecular dynamics','Receptor dynamic cross correlations','Principal component sampling and projected free energy','Final frame geometric interaction views','Ligand frontier molecular orbitals','Ligand electrostatic potential surfaces']
SLUGS=['GPR55_miniG13_complex','Docking_regions_P0_P3_PPI','Ligand_chemical_structures','Potential_energy','Protein_backbone_RMSD','Protein_radius_of_gyration','Protein_SASA','Receptor_backbone_RMSF','Minimum_protein_ligand_distance','Protein_ligand_atom_pair_contacts','Protein_ligand_hydrogen_bonds','Ligand_configurations','Receptor_dynamic_cross_correlations','PCA_projected_free_energy','Final_frame_geometric_contacts','Frontier_molecular_orbitals','Electrostatic_potential_surfaces']
manifest=[]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False,'savefig.facecolor':'white','image.interpolation':'nearest','image.interpolation_stage':'data','image.resample':False})
def name(s):return 'AM251' if s.startswith('AM251') else s.split('_')[1] if s.startswith('compound') else 'CHEMBL432162'
def title(n):return f'Figure {n}. {TITLES[n-1]}' if isinstance(n,int) else 'Figure S1. Receptor aligned ligand heavy atom RMSD'
def stem(n):return f'Figure_{n:02d}_{SLUGS[n-1]}' if isinstance(n,int) else 'Figure_S1_Receptor_aligned_ligand_RMSD'
def save(fig,n,sources,method):
 fig.suptitle(title(n),fontsize=18,fontweight='bold')
 if all((FIG/(stem(n)+ext)).exists() for ext in ['.png','.svg','.tif']):
  plt.close(fig);manifest.append(dict(number=n,title=title(n),stem=stem(n),png='figures/'+stem(n)+'.png',tiff='figures/'+stem(n)+'.tif',svg='figures/'+stem(n)+'.svg',sources=[str(s) for s in sources],method=method));print('REUSE',stem(n),flush=True);return
 f=stem(n);fig.savefig(FIG/(f+'.png'),dpi=400);fig.savefig(FIG/(f+'.svg'));fig.savefig(WORK/(f+'_preview.png'),dpi=110)
 plt.close(fig)
 # Lossless compressed TIFF for upload; PNG for linked Markdown and Word.
 with Image.open(FIG/(f+'.png')) as im:im.save(FIG/(f+'.tif'),compression='tiff_lzw',dpi=(400,400))
 manifest.append(dict(number=n,title=title(n),stem=f,png='figures/'+f+'.png',tiff='figures/'+f+'.tif',svg='figures/'+f+'.svg',sources=[str(s) for s in sources],method=method))
 print('WROTE',f,flush=True)
def readim(p):
 with Image.open(p) as im:
  im.thumbnail((3000,2600));return np.asarray(im.convert('RGB'))
def montage(n,paths,labels,nrows,ncols,figsize=(16,9)):
 import base64
 width,height=int(figsize[0]*400),int(figsize[1]*400);canvas=Image.new('RGB',(width,height),'white');drawing=ImageDraw.Draw(canvas);font=ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf',90);small=ImageFont.truetype(r'C:\Windows\Fonts\arial.ttf',55)
 drawing.text((width//2,85),title(n),font=font,fill='black',anchor='mm');top=220;tw=(width-120)//ncols;th=(height-top-140)//nrows
 for i,(p,label) in enumerate(zip(paths,labels)):
  x=60+(i%ncols)*tw;y=top+(i//ncols)*th;drawing.multiline_text((x+10,y),label,font=small,fill='black',spacing=8)
  with Image.open(p) as im:
   im=im.convert('RGB');im.thumbnail((tw-40,th-190),Image.Resampling.LANCZOS);canvas.paste(im,(x+(tw-im.width)//2,y+160+(th-190-im.height)//2))
 if n==1:drawing.text((width//2,height-75),'GPR55 blue   |   miniGα13 pink   |   Gβ1 green   |   Gγ2 yellow',font=small,fill='black',anchor='mm')
 f=stem(n);canvas.save(FIG/(f+'.png'),dpi=(400,400));canvas.save(FIG/(f+'.tif'),compression='tiff_lzw',dpi=(400,400));preview=canvas.copy();preview.thumbnail((1760,1200));preview.save(WORK/(f+'_preview.png'));del preview,canvas
 encoded=base64.b64encode((FIG/(f+'.png')).read_bytes()).decode();(FIG/(f+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}"><image width="{width}" height="{height}" href="data:image/png;base64,{encoded}"/></svg>')
 manifest.append(dict(number=n,title=title(n),stem=f,png='figures/'+f+'.png',tiff='figures/'+f+'.tif',svg='figures/'+f+'.svg',sources=[str(p) for p in paths],method='Unchanged original molecular rendering placed on a newly labelled canvas'))
 print('WROTE',f,flush=True)
montage(1,[SRC/'fig01_entire_complex.png'],['AM251 bound GPR55 complex from PDB 8ZX5'],1,1)
montage(2,[SRC/f'fig02_{s}_binding_pocket.png' for s in ['P0','P3','Interface']],['A  P0 orthosteric pocket','B  P3 candidate extracellular region','C  PPI intracellular interface'],1,3,figsize=(16,7))
ligands=['AM251','11569386','76358219','5505049','3992081','45803381','2961621','CHEMBL432162','92261630','121547889']
paths=[];mols=[]
for l in ligands:
 p=ROOT/'ligand_inputs'/('AM251_pubchem_2125.sdf' if l=='AM251' else 'CHEMBL432162.sdf' if l.startswith('CHEMBL') else f'compound_{l}_3d.sdf');paths.append(p)
 m=Chem.SDMolSupplier(str(p),removeHs=True)[0];Chem.rdDepictor.Compute2DCoords(m);mols.append(m)
options=Draw.MolDrawOptions();options.legendFontSize=48;options.maxFontSize=48;options.minFontSize=24;options.bondLineWidth=3
grid=Draw.MolsToGridImage(mols,molsPerRow=4,subImgSize=(1000,800),legends=ligands,useSVG=False,drawOptions=options)
canvas=Image.new('RGB',(6400,4200),'white');drawing=ImageDraw.Draw(canvas);font=ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf',100);drawing.text((3200,100),title(3),fill='black',font=font,anchor='mm');grid=grid.convert('RGB').resize((6200,3720),Image.Resampling.LANCZOS);canvas.paste(grid,(100,300));f=stem(3);canvas.save(FIG/(f+'.png'),dpi=(400,400));canvas.save(FIG/(f+'.tif'),compression='tiff_lzw',dpi=(400,400));canvas.thumbnail((1760,1155));canvas.save(WORK/(f+'_preview.png'))
import base64
encoded=base64.b64encode((FIG/(f+'.png')).read_bytes()).decode();(FIG/(f+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="6400" height="4200" viewBox="0 0 6400 4200"><image width="6400" height="4200" href="data:image/png;base64,{encoded}"/></svg>')
manifest.append(dict(number=3,title=title(3),stem=f,png='figures/'+f+'.png',tiff='figures/'+f+'.tif',svg='figures/'+f+'.svg',sources=[str(p) for p in paths],method='RDKit 2D depiction from verified source SDF connectivity; supplied stereochemistry retained'))
print('WROTE',f,flush=True)
def xvg(p):
 lines=[l for l in p.read_text(errors='replace').splitlines() if l.strip() and not l.startswith(('#','@'))];return np.loadtxt(lines)
configs=[(4,'potential_energy','Potential energy (kJ/mol)'),(5,'rmsd_backbone','Backbone RMSD (nm)'),(6,'gyration','Radius of gyration (nm)'),(7,'sasa','SASA (nm²)'),(8,'rmsf_residues','Backbone RMSF (nm)')]
descriptor_stats=[]
for n,metric,ylab in configs:
 fig,axes=plt.subplots(3,4,figsize=(16,9.5),layout='constrained');sources=[]
 for row,(site,systems) in enumerate(GROUPS):
  for col,s in enumerate(systems):
   p=WORK/'descriptor_inputs'/s/(metric+'.xvg');sources.append(p);v=xvg(p);ax=axes[row,col]
   if n==8:
    # GPR55 is the last 280 residues of the two-chain reduced interface complex.
    ref=md.load_pdb(str(ROOT/'analysis_inputs'/s/'complex_ref.pdb'));ca=list(ref.topology.select('name CA'))
    assert len(v)==len(ca),(s,len(v),len(ca))
    counts=collections.Counter(ref.topology.atom(i).residue.chain.index for i in ca);chain=[k for k,c in counts.items() if c==280];assert len(chain)==1
    ix=[j for j,i in enumerate(ca) if ref.topology.atom(i).residue.chain.index==chain[0]];v=v[ix];assert np.array_equal(v[:,0],np.arange(15,295)),(s,v[:,0])
   else:
    header=p.read_text(errors='replace').split('@TYPE')[0]
    if re.search(r'xaxis\s+label\s+"Time \(ps\)"',header):v[:,0]/=1000
    else:assert re.search(r'xaxis\s+label\s+"Time \(ns\)"',header),str(p)
   ax.plot(v[:,0],v[:,1],lw=.7,color=['#226b85','#247b63','#8d593e'][row]);ax.set_title(f'{chr(65+4*row+col)}  {site}  {name(s)}',loc='left',fontsize=13)
   ax.grid(axis='y',alpha=.18)
   if col==0:ax.set_ylabel(ylab,fontsize=12)
   if row==2:ax.set_xlabel('GPR55 residue number' if n==8 else 'Time (ns)')
   if n!=8:ax.set_xlim(0,100)
   descriptor_stats.append(dict(system=s,metric=metric,n=len(v),x_start=float(v[0,0]),x_end=float(v[-1,0]),x_units='residue number' if n==8 else 'ns',mean=float(v[:,1].mean()),sd=float(v[:,1].std(ddof=1)),min=float(v[:,1].min()),max=float(v[:,1].max())))
 save(fig,n,sources,'Replotted original GROMACS XVG values; protein backbone trace only; receptor RMSF selected by reference-PDB chain and residue order')
(WORK/'descriptor_stats.json').write_text(json.dumps(descriptor_stats,indent=2))
for n,key,ylab in [(9,'minimum_heavy_atoms_nm','Distance (nm)'),(10,'atom_pairs_lt_0p6nm','Atom pairs within 0.6 nm'),(11,'hydrogen_bonds','Hydrogen bonds'),('S1','receptor_fitted_ligand_heavy_rmsd_nm','RMSD (nm)')]:
 fig,axes=plt.subplots(3,4,figsize=(16,9.5),layout='constrained',sharex=True);sources=[]
 for row,(site,systems) in enumerate(GROUPS):
  data=[]
  for s in systems:
   p=ROOT/'corrected_analysis'/s/'corrected_metrics.csv';sources.append(p);data.append(np.genfromtxt(p,delimiter=',',names=True))
  ymax=max(float(v[key].max()) for v in data);ymax=max(ymax,1 if n==11 else .1)
  for col,(s,v) in enumerate(zip(systems,data)):
   ax=axes[row,col];ax.plot(v['time_ns'],v[key],lw=.7,color=['#226b85','#247b63','#8d593e'][row]);ax.set_ylim(0,ymax*1.06);ax.set_xlim(0,100)
   ax.set_title(f'{chr(65+4*row+col)}  {site}  {name(s)}',loc='left',fontsize=13);ax.grid(axis='y',alpha=.18)
   if n==9:ax.axhline(.35,color='#999999',ls='--',lw=.7)
   if n==11:ax.yaxis.set_major_locator(MaxNLocator(integer=True))
   if col==0:ax.set_ylabel(ylab,fontsize=12)
   if row==2:ax.set_xlabel('Time (ns)')
 save(fig,n,sources,'Replotted corrected matched-atom trajectories; full saved-frame series; definitions in analysis report and caption')
# Recompute receptor PCA and DCCM at the actual simulation temperature.
selected=['AM251_P0','compound_11569386_3d_P0','compound_76358219_3d_P0','compound_2961621_3d_P3'];aligned={};projections={};dccms={};sources=[];pca_info=[]
for s in selected:
 print('PCA_START',s,flush=True)
 src=ROOT/'analysis_inputs'/s;top=md.load_prmtop(str(src/'COM.prmtop'));ref=md.load_pdb(str(src/'complex_ref.pdb'));tr=md.load(str(src/'complex.xtc'),top=top);tr.make_molecules_whole(inplace=True)
 print('PCA_LOADED_WHOLE',s,flush=True)
 ca=ref.topology.select('name CA');assert len(ca)==280
 lig=top.select('resname UNL and not element H');atoms=list(top.atoms)
 # Match the periodic image to the nearest initial receptor region, as in corrected analysis.
 pair=np.array([(i,j) for i in ca for j in lig]);d=md.compute_distances(tr[0],pair,periodic=True)[0].reshape(len(ca),len(lig)).min(1);pocket=ca[np.argsort(d)[:8]]
 all_lig=top.select('resname UNL')
 boxes=tr.unitcell_vectors.astype(float);delta=tr.xyz[:,pocket].mean(1)-tr.xyz[:,lig].mean(1)
 diagonals=np.diagonal(boxes,axis1=1,axis2=2);diagonal_boxes=np.zeros_like(boxes);diagonal_boxes[:,np.arange(3),np.arange(3)]=diagonals
 if np.allclose(boxes,diagonal_boxes,atol=1e-6):shifts=np.rint(delta/diagonals)*diagonals
 else:shifts=np.einsum('ti,tij->tj',np.rint(np.einsum('ti,tij->tj',delta,np.linalg.inv(boxes))),boxes)
 tr.xyz[:,all_lig]+=shifts[:,None,:]
 print('PCA_IMAGES_PLACED',s,flush=True)
 tr.superpose(tr[0],atom_indices=ca,parallel=False);aligned[s]=(tr,ca,lig)
 print('PCA_ALIGNED',s,flush=True)
 xyz=tr.xyz[:,ca].astype(float);fluc=xyz-xyz.mean(0);num=np.einsum('tix,tjx->ij',fluc,fluc)/len(xyz);rms=np.sqrt(np.diag(num));c=num/np.outer(rms,rms);assert np.allclose(np.diag(c),1);assert abs(c).max()<1.000001;dccms[s]=c
 print('PCA_CORRELATED',s,flush=True)
 flat=fluc.reshape(len(xyz),-1);u,sig,vt=svds(flat,k=2,which='LM',tol=1e-10,random_state=0);order=np.argsort(sig)[::-1];sig=sig[order];u=u[:,order];vt=vt[order];pc=u*sig;projections[s]=pc
 assert np.linalg.norm(flat@vt.T-pc)/np.linalg.norm(pc)<1e-7
 variance_total=float(np.sum(flat**2))
 pca_info.append(dict(system=s,frames=len(xyz),temperature_K=303.15,pc1_variance_fraction=float(sig[0]**2/variance_total),pc2_variance_fraction=float(sig[1]**2/variance_total),reference='GPR55 280 C alpha atoms fitted to first frame; independent PCA per system; top two singular triplets by ARPACK tolerance 1e-10 and fixed seed; projection residual checked <1e-7',bins=30,pseudocount=0,empty_bins='masked',units='nm coordinates; PC coordinates nm; free energy kJ/mol'))
 np.savez_compressed(WORK/(s+'_receptor_PCA_DCCM.npz'),dccm=c,PC1_PC2=pc,eigenvectors=vt[:2],singular_values=sig)
 print('PCA_DONE',s,flush=True)
 sources.extend([src/'complex.xtc',src/'COM.prmtop',src/'complex_ref.pdb'])
fig=plt.figure(figsize=(16,10),layout='constrained');colors=plt.cm.viridis(np.linspace(.05,.95,5))
for k,s in enumerate(selected):
 ax=fig.add_subplot(2,2,k+1,projection='3d');tr,ca,lig=aligned[s];xyz=tr.xyz[0,ca];ax.plot(*xyz.T,color='#a0a0a0',lw=.8,alpha=.6)
 bonds=[(a.index,b.index) for a,b in tr.topology.bonds if a.index in set(lig) and b.index in set(lig)]
 ix=[int(np.argmin(abs(tr.time-t*1000))) for t in [0,25,50,75,100]]
 for j,f in enumerate(ix):
  for a,b in bonds:ax.plot(*tr.xyz[f,[a,b]].T,color=colors[j],lw=1.7)
  ax.scatter(*tr.xyz[f,lig].T,s=4,color=colors[j],label=f'{int(tr.time[f]/1000)} ns')
 ax.set_title(f'{chr(65+k)}  {name(s)}  '+('P3' if 'P3' in s else 'P0'),loc='left',fontsize=14);ax.set_xlabel('x (nm)');ax.set_ylabel('y (nm)');ax.set_zlabel('z (nm)');ax.set_box_aspect((1,1,1));ax.legend(fontsize=9,loc='upper left')
save(fig,12,sources,'Regenerated from matching reduced production trajectories; receptor CA fit to first frame; ligand molecular reconstruction and periodic-image placement')
fig,axes=plt.subplots(2,2,figsize=(14,11),layout='constrained')
for i,(s,ax) in enumerate(zip(selected,axes.flat)):
 im=ax.imshow(dccms[s],origin='lower',extent=(14.5,294.5,14.5,294.5),vmin=-1,vmax=1,cmap='RdBu_r');ax.set_title(f'{chr(65+i)}  {name(s)}  '+('P3' if 'P3' in s else 'P0'),loc='left');ax.set_xlabel('GPR55 residue');ax.set_ylabel('GPR55 residue')
fig.colorbar(im,ax=axes.ravel().tolist(),label='C alpha displacement correlation',shrink=.8);save(fig,13,sources,'Recomputed normalized receptor CA displacement correlations after receptor fit; all saved frames')
fig,axes=plt.subplots(2,2,figsize=(14,10),layout='constrained')
for i,(s,ax) in enumerate(zip(selected,axes.flat)):
 pc=projections[s];h,xe,ye=np.histogram2d(pc[:,0],pc[:,1],bins=30);f=np.full_like(h,np.nan);valid=h>0;f[valid]=-0.008314462618*303.15*np.log(h[valid]/h.max());im=ax.pcolormesh(xe,ye,np.ma.masked_invalid(f.T),cmap='viridis',shading='auto');fig.colorbar(im,ax=ax,label='Relative projected energy (kJ/mol)');ax.set_xlabel('PC1 (nm)');ax.set_ylabel('PC2 (nm)');ax.set_title(f'{chr(65+i)}  {name(s)}  '+('P3' if 'P3' in s else 'P0'),loc='left')
save(fig,14,sources,'Recomputed separate receptor CA PCA per system; 30 by 30 occupancy histogram; F=-RT ln(n/nmax), T=303.15 K; empty bins masked; no smoothing or pseudocount')
(WORK/'PCA_DCCM_methods.json').write_text(json.dumps(pca_info,indent=2))
del aligned,projections,dccms,tr,xyz,flat,fluc
import gc;gc.collect()
montage(15,[SRC/f'fig03_{l}_plip.png' for l in ['AM251','11569386','76358219','2961621']],['A  AM251  P0','B  11569386  P0','C  76358219  P0','D  2961621  P3'],2,2,figsize=(16,10))
dft={v['compound'].replace('compound_',''):v for v in json.loads((ROOT/'dft_evidence.json').read_text())};paths=[];labels=[]
for orb in ['HOMO','LUMO']:
 for l in ['AM251','11569386','76358219','2961621']:paths.append(SRC/f'fig05_{l}_{orb}.png');labels.append(f'{l}  {orb}\nGap {dft[l]["gap"]:.4f} eV')
montage(16,paths,labels,2,4,figsize=(16,9))
montage(17,[SRC/f'fig06_{l}_mep.png' for l in ['AM251','11569386','76358219','2961621']],['A  AM251','B  11569386','C  76358219','D  2961621'],2,2,figsize=(16,10))
# Graphical abstract is a data diagram drawn with code, not generative imagery.
fig,ax=plt.subplots(figsize=(13.28,5.31));ax.axis('off');fig.subplots_adjust(.025,.08,.975,.90)
ax.text(.5,1.01,'GPR55 screening and trajectory based reprioritization',ha='center',va='bottom',fontsize=22,weight='bold',transform=ax.transAxes)
for x,h,b in [(.02,'Three proposed regions','P0 orthosteric\nP3 extracellular\nPPI intracellular interface'),(.35,'Twelve MD systems','Nine screened compounds\nThree AM251 placements\n100 ns per system'),(.68,'Endpoint estimates','P0 AM251  −35.06 ± 4.33\nP0 11569386  −26.30 ± 1.94\nP3 difference  0.70 kcal/mol')]:
 ax.text(x,.78,h,fontsize=18,weight='bold',transform=ax.transAxes);ax.text(x,.65,b,fontsize=15,linespacing=1.9,va='top',transform=ax.transAxes)
for x in [.30,.63]:ax.annotate('',xy=(x+.025,.53),xytext=(x-.025,.53),xycoords='axes fraction',arrowprops=dict(arrowstyle='->',lw=2,color='#226b85'))
ax.text(.5,.12,'Docking order changed; no demonstrated superiority at P3',ha='center',fontsize=19,weight='bold',transform=ax.transAxes)
ax.text(.5,.02,'Computational candidates require binding and functional experiments',ha='center',fontsize=15,transform=ax.transAxes)
fig.savefig(OUT/'Graphical_Abstract.png',dpi=300);fig.savefig(OUT/'Graphical_Abstract.svg');plt.close(fig)
(OUT/'figure_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
print('COMPLETE',len(manifest),flush=True)
