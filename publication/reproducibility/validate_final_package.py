from pathlib import Path
import json,re,zipfile,hashlib,xml.etree.ElementTree as ET
from PIL import Image
ROOT=Path(r'E:\Thesis\_PUBLICATION_PACKAGE\submission');OUT=ROOT/'FINAL_SUBMISSION_PACKAGE';WORK=ROOT/'_build_work'
model=json.loads((WORK/'final_content_model.json').read_text(encoding='utf8'));results={};errors=[]
def require(condition,message):
 if not condition:errors.append(message)
results['table_count']=len(model['tables']);results['main_figure_count']=sum(f['number']!='S1' for f in model['figures']);results['reference_count']=len(model['references'])
require(results['table_count']==13,'Expected thirteen tables');require(results['main_figure_count']==17,'Expected seventeen main figures')
main=(OUT/'GPR55_Manuscript_Final.md').read_text(encoding='utf8');require('Anju' not in main and 'Meshram' not in main,'Acknowledgement must be institution-only');require('—' not in main,'Unexpected em dash');require('[EMAIL]' in main,'Missing email placeholder')
for value in ['−35.06 ± 4.33','−26.30 ± 1.94','−7.42 ± 2.42','−6.72 ± 2.40','8.76','0.70','14,012']:require(value in main,'Missing verified result '+value)
links=0
for p in OUT.glob('*.md'):
 content=p.read_text(encoding='utf8')
 require(not any(v in content for v in ['Ã','Â','\ufffd']),f'Encoding defect in {p.name}')
 for m in re.finditer(r'!?\[[^\]]*\]\(([^)]+)\)',content):
  dest=m[1]
  if dest.startswith(('https:','http:')):continue
  name,sep,anchor=dest.partition('#');target=p.parent/name if name else p;links+=1
  require(target.exists(),f'Broken link {p.name}: {dest}')
  if anchor and target.suffix=='.md' and target.exists():require(f'id="{anchor}"' in target.read_text(encoding='utf8'),f'Broken anchor {p.name}: {dest}')
results['checked_markdown_links']=links
NS={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
for p in OUT.glob('*.docx'):
 with zipfile.ZipFile(p) as z:
  doc=ET.fromstring(z.read('word/document.xml'));bookmarks={e.get('{'+NS['w']+'}name') for e in doc.findall('.//w:bookmarkStart',NS)};anchors=[e.get('{'+NS['w']+'}anchor') for e in doc.findall('.//w:hyperlink',NS) if e.get('{'+NS['w']+'}anchor')]
  for a in anchors:require(a in bookmarks,f'Broken Word bookmark {p.name}: {a}')
  texts=''.join(doc.itertext());require('Error! Reference source not found' not in texts,'Broken Word reference '+p.name)
  require(not any(v in texts for v in ['Ã','Â','\ufffd']),f'Encoding defect in {p.name}')
  require(not doc.findall('.//w:pBdr',NS),'Unexpected paragraph border '+p.name)
  for paragraph in doc.findall('.//w:p',NS):
   require(''.join(paragraph.itertext()).strip()!='---','Markdown separator leaked into '+p.name)
  if p.name=='GPR55_Manuscript_Final.docx':
   require(len(doc.findall('.//w:tbl',NS))==13,'Wrong native Word table count');require('6-31G*' in texts,'Basis set asterisk missing in Word');require('Anju' not in texts,'Supervisor named in Word');results['word_internal_links']=len(anchors)
results['figure_assets']=[]
for f in model['figures']:
 for key in ['png','tiff','svg']:require((OUT/f[key]).exists(),f'Missing {key} for '+f['title'])
 with Image.open(OUT/f['png']) as im:
  require(im.width>=5000,'Insufficient pixel width '+f['stem']);results['figure_assets'].append(dict(number=f['number'],filename=f['png'],pixels=list(im.size)))
highlights=(OUT/'Highlights.txt').read_text(encoding='utf8').splitlines();results['highlight_characters']=[len(h) for h in highlights];require(3<=len(highlights)<=5 and all(len(h)<=85 for h in highlights),'Highlights invalid')
original=Path(r'E:\Thesis\_PUBLICATION_PACKAGE\03_CHATGPT_AUDIT_PASS2_2026-10-17\GPR55_Manuscript_AUDITED_V2.md');results['original_sha256']=hashlib.sha256(original.read_bytes()).hexdigest();require(results['original_sha256']=='2bbee03c2b712f3c8894270cd8853c5db6daea2277f581ebe4f61cb5b2f2f99a','Original manuscript changed')
results['docx_count']=len(list(OUT.glob('*.docx')));require(results['docx_count']==8,'Expected eight DOCX documents')
results['errors']=errors;results['status']='PASS' if not errors else 'FAIL'
(OUT/'supporting'/'FINAL_PACKAGE_QA.json').write_text(json.dumps(results,indent=2),encoding='utf8');print(json.dumps(results,indent=2),flush=True)
if errors:raise SystemExit(1)
