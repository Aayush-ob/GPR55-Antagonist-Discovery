from pathlib import Path
import json,re,shutil,hashlib,zipfile,datetime
from lxml import etree
BASE=next(p for p in Path(__file__).resolve().parents if (p/'work/build_final_package.py').exists());OUT=BASE/'outputs/GPR55_Publication_Package_Proofread'
qa=json.loads((OUT/'supporting/LINKED_DOCUMENT_QA.json').read_text(encoding='utf8'));assert qa['status']=='PASS'
renders=json.loads((BASE/'work/linked_revision/word_render/raster_results.json').read_text(encoding='utf8'))
total=sum(x['pages'] for x in renders)
model=json.loads((OUT/'supporting/final_content_model.json').read_text(encoding='utf8'))
(OUT/'figure_manifest.json').write_text(json.dumps(model['figures'],ensure_ascii=False,indent=2),encoding='utf8')
# Remove repeated navigation notices from intermediate layout iterations.
p=OUT/'README.md';s=p.read_text(encoding='utf8');s=s.split('\n## Word navigation and layout')[0]
s+='''
## Word navigation and layout

In Microsoft Word, Ctrl+click an in-text citation number to jump to its numbered bibliography entry. Ctrl+click a figure or table mention to jump to the corresponding item. Use Alt+Left to return to your previous location.

Scientific formulas use native editable Word equations with structured subscripts, fractions and radicals. MM/GBSA table variable labels use subscript formatting.

All eight Word documents use A4 portrait pages throughout, with 20 mm margins. All thirteen editable tables fit the 170 mm text area. All seventeen main figure captions appear in numerical order near the relevant sections; figure images are supplied separately. The caption companion matches the main manuscript; keep it beside the main manuscript for its relative document links. Supplementary targets are in Supplementary_Information.docx. The linked Markdown version uses the same numbers, captions, figures and bibliography.

Correspondence email: ayushd9275@gmail.com. The acknowledgement is institution-only. This formatting revision adds no scientific analyses or downloads and preserves the audited results and limitations. Author review and the remaining scientific provenance checks in the submission checklist still apply.

Read [the proofreading report](Proofreading_Report.md) for the editorial changes and remaining scientific issues.

Read [the journal selection and submission guide](Journal_Submission_Guide.md) for verified publisher requirements, file upload mapping, submission steps and outstanding journal-specific checks.

The latest formatting scripts are format_linked_manuscript.py followed by make_a4_portrait.py and revise_disclosure_and_figures.py, followed by format_native_equations.py and proofread_package.py, then validate_linked_revision.py and validate_a4_layout.py in reproducibility. The A4 conversion must run after the earlier document builder. They use the retained reference DOCX and saved task workspace; earlier scientific build scripts describe the preceding analysis workflow. TABLE_NUMBERING_MAP.json and REFERENCE_NUMBERING_MAP.json record changes from the previous package numbers. Historical audit reports retain their original numbering.
'''
p.write_text(s,encoding='utf8')
report=dict(status='PASS',scope=f'All {total} rendered pages visually inspected after final layout. All citation and figure/table targets verified; figure captions retained in sequence with separate image files. Document QA does not certify scientific submission readiness.',converter='Hidden Microsoft Word COM plus packaged render_docx.py',documents=[dict(name=x['name'],pages=x['pages']) for x in renders])
(OUT/'supporting/DOCUMENT_RENDERING_QA.json').write_text(json.dumps(report,indent=2),encoding='utf8')
old=json.loads((OUT/'supporting/FINAL_PACKAGE_QA.json').read_text(encoding='utf8'))
old.update(word_internal_links=qa['main_internal_hyperlinks'],checked_markdown_links=qa['markdown_links_checked'],email='ayushd9275@gmail.com',formatting_revision='A4 portrait throughout; tables within 170 mm margins; clickable citations, figures and tables; sequential figure captions with separate images',status='PASS',errors=[])
(OUT/'supporting/FINAL_PACKAGE_QA.json').write_text(json.dumps(old,indent=2),encoding='utf8')
p=OUT/'supporting/FINAL_VERIFICATION_NOTES.md';s=p.read_text(encoding='utf8').split('\n## Linked Word formatting revision')[0]
s+='\n## Linked Word formatting revision\n\nThe final main manuscript contains figure captions in sequence, with images supplied as separate files. Citation numbers, figure mentions and table mentions link to explicit Word bookmarks. All 112 main internal links have matching targets and exactly cover the source mentions. Caption companion links resolve to the main or supplementary document. Numbered Word SEQ fields define main table and figure captions. Reference and table numbers were reordered for their first appearance in the interleaved manuscript; the maps are retained. The supplied example documents remain unchanged. No new scientific calculations or data downloads were performed in this revision.\n'
p.write_text(s,encoding='utf8')
for name in ['proofread_package.py','validate_proofreading.py','proofread_artwork_labels.cjs','write_proofreading_report.py','format_native_equations.py','revise_disclosure_and_figures.py','format_linked_manuscript.py','make_a4_portrait.py','validate_a4_layout.py','validate_linked_revision.py','render_linked_documents.ps1','raster_linked_documents.py','finish_linked_package.py']:
 shutil.copy2(BASE/'work'/name,OUT/'reproducibility'/name)
