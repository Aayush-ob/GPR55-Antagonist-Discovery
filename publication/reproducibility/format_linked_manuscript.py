from pathlib import Path
import ast, re, json, shutil, hashlib, zipfile
from copy import deepcopy
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.section import WD_SECTION_START, WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image

BASE=next(p for p in Path(__file__).resolve().parents if (p/'work/build_final_package.py').exists())
OUT=BASE/'outputs/GPR55_Publication_Package_Proofread'
WORK=BASE/'work/linked_revision';WORK.mkdir(exist_ok=True)
REF=Path(r'C:\Users\ayush\Downloads\Manuscript Final\Manuscript\Bioinfo Manuscript.docx')
SOURCE=Path(r'E:\Thesis\_PUBLICATION_PACKAGE\submission\_build_work\final_content_model.json')
EMAIL='ayushd9275@gmail.com'
model=json.loads(SOURCE.read_text(encoding='utf8'))
# Main tables are numbered by first citation, as required in a manuscript.
mapping={1:1,4:2,2:3,3:4,**{i:i for i in range(5,14)}}
def renumber(s):
 return re.sub(r'\bTable (\d+)\b',lambda m:'Table '+str(mapping[int(m[1])]),s).replace('[EMAIL]',EMAIL)
body=renumber(model['body'])
for t in model['tables']:
 t['original_number']=t['number'];t['number']=mapping[t['number']]
 for key in ['title','pre','notes']:t[key]=renumber(t[key])
 t['rows']=[[renumber(v) for v in row] for row in t['rows']]
model['tables'].sort(key=lambda t:t['number']);model['body']=body
for f in model['figures']:f['caption']=renumber(f['caption'])
tables={t['number']:t for t in model['tables']};figs={f['number']:f for f in model['figures']}

# Reuse tested table and inline-link helpers without executing the scientific builder.
tree=ast.parse((BASE/'work/build_final_package.py').read_text(encoding='utf8'))
names={'bookmark','link','inline','addtable','mdlinks'}
bookmark_id=0
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name in names:
  exec(compile(ast.Module(body=[node],type_ignores=[]),'<existing helpers>','exec'),globals())

def mdlinks(s):
 s=re.sub(r'\b(?:Fig\.|Figure) (\d+)\b',lambda m:f'[Figure {m[1]}](#figure-{m[1]})',s)
 s=re.sub(r'\bTable (\d+)\b',lambda m:f'[Table {m[1]}](#table-{m[1]})',s)
 s=re.sub(r'\[(\d+(?:,\d+)*)\]',lambda m:'\\['+', '.join(f'[{n}](#reference-{n})' for n in m[1].split(','))+'\\]',s)
 return s.replace('Supplementary Fig. S1','[Supplementary Figure S1](Supplementary_Information.md#figure-s1)').replace('Supplementary Table S1','[Supplementary Table S1](Supplementary_Information.md#table-s1)').replace('Supplementary Table S2','[Supplementary Table S2](Supplementary_Information.md#table-s2)')

def link(p,label,anchor=None,url=None):
 h=OxmlElement('w:hyperlink');h.set(qn('w:history'),'1')
 if anchor:
  h.set(qn('w:anchor'),anchor);h.set(qn('w:tooltip'),'Go to '+('reference '+anchor[4:] if anchor.startswith('ref_') else anchor.replace('_',' ')))
 if url:
  from docx.opc.constants import RELATIONSHIP_TYPE as RT
  h.set(qn('r:id'),p.part.relate_to(url,RT.HYPERLINK,is_external=True))
 r=OxmlElement('w:r');pr=OxmlElement('w:rPr')
 for tag,val in [('color','0563C1'),('u','single')]:
  e=OxmlElement('w:'+tag);e.set(qn('w:val'),val);pr.append(e)
 r.append(pr);t=OxmlElement('w:t');t.text=label.replace(' ','\u00a0') if anchor and anchor.startswith(('figure_','table_')) else label;r.append(t);h.append(r);p._p.append(h)

def para(d,s,style=None):
 p=d.add_paragraph(style=style);inline(p,s);return p

def font(style,size,bold=False,italic=False):
 style.font.name='Times New Roman';style.font.size=Pt(size);style.font.bold=bold;style.font.italic=italic;style.font.color.rgb=RGBColor(0,0,0)
 rp=style.element.get_or_add_rPr();rf=rp.find(qn('w:rFonts'))
 if rf is not None:
  for k in list(rf.attrib):
   if 'Theme' in k or 'theme' in k:del rf.attrib[k]
  for k in ['ascii','hAnsi','cs','eastAsia']:rf.set(qn('w:'+k),'Times New Roman')

