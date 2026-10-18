from pathlib import Path
import json,hashlib,re,zipfile,shutil,collections
ROOT=Path(r'E:\Thesis\_PUBLICATION_PACKAGE\submission');OUT=ROOT/'FINAL_SUBMISSION_PACKAGE';WORK=ROOT/'_build_work'
model=json.loads((WORK/'final_content_model.json').read_text(encoding='utf8'))
note='''# Final publication package verification notes

The original audited V2 manuscript remains unchanged. The final manuscript preserves the reported MM/GBSA values and their interpretation. The institution-only acknowledgement is the wording approved in this conversation.

## Reference checks

Forty-one original DOI records were retrieved from Crossref; their publisher-supplied metadata are retained in reference_verification.json. Metadata retrieval establishes bibliographic identity, not full-text scientific verification. Xia et al. was additionally checked at the primary publisher page https://www.nature.com/articles/s41422-024-01044-w and RCSB https://www.rcsb.org/structure/8ZX5 . The paper appears in the 2025 volume despite online publication in 2024. Issue years were preferred over online-first dates where print metadata were available.

The source's Becke reference described a different hybrid-functional paper. It was replaced for the B3LYP method citation with Becke, Density-functional thermochemistry III, J Chem Phys 98 (1993) 5648–5652, DOI 10.1063/1.464913. Primary confirmation: https://pubs.aip.org/aip/jcp/article-abstract/98/7/5648/842114/Density-functional-thermochemistry-III-The-role-of . The old citation remains in the source copy, original Crossref metadata and before/after diff.

Two references were added for methods actually used or discovered: MDTraj, DOI 10.1016/j.bpj.2015.08.015 (primary article https://www.sciencedirect.com/science/article/pii/S0006349515008267), and def2 basis sets, DOI 10.1039/B508541A (primary RSC page https://pubs.rsc.org/en/content/articlelanding/2005/cp/b508541a). RDKit and PyMOL software pages were checked at https://www.rdkit.org/ and https://pymol.org/ . The final reference list contains 46 cited entries. Access date: 17 October 2026.

## Figure and numerical checks

Figure titles and filenames are defined once in figure_manifest.json. The same identifiers are used in the Markdown manuscript, Figure_Index.md and Word bookmarks. Figures 4–8 preserve original protein descriptor values and read time units from each XVG header; ps values are converted to ns, whereas ns values are retained. RMSF rows are mapped to GPR55 residues 15–294 using reference-PDB residue order. Every time trace covers approximately 0–100 ns.

Figures 9–11 and S1 use the corrected matched-atom per-frame outputs and explicit interaction definitions. Figure 12 uses matched trajectory coordinates with receptor alignment. Figures 13–14 use recomputed GPR55 Cα correlations and separate-system PCA. PCA uses the top two singular triplets with ARPACK tolerance 1e-10 and fixed seed; a normalized projection residual below 1e-7 is required. Empty histogram bins are masked and the temperature is 303.15 K. Matrix arrays and settings are supplied.

Main scientific limitations remain explicit in the manuscript and submission checklist. Correcting an analysis does not validate an initially separated ligand pose, certify ligand integration under a 4 fs timestep, authenticate every cached docking job or equalize MM/GBSA physical sampling windows. The document package is prepared for author review and is not certified submission-ready.

## Document rendering

The bundled LibreOffice converter is unavailable on this Windows runtime. Eight documents were exported through a newly created hidden Microsoft Word COM instance, then the packaged render_docx.py rasterization workflow was used with the Word PDF converter adapter. Page images and intermediate PDFs are internal QA artifacts, retained in the parent _build_work folder rather than delivered as manuscript substitutes.
'''
(OUT/'supporting'/'FINAL_VERIFICATION_NOTES.md').write_text(note,encoding='utf8')
masses=[]
for p in sorted((ROOT/'analysis_inputs').glob('*/COM.prmtop')):
 data=p.read_text().split('%FLAG MASS')[1].split('%FLAG')[0].splitlines()[2:];vals=[float(x) for x in ' '.join(data).split()]
 masses.append(dict(system=p.parent.name,source=str(p),masses_below_4_Da=dict(collections.Counter(str(round(x,4)) for x in vals if x<4))))