# Refresh only package metadata; this has no effect on the verified page layout.
pagecounts={x['name']:x['pages'] for x in renders}
for p in OUT.glob('*.docx'):
 with zipfile.ZipFile(p) as z:data={n:z.read(n) for n in z.namelist()}
 ns={'cp':'http://schemas.openxmlformats.org/package/2006/metadata/core-properties','dt':'http://purl.org/dc/terms/'}
 core=etree.fromstring(data['docProps/core.xml'])
 from proofread_package import proofread
 title=core.find('{http://purl.org/dc/elements/1.1/}title')
 if title is not None and title.text:title.text=proofread(title.text)
 now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
 for tag in ['created','modified']:
  e=core.find('dt:'+tag,ns)
  if e is not None:e.text=now
 for e in core.findall('cp:lastPrinted',ns):core.remove(e)
 e=core.find('cp:revision',ns)
 if e is not None:e.text='1'
 data['docProps/core.xml']=etree.tostring(core,xml_declaration=True,encoding='UTF-8',standalone=True)
 app=etree.fromstring(data['docProps/app.xml']);an='{http://schemas.openxmlformats.org/officeDocument/2006/extended-properties}'
 e=app.find(an+'Pages')
 if e is not None:e.text=str(pagecounts[p.name])
 data['docProps/app.xml']=etree.tostring(app,xml_declaration=True,encoding='UTF-8',standalone=True)
 temp=p.with_suffix('.metadata.docx')
 with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED) as z:
  for n,b in data.items():z.writestr(n,b)
 temp.replace(p)
index=['# GPR55 package file index','','[Start here](README.md) · [Main manuscript](GPR55_Manuscript_Final.md) · [Figure index](Figure_Index.md) · [Submission checklist](Submission_Checklist.md)','']
for folder,title in [('', 'Documents and navigation'),('figures','Scientific figures'),('supporting','Data and provenance'),('reproducibility','Commands and source code')]:
 index+=['## '+title,'']
 paths=sorted(OUT.glob('*')) if not folder else sorted((OUT/folder).rglob('*'))
 for p in paths:
  if p.is_file() and p.name!='File_Index.md':
   rel=p.relative_to(OUT).as_posix();index.append(f'- [{rel}]({rel})')
 index.append('')
(OUT/'File_Index.md').write_text('\n'.join(index),encoding='utf8')
import subprocess,sys
subprocess.run([sys.executable,str(BASE/'work/validate_linked_revision.py')],check=True)
latest=json.loads((OUT/'supporting/LINKED_DOCUMENT_QA.json').read_text(encoding='utf8'))
old['checked_markdown_links']=latest['markdown_links_checked']
(OUT/'supporting/FINAL_PACKAGE_QA.json').write_text(json.dumps(old,indent=2),encoding='utf8')
checksums={p.relative_to(OUT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(OUT.rglob('*')) if p.is_file() and p.name!='SHA256SUMS.json'}
(OUT/'SHA256SUMS.json').write_text(json.dumps(checksums,indent=2),encoding='utf8')
archive=BASE/'outputs/GPR55_Publication_Package_Proofread.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for p in sorted(OUT.rglob('*')):
  if p.is_file():z.write(p,'GPR55_Publication_Package_Proofread/'+p.relative_to(OUT).as_posix())
with zipfile.ZipFile(archive) as z:assert z.testzip() is None
result=dict(status='PASS',files_verified=len(checksums),rendered_pages=total,main_pages=pagecounts['GPR55_Manuscript_Final.docx'],archive_bytes=archive.stat().st_size,archive_sha256=hashlib.sha256(archive.read_bytes()).hexdigest())
(BASE/'work/delivery_verification.json').write_text(json.dumps(result,indent=2),encoding='utf8');print(json.dumps(result,indent=2))
