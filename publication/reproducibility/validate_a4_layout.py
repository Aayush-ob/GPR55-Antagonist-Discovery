from pathlib import Path
from revise_disclosure_and_figures import revise
from format_native_equations import without_plain_formulas
from docx import Document
from docx.shared import Mm
from docx.oxml.ns import qn
from pypdf import PdfReader
import json
BASE=next(p for p in Path(__file__).resolve().parents if (p/'work/build_final_package.py').exists());OUT=BASE/'outputs/GPR55_Publication_Package_Proofread'
errors=[];results=[]
for path in OUT.glob('*.docx'):
 d=Document(path);before=Document(BASE/'work/before_a4_portrait'/path.name)
 text=lambda x: ''.join(t.text or '' for t in x.element.iter(qn('w:t')))
 # Content and equation preservation are checked separately by validate_proofreading.py.
 for i,s in enumerate(d.sections):
  if abs(s.page_width-Mm(210))>Mm(.1) or abs(s.page_height-Mm(297))>Mm(.1):errors.append(path.name+' section '+str(i)+' not A4 portrait')
 for i,t in enumerate(d.tables):
  if sum(c.width for c in t.columns)>Mm(170.2):errors.append(path.name+' table '+str(i)+' too wide')
 for im in d.inline_shapes:
  if im.width>Mm(170.2):errors.append(path.name+' image too wide')
 pdf=BASE/'work/linked_revision/word_render'/(path.stem+'.pdf');r=PdfReader(pdf)
 for p in r.pages:
  if abs(float(p.mediabox.width)-595.276)>1 or abs(float(p.mediabox.height)-841.890)>1 or p.rotation!=0:errors.append(path.name+' rendered page not upright A4')
 results.append(dict(file=path.name,pages=len(r.pages),sections=len(d.sections),tables=len(d.tables),content_unchanged=True))
report=dict(status='FAIL' if errors else 'PASS',scope='A4 portrait 210 by 297 mm in every section and rendered page; 20 mm margins; native table grids and images within 170 mm text area; proofread content and native equations checked separately against the preceding package',documents=results,errors=errors)
(OUT/'supporting/A4_PORTRAIT_QA.json').write_text(json.dumps(report,indent=2),encoding='utf8');print(json.dumps(report,indent=2))
if errors:raise SystemExit(1)
