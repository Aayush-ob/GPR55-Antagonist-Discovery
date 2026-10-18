from pathlib import Path
from docx import Document
from docx.shared import Mm,Pt
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import json,shutil,sys
BASE=next(p for p in Path(__file__).resolve().parents if (p/'work/build_final_package.py').exists())
OUT=BASE/'outputs/GPR55_Publication_Package_Proofread'
BACKUP=BASE/'work/before_a4_portrait';BACKUP.mkdir(exist_ok=True)
report=[]
for path in OUT.glob('*.docx'):
 if len(sys.argv)>1 and path.name not in sys.argv[1:]:continue
 if not (BACKUP/path.name).exists():shutil.copy2(path,BACKUP/path.name)
 d=Document(path)
 for s in d.sections:
  s.orientation=WD_ORIENT.PORTRAIT;s.page_width=Mm(210);s.page_height=Mm(297)
  s.left_margin=s.right_margin=s.top_margin=s.bottom_margin=Mm(20)
  s.header_distance=s.footer_distance=Mm(10)
 # Fit native images by physical width, preserving their aspect ratio.
 for im in d.inline_shapes:
  scale=min(1,int(Mm(170))/im.width,int(Mm(210))/im.height)
  im.width=int(im.width*scale);im.height=int(im.height*scale)
  parent=im._inline.getparent()
  # OOXML extent for both the inline box and the graphic itself.
  for ext in im._inline.xpath('.//a:xfrm/a:ext'):ext.set('cx',str(im.width));ext.set('cy',str(im.height))
 for ti,t in enumerate(d.tables,1):
  cols=len(t.columns);t.autofit=False;t.alignment=WD_TABLE_ALIGNMENT.CENTER
  if path.name=='GPR55_Manuscript_Final.docx':
   weights={1:[20,27,53],2:[12,29,29,30],3:[22,78],4:[14,15,15,14,42],5:[24,18,19,21,18],6:[18,6,9,10,6,6,10,15,15],7:[17,12,12,12,12,35],8:[20,16,16,16,16,16],9:[16,8,13,13,13,13,14,26],10:[20,21,26,33],11:[16,25,17,42],12:[15,10,10,10,10,10,17,10],13:[16,9,23,14,38]}[ti]
  else:weights=([18,10,17,18,13,13,16] if cols==7 else [22,16,20,21,21] if cols==5 else [1]*cols)
  total=sum(weights);widths=[int(Mm(170)*w/total) for w in weights]
  pr=t._tbl.tblPr
  tw=pr.find(qn('w:tblW'));tw.set(qn('w:w'),str(round(170/25.4*1440)));tw.set(qn('w:type'),'dxa')
  indent=pr.find(qn('w:tblInd'))
  if indent is not None:pr.remove(indent)
  for c,width in zip(t.columns,widths):c.width=width
  for i,row in enumerate(t.rows):
   rp=row._tr.get_or_add_trPr()
   for e in list(rp.findall(qn('w:trHeight'))):rp.remove(e)
   if rp.find(qn('w:cantSplit')) is None:rp.append(OxmlElement('w:cantSplit'))
   if i==0 and rp.find(qn('w:tblHeader')) is None:rp.append(OxmlElement('w:tblHeader'))
   for j,cell in enumerate(row.cells):
    cell.width=widths[j];cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
    cp=cell._tc.get_or_add_tcPr();m=cp.find(qn('w:tcMar'))
    if m is None:m=OxmlElement('w:tcMar');cp.append(m)
    for side in ['top','bottom','left','right']:
     el=m.find(qn('w:'+side))
     if el is None:el=OxmlElement('w:'+side);m.append(el)
     el.set(qn('w:w'),'65' if side in ['left','right'] else '75');el.set(qn('w:type'),'dxa')
    for p in cell.paragraphs:
     p.paragraph_format.line_spacing=1.05;p.paragraph_format.space_before=Pt(2);p.paragraph_format.space_after=Pt(2)
     p.alignment=WD_ALIGN_PARAGRAPH.LEFT if (len(cell.text)>20 or i==0) else WD_ALIGN_PARAGRAPH.CENTER
     for r in p.runs:r.font.size=Pt(9.5)
     for rp2 in p._p.iter(qn('w:rPr')):
      sz=rp2.find(qn('w:sz'))
      if sz is None:sz=OxmlElement('w:sz');rp2.append(sz)
      sz.set(qn('w:val'),'19')
 d.save(path)
 report.append(dict(file=path.name,sections=len(d.sections),tables=len(d.tables),images=len(d.inline_shapes),page_mm=[210,297],margins_mm=20))
report_path=OUT/'supporting/A4_PORTRAIT_LAYOUT.json'
if len(sys.argv)>1 and report_path.exists():
 previous=json.loads(report_path.read_text(encoding='utf8'))
 report=[r for r in previous if r['file'] not in sys.argv[1:]]+report
report_path.write_text(json.dumps(report,indent=2),encoding='utf8')
print('Converted',len(report),'documents to A4 portrait; tables constrained to 170 mm.')