def template_document():
 d=Document(REF)
 for e in list(d.element.body):
  if e.tag!=qn('w:sectPr'):d.element.body.remove(e)
 # Source styles, theme and page geometry are retained; research content is replaced.
 for s in d.styles:
  if s.type==1:font(s,12)
 for name,size,bold,italic in [('Normal',12,False,False),('Title',18,True,False),('Heading 1',14,True,False),('Heading 2',12,True,True),('Heading 3',12,True,False),('Caption',11,False,False),('Paper- author',12,False,True),('Paper- affiliations',10,False,False)]:font(d.styles[name],size,bold,italic)
 n=d.styles['Normal'].paragraph_format;n.line_spacing=1.1;n.space_after=Pt(6);n.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
 for key in ['Heading 1','Heading 2','Heading 3']:
  pf=d.styles[key].paragraph_format;pf.keep_with_next=True;pf.space_before=Pt(12);pf.space_after=Pt(6);pf.line_spacing=1.15
 c=d.styles['Caption'].paragraph_format;c.alignment=WD_ALIGN_PARAGRAPH.LEFT;c.line_spacing=1.05;c.space_after=Pt(6)
 t=d.styles['Title'].paragraph_format;t.space_before=Pt(0);t.space_after=Pt(12);t.line_spacing=1.0;t.alignment=WD_ALIGN_PARAGRAPH.LEFT
 for root in [d.element,d.styles.element]:
  for e in list(root.iter(qn('w:pBdr'))):e.getparent().remove(e)
 s=d.sections[0];s.page_width=Inches(8.5);s.page_height=Inches(11);s.top_margin=s.bottom_margin=s.left_margin=s.right_margin=Inches(1)
 for story in [s.header,s.footer]:
  for p in story.paragraphs:p.clear()
 p=s.footer.paragraphs[0];p.alignment=WD_ALIGN_PARAGRAPH.CENTER
 f=OxmlElement('w:fldSimple');f.set(qn('w:instr'),'PAGE');p._p.append(f)
 d.core_properties.author='Ayush Kumar Dewangan';d.core_properties.last_modified_by='Ayush Kumar Dewangan';d.core_properties.title=body.splitlines()[0][2:];d.core_properties.subject='GPR55 computational ligand prioritization'
 d.core_properties.comments=''
 return d

def section(d,landscape=False):
 s=d.add_section(WD_SECTION_START.NEW_PAGE)
 # Reduce the section-ending paragraph so it cannot displace a caption.
 p=d.paragraphs[-1];p.paragraph_format.space_before=Pt(0);p.paragraph_format.space_after=Pt(0);p.paragraph_format.line_spacing=Pt(1)
 for r in p.runs:r.font.size=Pt(1)
 s.orientation=WD_ORIENT.LANDSCAPE if landscape else WD_ORIENT.PORTRAIT
 s.page_width=Inches(11 if landscape else 8.5);s.page_height=Inches(8.5 if landscape else 11)
 s.top_margin=s.bottom_margin=Inches(.5 if landscape else 1);s.left_margin=s.right_margin=Inches(.65 if landscape else 1)

def seq(p,label,n):
 p.add_run(label+' ')
 f=OxmlElement('w:fldSimple');f.set(qn('w:instr'),f'SEQ {label} \\* ARABIC')
 r=OxmlElement('w:r');t=OxmlElement('w:t');t.text=str(n);r.append(t);f.append(r);p._p.append(f)

def table(d,t):
 p=d.add_paragraph(style='Caption');seq(p,'Table',t['number']);p.add_run('. '+t['title']);bookmark(p,'table_'+str(t['number']));p.paragraph_format.keep_with_next=True
 for r in p.runs:r.bold=True
 if t['pre']:para(d,t['pre'],'Caption').paragraph_format.keep_with_next=True
 addtable(d,t['rows'])
 if t['notes']:para(d,t['notes'],'Caption')

def figure(d,f):
 p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.space_after=Pt(4);p.paragraph_format.keep_with_next=True;bookmark(p,'figure_'+str(f['number']))
 image=OUT/f['png'];proxy=WORK/(f['stem']+'_word.png')
 with Image.open(image) as im:
  w,h=im.size;im.thumbnail((3300,2100));im.save(proxy)
 width=min(9.7,5.35*w/h)
 p.add_run().add_picture(str(proxy),width=Inches(width))
 p=d.add_paragraph(style='Caption');seq(p,'Figure',f['number']);p.add_run('. ');inline(p,f['caption'])
 p.paragraph_format.keep_together=True

table_at={24:[1,2],36:[3,4],58:[5,6,7],65:[8,9,10],71:[11,12,13]}
figure_at={24:[1,2,3],58:list(range(4,15)),71:[15,16,17]}
# Number references by their first citation in the final interleaved reading order.
order=[]
def collect(s):
 for m in re.finditer(r'\[(\d+(?:,\d+)*)\]',s):
  for n in map(int,m[1].split(',')):
   if n not in order:order.append(n)
