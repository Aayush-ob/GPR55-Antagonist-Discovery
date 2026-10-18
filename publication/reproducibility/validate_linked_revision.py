from pathlib import Path
from docx import Document
from docx.oxml.ns import qn
from collections import Counter
import re,json,hashlib,zipfile
BASE=next(p for p in Path(__file__).resolve().parents if (p/'work/build_final_package.py').exists());OUT=BASE/'outputs/GPR55_Publication_Package_Proofread'
model=json.loads((OUT/'supporting/final_content_model.json').read_text(encoding='utf8'))
errors=[];report={}
def check(ok,msg):
 if not ok:errors.append(msg)
d=Document(OUT/'GPR55_Manuscript_Final.docx')
bookmarks=[e.get(qn('w:name')) for e in d.element.xpath('//w:bookmarkStart')]
check(len(bookmarks)==len(set(bookmarks)),'Duplicate bookmarks')
for prefix,limit in [('table_',13),('figure_',17),('ref_',46)]:
 actual=[b for b in bookmarks if b.startswith(prefix)];check(actual==[prefix+str(i) for i in range(1,limit+1)],prefix+' order or count wrong')
 report[prefix+'targets']=len(actual)
links=d.element.xpath('//w:hyperlink');anchors=[h.get(qn('w:anchor')) for h in links if h.get(qn('w:anchor'))]
check(all(a in bookmarks for a in anchors),'Broken internal hyperlink')
report['main_internal_hyperlinks']=len(anchors)
# Every textual citation and every figure/table mention in the canonical content must be linked.
texts=[model['body']]+[f['caption'] for f in model['figures'] if f['number']!='S1']
for t in model['tables']:texts.extend([t['pre'],t['notes'],*[c for row in t['rows'] for c in row]])
expected=Counter()
for text in texts:
 for m in re.finditer(r'\[(\d+(?:,\d+)*)\]',text):
  for n in m[1].split(','):expected['ref_'+n]+=1
 for m in re.finditer(r'\b(Fig\.|Figure|Table) (\d+)\b',text):expected[('table_' if m[1]=='Table' else 'figure_')+m[2]]+=1
actual=Counter(anchors)
check(actual==expected,'Coverage mismatch: '+str(expected-actual)+' extra '+str(actual-expected))
report['expected_link_coverage']=sum(expected.values())
check(len(d.tables)==13,'Expected 13 native tables');check(len(d.inline_shapes)==0,'Main manuscript must have no embedded figures')
for t,canonical in zip(d.tables,model['tables']):
 check([[c.text for c in row.cells] for row in t.rows]==[[v.replace('**','') for v in row] for row in canonical['rows']],f'Table {canonical["number"]} data altered')
fields=d.element.xpath('//w:fldSimple');seqs=[f.get(qn('w:instr')) for f in fields]
check(sum(s.startswith('SEQ Figure') for s in seqs)==17,'Figure SEQ count');check(sum(s.startswith('SEQ Table') for s in seqs)==13,'Table SEQ count')
# Every caption retains its numerical target; images are separate files.
captions=[''.join(x.text or '' for x in p._p.iter(qn('w:t'))) for p in d.paragraphs if p.style.name=='Caption' and ''.join(x.text or '' for x in p._p.iter(qn('w:t'))).startswith('Figure ')]
for p in d.paragraphs:
 if p._p.xpath('.//w:drawing'):
  nxt=p._p.getnext();caption=''.join(nxt.itertext())
  # itertext duplicates in lxml wrappers; use explicit text nodes.
  caption=''.join(x.text or '' for x in nxt.iter(qn('w:t')))
  captions.append(caption)
check(len(captions)==17,'Expected 17 figure captions')
check(all(c.startswith('Figure '+str(i)+'. ') for i,c in enumerate(captions,1)),'Image/caption number mismatch')
check(not d.element.xpath('//wp:anchor'),'Unexpected floating figure')
maintext=''.join(x.text or '' for x in d.element.iter(qn('w:t')))
check('Gemini' not in maintext and 'Codex' not in maintext,'Outdated AI disclosure')
check('ChatGPT (OpenAI) and Claude (Anthropic)' in maintext,'Corrected AI disclosure absent')
check('ayushd9275@gmail.com' in maintext and '[EMAIL]' not in maintext,'Email missing')
check('Anju' not in maintext and 'Meshram' not in maintext,'Acknowledgement has name')
for value in ['−35.06 ± 4.33','−26.30 ± 1.94','−7.42 ± 2.42','−6.72 ± 2.40','8.76','0.70','14,012','6-31G*']:check(value in maintext,'Missing verified value '+value)
for p in OUT.glob('*.docx'):
 dd=Document(p);bm={x.get(qn('w:name')) for x in dd.element.xpath('//w:bookmarkStart')}
 for h in dd.element.xpath('//w:hyperlink'):
  a=h.get(qn('w:anchor'))
  if a:check(a in bm,p.name+' missing '+a)
 for rel in dd.part.rels.values():
  if rel.reltype.endswith('/hyperlink') and rel.is_external:
   target=rel.target_ref
   if target.startswith(('https:','http:','mailto:')):continue
   file,_,anchor=target.partition('#');f=OUT/file
   check(f.exists(),p.name+' missing external file '+file)
   if f.exists() and anchor and f.suffix=='.docx':
    b={x.get(qn('w:name')) for x in Document(f).element.xpath('//w:bookmarkStart')};check(anchor in b,p.name+' missing external bookmark '+target)
 s=''.join(x.text or '' for x in dd.element.iter(qn('w:t')))
 check('[EMAIL]' not in s,p.name+' placeholder left');check('Error! Reference source not found' not in s,p.name+' broken field text')
 check(not any(v in s for v in ['Ã','Â','\ufffd']),p.name+' encoding defect')
count=0
for p in OUT.glob('*.md'):
 for m in re.finditer(r'!?\[[^\]]*\]\(([^)]+)\)',p.read_text(encoding='utf8')):
  dest=m[1]
  if dest.startswith(('http:','https:')):continue
  file,_,anchor=dest.partition('#');target=p.parent/file if file else p
  check(target.exists(),p.name+' missing '+dest)
  if target.exists() and anchor and target.suffix=='.md':check(f'id="{anchor}"' in target.read_text(encoding='utf8'),p.name+' missing anchor '+dest)
  count+=1
report['markdown_links_checked']=count
orig=Path(r'E:\Thesis\_PUBLICATION_PACKAGE\03_CHATGPT_AUDIT_PASS2_2026-10-17\GPR55_Manuscript_AUDITED_V2.md')
check(hashlib.sha256(orig.read_bytes()).hexdigest()=='2bbee03c2b712f3c8894270cd8853c5db6daea2277f581ebe4f61cb5b2f2f99a','Original source changed')
report['table_renumbering']={str(t['original_number']):t['number'] for t in model['tables']}
report.update(status='FAIL' if errors else 'PASS',errors=errors)
(OUT/'supporting/LINKED_DOCUMENT_QA.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print(json.dumps(report,indent=2))
if errors:raise SystemExit(1)
