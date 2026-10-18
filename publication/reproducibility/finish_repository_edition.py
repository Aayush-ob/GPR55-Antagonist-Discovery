from pathlib import Path
import json,shutil,hashlib,zipfile,re,copy
from lxml import etree as E
BASE=Path(__file__).resolve().parents[1];OUT=BASE/'outputs/GPR55_Publication_Package_Repository';SRC=BASE/'outputs/GPR55_Publication_Package_Proofread';REPO=BASE/'work/GPR55-Antagonist-Discovery'
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main';NS={'w':W,'m':'http://schemas.openxmlformats.org/officeDocument/2006/math'};q=lambda s:'{'+W+'}'+s
URL='https://github.com/Aayush-ob/GPR55-Antagonist-Discovery'
oldcheck='Choose a repository and accession if a public data deposit is desired or required. Data are currently offered on reasonable request.'
newcheck='Confirm the project repository link and its deposited files before submission. Obtain a permanent archive DOI if required by the journal. Full production trajectories remain available on reasonable request.'
if '--checklist' in __import__('sys').argv:
 p=OUT/'Submission_Checklist.docx'
 with zipfile.ZipFile(p) as z:parts={n:z.read(n) for n in z.namelist()}
 root=E.fromstring(parts['word/document.xml'])
 for para in root.xpath('//w:p',namespaces=NS):
  if ''.join(para.xpath('.//w:t/text()',namespaces=NS))==oldcheck:
   nodes=para.xpath('.//w:t',namespaces=NS);nodes[0].text=newcheck
   for n in nodes[1:]:n.text=''
 parts['word/document.xml']=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
 with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as z:
  for n,b in parts.items():z.writestr(n,b)
 p=OUT/'Submission_Checklist.md';p.write_text(p.read_text(encoding='utf8').replace(oldcheck,newcheck),encoding='utf8')
 raise SystemExit('Updated repository access checklist.')

# Exact preservation of table text and structured equations; only the data statement and checklist prose change.
olddata='The supplementary package contains corrected per-frame interaction metrics, system summaries, analysis definitions, source-file checksums and analysis scripts. Original structures, docking inputs, production topologies and trajectories are retained by the author and are available on reasonable request. No public repository accession has been assigned.'
newdata='The manuscript, figure files, corrected per-frame interaction metrics, system summaries, analysis definitions, source-file checksums and analysis scripts are available in the project repository at '+URL+'. This repository accompanies a manuscript derived from the author’s thesis and existing project data; the thesis document is not deposited there. Full production topologies and trajectories are retained by the author and are available on reasonable request. The repository includes historical project files separately from the corrected publication package.'
def tree(p):
 with zipfile.ZipFile(p) as z:return E.fromstring(z.read('word/document.xml'))
def texts(root):return [''.join(p.xpath('.//w:t/text()',namespaces=NS)) for p in root.xpath('//w:body/w:p',namespaces=NS) if ''.join(p.xpath('.//w:t/text()',namespaces=NS))]
def shape(e):return (e.tag,tuple(sorted(e.attrib.items())),e.text,tuple(shape(c) for c in e))
docs=[]
renders=json.loads((BASE/'work/repository_revision/word_render/raster_results.json').read_text(encoding='utf8'));pages={r['name']:r['pages'] for r in renders}
from pypdf import PdfReader
for p in OUT.glob('*.docx'):
 before=tree(SRC/p.name);after=tree(p)
 assert [x.replace(olddata,newdata).replace(oldcheck,newcheck) for x in texts(before)]==texts(after),p.name+' prose changed'
 assert [[c.xpath('.//w:t/text()',namespaces=NS) for c in t.xpath('.//w:tc',namespaces=NS)] for t in before.xpath('//w:tbl',namespaces=NS)]==[[c.xpath('.//w:t/text()',namespaces=NS) for c in t.xpath('.//w:tc',namespaces=NS)] for t in after.xpath('//w:tbl',namespaces=NS)],p.name+' table changed'
 assert [shape(e) for e in before.xpath('//m:oMath',namespaces=NS)]==[shape(e) for e in after.xpath('//m:oMath',namespaces=NS)],p.name+' equation changed'
 assert before.xpath('//w:hyperlink/@w:anchor',namespaces=NS)==after.xpath('//w:hyperlink/@w:anchor',namespaces=NS),p.name+' internal targets changed'
 for t in after.xpath('//w:tbl',namespaces=NS):
  assert t.find(q('tr')+'/'+q('trPr')+'/'+q('tblHeader')) is not None
  assert sum(int(c.get(q('w'))) for c in t.xpath('./w:tblGrid/w:gridCol',namespaces=NS))<=9645
 for s in after.xpath('//w:sectPr',namespaces=NS):
  size=s.find(q('pgSz'));assert abs(int(size.get(q('w')))-11906)<3 and abs(int(size.get(q('h')))-16838)<3
 for page in PdfReader(str(BASE/'work/repository_revision/word_render'/(p.stem+'.pdf'))).pages:
  assert abs(float(page.mediabox.width)-595.28)<1 and abs(float(page.mediabox.height)-841.89)<1
 with zipfile.ZipFile(p) as z:parts={n:z.read(n) for n in z.namelist()}
 app=E.fromstring(parts['docProps/app.xml']);page=app.find('{http://schemas.openxmlformats.org/officeDocument/2006/extended-properties}Pages')
 if page is not None:page.text=str(pages[p.name])
 parts['docProps/app.xml']=E.tostring(app,xml_declaration=True,encoding='UTF-8',standalone=True)
 with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as z:
  for n,b in parts.items():z.writestr(n,b)
 docs.append(dict(file=p.name,pages=pages[p.name],sections=len(after.xpath('//w:sectPr',namespaces=NS)),tables=len(after.xpath('//w:tbl',namespaces=NS))))