for i,b in enumerate(body.split('\n\n')):
 collect(b)
 for n in table_at.get(i,[]):
  t=tables[n];collect(t['pre'])
  for row in t['rows']:
   for v in row:collect(v)
  collect(t['notes'])
 for n in figure_at.get(i,[]):collect(figs[n]['caption'])
assert len(order)==46
refmap={n:i+1 for i,n in enumerate(order)}
def cite(s):return re.sub(r'\[(\d+(?:,\d+)*)\]',lambda m:'['+','.join(str(refmap[int(n)]) for n in m[1].split(','))+']',s)
body=cite(body);model['body']=body
for t in model['tables']:
 for key in ['pre','notes']:t[key]=cite(t[key])
 t['rows']=[[cite(v) for v in row] for row in t['rows']]
for f in model['figures']:f['caption']=cite(f['caption'])
for r in model['references']:r['previous_package_number']=r['number'];r['number']=refmap[r['number']]
model['references'].sort(key=lambda r:r['number'])
md=[];d=template_document()
def mdtable(t):
 s=f'\n<a id="table-{t["number"]}"></a>\n\n### Table {t["number"]} {t["title"]}\n\n'+mdlinks(t['pre'])+'\n\n'
 s+='| '+' | '.join(mdlinks(v) for v in t['rows'][0])+' |\n| '+' | '.join(['---']*len(t['rows'][0]))+' |\n'
 for row in t['rows'][1:]:s+='| '+' | '.join(mdlinks(v) for v in row)+' |\n'
 return s+'\n'+mdlinks(t['notes'])+'\n'
for i,b in enumerate(body.split('\n\n')):
 if b.strip() in ['','---']:continue
 if b.startswith('# '):d.add_paragraph(b[2:],'Title')
 elif b.startswith('#### '):d.add_heading(b[5:],3)
 elif b.startswith('### '):d.add_heading(b[4:].replace('*',''),2)
 elif b.startswith('## '):d.add_heading(b[3:],1)
 elif b.startswith('\\['):
  p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER
  math=OxmlElement('m:oMath')
  def mr(text):
   r=OxmlElement('m:r');t=OxmlElement('m:t');t.text=text;r.append(t);return r
  for j,(base,sub) in enumerate([('ΔG','endpoint'),('ΔE','vdW'),('ΔE','elec'),('ΔG','GB'),('ΔG','nonpolar')]):
   if j:math.append(mr(' = ' if j==1 else ' + '))
   ss=OxmlElement('m:sSub');e=OxmlElement('m:e');e.append(mr(base));su=OxmlElement('m:sub');su.append(mr(sub));ss.append(e);ss.append(su);math.append(ss)
  p._p.append(math)
 elif i==1:para(d,'Ayush Kumar Dewangan','Paper- author')
 elif i==2:para(d,b.split('**')[-1].strip(),'Paper- affiliations')
 else:para(d,b)
 md.append(mdlinks(b)+'\n\n')
 items=[('table',n) for n in table_at.get(i,[])]+[('figure',n) for n in figure_at.get(i,[])]
 if items:
  section(d,True)
  for j,(kind,n) in enumerate(items):
   if j and not (kind=='table' and n in [4,9,12] and items[j-1][0]=='table'):d.add_page_break()
   if kind=='table':table(d,tables[n]);md.append(mdtable(tables[n])+'\n')
   else:
    f=figs[n];figure(d,f)
    md.append(f'<a id="figure-{n}"></a>\n\n### {f["title"]}\n\n![{f["title"]}]({f["png"]})\n\n**Figure {n}.** '+mdlinks(f['caption'])+f'\n\n[PNG]({f["png"]}) · [TIFF]({f["tiff"]}) · [SVG]({f["svg"]}) · [Figure index](Figure_Index.md#figure-{n})\n\n')
  section(d,False)
d.add_heading('References',1);md.append('## References\n\n')
for r in model['references']:
 p=d.add_paragraph();p.add_run('['+str(r['number'])+'] ');inline(p,r['text']);bookmark(p,'ref_'+str(r['number']))
 p.paragraph_format.line_spacing=1.0;p.paragraph_format.space_after=Pt(5);p.paragraph_format.left_indent=Inches(.33);p.paragraph_format.first_line_indent=Inches(-.33)
 for run in p.runs:run.font.size=Pt(11)
 md.append(f'<a id="reference-{r["number"]}"></a>\n\n[{r["number"]}] {r["text"]}\n\n')
