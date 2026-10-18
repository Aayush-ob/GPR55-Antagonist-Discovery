from pathlib import Path
import re,json,zipfile
from lxml import etree
BASE=Path(__file__).resolve().parents[1]
OUT=BASE/'outputs/GPR55_Publication_Package_Proofread'
REPLACEMENTS={
 'Claude (Anthropic), Gemini (Google), ChatGPT (OpenAI) and Codex (OpenAI)':'ChatGPT (OpenAI) and Claude (Anthropic)',
 'The use of Codex for the corrected computational workflow':'The use of ChatGPT for the corrected computational workflow',
 'OpenAI Codex (GPT-6, OpenAI)':'ChatGPT (OpenAI)',
 'Figures 1–17 are included with their captions in the main manuscript.':'Captions for Figures 1–17 are included in the main manuscript; the images are supplied as separate figure files.',
 'thirteen editable tables and seventeen numbered figures.':'thirteen editable tables and seventeen numbered figure captions; figure images are supplied separately.',
 '17 embedded figures with captions':'17 numbered figure captions with separate image files',
 'All seventeen main figures and their captions are embedded together in numerical order near the relevant sections.':'All seventeen main figure captions appear in numerical order near the relevant sections; figure images are supplied separately.',
 'All seventeen main figures and their captions are embedded together':'All seventeen main figure captions are retained with separate images',
 'The final main manuscript contains all figures with captions in sequence.':'The final main manuscript contains figure captions in sequence, with images supplied as separate files.',
 'every figure kept with its caption':'figure captions retained in sequence with separate image files',
 'embedded sequential figures and captions':'sequential figure captions with separate images',
}
def revise(s):
 for a,b in REPLACEMENTS.items():s=s.replace(a,b)
 return s
if __name__=='__main__':
 ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
 W='{'+ns['w']+'}'
 changes=[]
 for path in OUT.glob('*.docx'):
  with zipfile.ZipFile(path) as z:data={n:z.read(n) for n in z.namelist()}
  root=etree.fromstring(data['word/document.xml']);changed=False
  for p in root.xpath('//w:p',namespaces=ns):
   nodes=p.xpath('.//w:t',namespaces=ns)
   for a,b in REPLACEMENTS.items():
    text=''.join(n.text or '' for n in nodes)
    if a not in text:continue
    start=text.index(a);end=start+len(a);offset=0;written=False
    for n in nodes:
     t=n.text or '';left=offset;right=offset+len(t);offset=right
     if right<=start or left>=end:continue
     prefix=t[:max(0,start-left)];suffix=t[max(0,end-left):]
     n.text=prefix+(b if not written else '')+suffix;written=True
    changed=True
  if path.name=='GPR55_Manuscript_Final.docx':
   for p in list(root.xpath('//w:p[w:r/w:drawing]',namespaces=ns)):
    nxt=p.getnext();prev=p.getprevious()
    # Keep the original figure target on the caption after removing its image.
    marks=[e for e in p if e.tag in [W+'bookmarkStart',W+'bookmarkEnd']]
    for e in reversed(marks):p.remove(e);nxt.insert(0,e)
    for rid in p.xpath('.//@r:embed',namespaces={'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}):
     relroot=etree.fromstring(data['word/_rels/document.xml.rels'])
     for rel in list(relroot):
      if rel.get('Id')==rid:
       target=rel.get('Target');data.pop('word/'+target,None);relroot.remove(rel)
     data['word/_rels/document.xml.rels']=etree.tostring(relroot,xml_declaration=True,encoding='UTF-8',standalone=True)
    p.getparent().remove(p);changed=True
    if prev is not None and prev.xpath('.//w:br[@w:type="page"]',namespaces=ns) and not prev.xpath('.//w:t',namespaces=ns):prev.getparent().remove(prev)
  if changed:
   data['word/document.xml']=etree.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
   temp=path.with_suffix('.revised.docx')
   with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED) as z:
    for n,b in data.items():z.writestr(n,b)
   temp.replace(path)
   changes.append(path.name)
 for path in [*OUT.glob('*.md'),OUT/'supporting/final_content_model.json',BASE/'work/build_final_package.py',BASE/'work/finish_linked_package.py']:
  s=path.read_text(encoding='utf8');new=revise(s)
  if path.name=='GPR55_Manuscript_Final.md':new=re.sub(r'^!\[[^\n]*\]\([^\n]*\)\n','',new,flags=re.M)
  if new!=s:path.write_text(new,encoding='utf8')
 # Keep the reproducible scientific builder consistent with the corrected disclosure.
 (OUT/'reproducibility/build_final_package.py').write_text((BASE/'work/build_final_package.py').read_text(encoding='utf8'),encoding='utf8')
 print('Updated documents:',', '.join(changes))