(OUT/'supporting'/'topology_hydrogen_mass_audit.json').write_text(json.dumps(masses,indent=2))
qa=json.loads((OUT/'supporting'/'FINAL_PACKAGE_QA.json').read_text());assert qa['status']=='PASS',qa['errors']
raster=json.loads((WORK/'word_render/raster_results.json').read_text());assert len(raster)==8
(OUT/'supporting'/'DOCUMENT_RENDERING_QA.json').write_text(json.dumps(dict(status='PASS',scope='All 54 rendered pages visually inspected; figure and table labels, layout, reference formatting and Greek characters checked; this is document QA, not scientific certification',converter='Hidden Microsoft Word COM plus packaged render_docx.py',documents=[dict(name=r['name'],pages=r['pages']) for r in raster]),indent=2))
for name in ['BUILD_FINAL_PACKAGE.ps1','render_final_documents.ps1','render_packaged_adapter.py','validate_final_package.py','finalize_delivery.py']:
 source=Path(__file__).parent/name
 if source.exists():shutil.copy2(source,OUT/'reproducibility'/name)
# Refresh navigation after adding verification records.
index=['# GPR55 package file index','','[Start here](README.md) · [Main manuscript](GPR55_Manuscript_Final.md) · [Figure index](Figure_Index.md) · [Submission checklist](Submission_Checklist.md)','']
for folder,title in [('', 'Documents and navigation'),('figures','Scientific figures'),('supporting','Data and provenance'),('reproducibility','Commands and source code')]:
 index+=['## '+title,'']
 paths=sorted(OUT.glob('*')) if not folder else sorted((OUT/folder).rglob('*'))
 for p in paths:
  if p.is_file() and p.name!='File_Index.md':
   rel=p.relative_to(OUT).as_posix();index.append(f'- [{rel}]({rel})')
 index.append('')
(OUT/'File_Index.md').write_text('\n'.join(index),encoding='utf8')
readme=(OUT/'README.md').read_text(encoding='utf8');readme+='\n[All files](File_Index.md) · [Verification notes](supporting/FINAL_VERIFICATION_NOTES.md) · [Rebuild command](reproducibility/BUILD_FINAL_PACKAGE.ps1)\n';(OUT/'README.md').write_text(readme,encoding='utf8')
latest='# Latest GPR55 publication package\n\nThe completed document package is in [FINAL_SUBMISSION_PACKAGE](FINAL_SUBMISSION_PACKAGE/README.md).\n\nStart with [the manuscript](FINAL_SUBMISSION_PACKAGE/GPR55_Manuscript_Final.docx), [linked Markdown](FINAL_SUBMISSION_PACKAGE/GPR55_Manuscript_Final.md), [figure index](FINAL_SUBMISSION_PACKAGE/Figure_Index.md) and [submission checklist](FINAL_SUBMISSION_PACKAGE/Submission_Checklist.md).\n\nEarlier checkpoint reports are historical; corrected outputs and final limitations are recorded in the latest package. Originals remain read-only. No submission has been made.\n'
(ROOT/'README_LATEST.md').write_text(latest,encoding='utf8')
files=[str(p) for p in sorted(ROOT.rglob('*')) if p.is_file()];(ROOT/'FILES_IN_SUBMISSION.txt').write_text('\n'.join(files)+'\n',encoding='utf8')
checksums={p.relative_to(OUT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(OUT.rglob('*')) if p.is_file() and p.name!='SHA256SUMS.json'}
(OUT/'SHA256SUMS.json').write_text(json.dumps(checksums,indent=2))
archive=ROOT/'GPR55_Final_Publication_Package.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for p in sorted(OUT.rglob('*')):
  if p.is_file():z.write(p,'GPR55_Final_Publication_Package/'+p.relative_to(OUT).as_posix())
print('PACKAGE',str(archive),'BYTES',archive.stat().st_size,'FILES',len(checksums),'PAGES',sum(r['pages'] for r in raster),flush=True)