d.save(OUT/'GPR55_Manuscript_Final.docx');(OUT/'GPR55_Manuscript_Final.md').write_text(''.join(md),encoding='utf8')

# Companion caption file uses the same captions and numbering, with links to main targets.
cap=template_document();cap.core_properties.title='GPR55 figure captions';cap.add_paragraph('GPR55 figure captions','Title')
para(cap,'Figures 1–17 are included with their captions in the main manuscript. Supplementary Figure S1 is included in the supplementary information.')
for f in model['figures']:
 p=cap.add_paragraph(style='Caption');p.paragraph_format.keep_together=True
 link(p,'Figure '+str(f['number']),url=('Supplementary_Information.docx#figure_S1' if f['number']=='S1' else 'GPR55_Manuscript_Final.docx#figure_'+str(f['number'])))
 p.add_run('. ')
 inline(p,f['caption'])
 # All caption references target the main manuscript, including figure mentions.
 from docx.opc.constants import RELATIONSHIP_TYPE as RT
 for h in p._p.xpath('.//w:hyperlink'):
  anchor=h.get(qn('w:anchor'))
  if anchor:
   del h.attrib[qn('w:anchor')]
   h.set(qn('r:id'),p.part.relate_to('GPR55_Manuscript_Final.docx#'+anchor,RT.HYPERLINK,is_external=True))
 p.paragraph_format.space_after=Pt(14)
cap.save(OUT/'Figure_Captions.docx')

# Local changes in companion documents and navigation; historical evidence is preserved.
def replacements(s):
 s=s.replace('the [EMAIL] placeholder, ','').replace('[EMAIL] placeholder','correspondence email')
 s=s.replace('Replace [EMAIL] in title page, manuscript metadata and cover letter; confirm the exact correspondence address.','Correspondence email is '+EMAIL+' in the title page, manuscript and cover letter; confirm it before submission.')
 return s.replace('[EMAIL]',EMAIL)
for p in OUT.glob('*.docx'):
 if p.name in ['GPR55_Manuscript_Final.docx','Figure_Captions.docx']:continue
 doc=Document(p)
 for root in [doc.element,*[s.header._element for s in doc.sections],*[s.footer._element for s in doc.sections]]:
  for t in root.iter(qn('w:t')):
   if t.text:t.text=replacements(t.text)
 doc.save(p)
for p in OUT.glob('*.md'):
 if p.name=='GPR55_Manuscript_Final.md':continue
 p.write_text(replacements(p.read_text(encoding='utf8')),encoding='utf8')
(OUT/'supporting/final_content_model.json').write_text(json.dumps(model,ensure_ascii=False,indent=2),encoding='utf8')
(OUT/'supporting/TABLE_NUMBERING_MAP.json').write_text(json.dumps(mapping,indent=2),encoding='utf8')
(OUT/'supporting/REFERENCE_NUMBERING_MAP.json').write_text(json.dumps(refmap,indent=2),encoding='utf8')
index='# GPR55 figure index\n\n[Main manuscript](GPR55_Manuscript_Final.md) · [Supplementary information](Supplementary_Information.md)\n\n'
for f in model['figures']:
 n=f['number'];target='Supplementary_Information.md#figure-s1' if n=='S1' else 'GPR55_Manuscript_Final.md#figure-'+str(n)
 caption=mdlinks(f['caption']).replace('](#reference-','](GPR55_Manuscript_Final.md#reference-').replace('](#figure-','](GPR55_Manuscript_Final.md#figure-').replace('](#table-','](GPR55_Manuscript_Final.md#table-')
 index+=f'<a id="figure-{n}"></a>\n\n## {f["title"]}\n\n[Manuscript caption]({target})\n\n[PNG]({f["png"]}) · [TIFF]({f["tiff"]}) · [SVG]({f["svg"]})\n\n'+caption+'\n\nSources: '+'; '.join('`'+s+'`' for s in f['sources'])+'\n\nAssembly: '+f['method']+'.\n\n'
(OUT/'Figure_Index.md').write_text(index,encoding='utf8')
readme=OUT/'README.md';readme.write_text(readme.read_text(encoding='utf8')+'\n## Word navigation and layout\n\nUse Ctrl+click in Word to follow an in-text citation number to its bibliography entry, or a figure or table mention to the corresponding item. Figures and captions are embedded together in numerical order within the manuscript. Tables are editable and numbered in first-citation order. Figures 4–14 are placed with their Results discussion, following their earlier Methods mentions. The separate caption document is a matching companion. Correspondence: '+EMAIL+'.\n',encoding='utf8')
shutil.copy2(Path(__file__),OUT/'reproducibility/format_linked_manuscript.py')
print('Built linked manuscript and matching captions; email updated in companion documents.')
