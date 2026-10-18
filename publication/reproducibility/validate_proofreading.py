from pathlib import Path
import json,re,zipfile,hashlib
from lxml import etree as E
from docx import Document
from proofread_package import proofread,SOURCE,OUT,NS,W
BASE=Path(__file__).resolve().parents[1]
errors=[];changes=[];results=[]
def check(ok,msg):
 if not ok:errors.append(msg)
def canon(s):return s.replace('−','-').replace(',','').rstrip('*').replace('**','')
for p in OUT.glob('*.docx'):
 with zipfile.ZipFile(SOURCE/p.name) as z:old=E.fromstring(z.read('word/document.xml'))
 with zipfile.ZipFile(p) as z:new=E.fromstring(z.read('word/document.xml'))
 before=old.xpath('//w:p',namespaces=NS);after=new.xpath('//w:p',namespaces=NS)
 check(len(before)==len(after),p.name+' paragraph count changed')
 edits=0
 for index,(a,b) in enumerate(zip(before,after)):
  plain=lambda e:''.join(x.text or '' for x in e.iter(W+'t'))
  previous=plain(a);current=plain(b)
  bib=bool(a.xpath('.//w:bookmarkStart[starts-with(@w:name,"ref_")]',namespaces=NS))
  expected=proofread(previous,bib)
  if a.xpath('ancestor::w:tc',namespaces=NS) and re.match(r'^-\d',expected):expected='−'+expected[1:]
  check(expected==current,p.name+f' unexpected edit at paragraph {index}')
  if previous!=current:
   edits+=1;changes.append(dict(file=p.name,paragraph=index,before=previous,after=current))
  if a.xpath('ancestor::w:tc',namespaces=NS) and re.fullmatch(r'[+−\-\d., ±*]+',previous.strip()):
   check(canon(previous)==canon(current),p.name+' numeric table value changed')
 math=lambda root:[E.tostring(x) for x in root.xpath('//m:oMath',namespaces=NS)]
 check(math(old)==math(new),p.name+' native equations changed')
 anchors=lambda root:[(x.get(W+'anchor'),x.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')) for x in root.xpath('//w:hyperlink',namespaces=NS)]
 check(anchors(old)==anchors(new),p.name+' hyperlink target changed')
 main=Document(p)
 if p.name=='GPR55_Manuscript_Final.docx':
  check(len(main.inline_shapes)==0,'Images reintroduced into manuscript')
  check(len(main.tables)==13,'Native table count changed')
 s=''.join(x.text or '' for x in new.iter(W+'t'))
 check('Gemini' not in s and 'Codex' not in s,'Incorrect AI disclosure in '+p.name)
 check('Anju' not in s and 'Meshram' not in s,'Named acknowledgement in '+p.name)
 check('—' not in s,'Em dash in '+p.name)
 results.append(dict(file=p.name,edited_paragraphs=edits,native_equations_preserved=len(math(new)),hyperlink_targets_preserved=len(anchors(new))))
model=json.loads((OUT/'supporting/final_content_model.json').read_text(encoding='utf8'))
main=Document(OUT/'GPR55_Manuscript_Final.docx')
for table,m in zip(main.tables,model['tables']):check([[x.text for x in r.cells] for r in table.rows]==[[x.replace('**','') for x in r] for r in m['rows']],f'Table {m["number"]} disagrees with content model')
# Proofread markdown and Word share spelling and numeric values, while Word retains native equations.
for name in ['GPR55_Manuscript_Final.md','Figure_Index.md','Supplementary_Information.md','Cover_Letter.md','Highlights.txt']:
 s=(OUT/name).read_text(encoding='utf8')
 check('Gemini' not in s and 'Codex (OpenAI)' not in s,'Old AI disclosure in '+name)
check(all(len(x)<=85 for x in (OUT/'Highlights.txt').read_text(encoding='utf8').splitlines()),'Highlight exceeds 85 characters')
report=dict(status='FAIL' if errors else 'PASS',scope='Proofread prose matches the approved edit map; numerical table values, native equation XML and hyperlink targets are preserved',documents=results,errors=errors)
(OUT/'supporting/PROOFREADING_INVARIANTS.json').write_text(json.dumps(report,indent=2),encoding='utf8')
(OUT/'supporting/PROOFREADING_CHANGE_LOG.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps(report,indent=2))
if errors:raise SystemExit(1)