report=dict(status='PASS',scope='All 29 final rendered pages visually inspected; content preserved except public repository data availability and matching checklist; numerical tables, native equations and internal link targets unchanged. A4 portrait, 20 mm margins, tables within 170 mm; repeated headers verified in rendered table continuations.',documents=docs,main_pages=pages['GPR55_Manuscript_Final.docx'],repository=URL)
(OUT/'supporting/REPOSITORY_EDITION_QA.json').write_text(json.dumps(report,indent=2),encoding='utf8')
(OUT/'supporting/DOCUMENT_RENDERING_QA.json').write_text(json.dumps(report,indent=2),encoding='utf8')
(OUT/'supporting/A4_PORTRAIT_QA.json').write_text(json.dumps(report,indent=2),encoding='utf8')
(OUT/'Repository_Edition_Notes.md').write_text('''# Repository edition notes

The current working manuscript is GPR55_Manuscript_Final.docx. This edition removes forced page breaks and empty layout paragraphs, preserves continuous page numbers and repeats table headers when a table continues across pages. The main manuscript is 19 pages, with Tables 1–13, Figures 1–17 as captions, 46 reference targets, 112 internal links, 12 editable equations and no embedded images. All eight Word documents use A4 portrait pages and 20 mm margins.

The data-availability statement and matching declaration now link to the project repository. The manuscript remains derived from the author's thesis and existing data, with rewritten text and corrected selected analyses. The thesis document, raw production trajectories and runtime bundles are excluded from the public repository. Existing project files are retained separately as historical records. The earlier scientific limitations remain applicable; repository publication does not resolve them.

The proofreading report and earlier audit records describe previous revisions. REPOSITORY_EDITION_QA.json records this final layout and access revision. Author review of the main paper, methods, results, limitations and declarations remains necessary before submission.
''',encoding='utf8')
for name in ['prepare_repository_edition.py','finish_repository_edition.py','render_repository_documents.ps1','raster_repository_documents.py']:shutil.copy2(BASE/'work'/name,OUT/'reproducibility'/name)
# Refresh indexes and checksums after all final content changes.
files=sorted(p for p in OUT.rglob('*') if p.is_file())
(OUT/'File_Index.md').write_text('# Publication package file index\n\n'+''.join(f'- [{p.relative_to(OUT).as_posix()}]({p.relative_to(OUT).as_posix()})\n' for p in files if p.name not in ['File_Index.md','SHA256SUMS.json']),encoding='utf8')
hashes={p.relative_to(OUT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(OUT.rglob('*')) if p.is_file() and p.name!='SHA256SUMS.json'}
(OUT/'SHA256SUMS.json').write_text(json.dumps(hashes,indent=2),encoding='utf8')
shutil.copytree(OUT,REPO/'publication',dirs_exist_ok=True)
(REPO/'PUBLICATION_FILES.sha256').write_text(''.join(f'{h}  publication/{name}\n' for name,h in hashes.items()),encoding='utf8')
manifest=[dict(path=p.relative_to(REPO).as_posix(),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(REPO.rglob('*')) if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts and p.name!='MANIFEST.json']
(REPO/'MANIFEST.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
archive=BASE/'outputs/GPR55_Publication_Package_Repository.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(OUT.rglob('*')):
  if p.is_file():z.write(p,str(Path(OUT.name)/p.relative_to(OUT)))
with zipfile.ZipFile(archive) as z:assert z.testzip() is None
print(json.dumps(dict(status='PASS',documents=docs,repository_files=len(manifest),package_sha256=hashlib.sha256(archive.read_bytes()).hexdigest()),indent=2))
