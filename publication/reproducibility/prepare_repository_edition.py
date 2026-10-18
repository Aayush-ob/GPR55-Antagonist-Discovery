from pathlib import Path
import shutil,json,re,zipfile,copy
from lxml import etree as E
BASE=Path(__file__).resolve().parents[1]
SRC=BASE/'outputs/GPR55_Publication_Package_Proofread'
OUT=BASE/'outputs/GPR55_Publication_Package_Repository'
shutil.copytree(SRC,OUT,dirs_exist_ok=True)
URL='https://github.com/Aayush-ob/GPR55-Antagonist-Discovery'
OLD='The supplementary package contains corrected per-frame interaction metrics, system summaries, analysis definitions, source-file checksums and analysis scripts. Original structures, docking inputs, production topologies and trajectories are retained by the author and are available on reasonable request. No public repository accession has been assigned.'
NEW='The manuscript, figure files, corrected per-frame interaction metrics, system summaries, analysis definitions, source-file checksums and analysis scripts are available in the project repository at '+URL+'. This repository accompanies a manuscript derived from the author’s thesis and existing project data; the thesis document is not deposited there. Full production topologies and trajectories are retained by the author and are available on reasonable request. The repository includes historical project files separately from the corrected publication package.'
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main';NS={'w':W};q=lambda n:'{'+W+'}'+n
changes=[]
for path in OUT.glob('*.docx'):
 with zipfile.ZipFile(path) as z:parts={n:z.read(n) for n in z.namelist()}
 root=E.fromstring(parts['word/document.xml'])
 first_section=root.find('.//'+q('sectPr'));final_section=root.find(q('body')+'/'+q('sectPr'))
 if first_section is not None and final_section is not None:
  for name in ['headerReference','footerReference']:
   if final_section.find(q(name)) is None:
    for ref in first_section.findall(q(name)):final_section.insert(0,copy.deepcopy(ref))
 # Remove forced page and section breaks introduced for the former landscape tables.
 for pr in root.xpath('//w:pPr/w:sectPr',namespaces=NS):pr.getparent().remove(pr)
 for br in root.xpath('//w:br[@w:type="page"]',namespaces=NS):br.getparent().remove(br)
 for p in root.xpath('//w:body/w:p',namespaces=NS):
  txt=''.join(p.xpath('.//w:t/text()',namespaces=NS))
  pr=p.find(q('pPr'))
  if pr is None:pr=E.SubElement(p,q('pPr'))
  for name in ['pageBreakBefore','keepNext']:
   for e in pr.findall(q(name)):pr.remove(e)
  if txt=='References':E.SubElement(pr,q('pageBreakBefore'))
  style=pr.find(q('pStyle'))
  if style is not None and (style.get(q('val'),'').startswith('Heading') or (style.get(q('val'))=='Caption' and txt.startswith('Table '))):
   E.SubElement(pr,q('keepNext'))
  else:E.SubElement(pr,q('keepNext')).set(q('val'),'0')
  if txt.startswith('Table ') or (p.getprevious() is not None and p.getprevious().tag==q('tbl')):
   spacing=pr.find(q('spacing'))
   if spacing is None:spacing=E.SubElement(pr,q('spacing'))
   spacing.set(q('before'),'100')
  if not txt and not p.xpath('.//w:drawing|.//m:oMath|.//w:bookmarkStart',namespaces={**NS,'m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}):
   # Eliminate empty spacing paragraphs; final section properties remain on the body.
   p.getparent().remove(p);continue
  if txt==OLD:
   for c in list(p):
    if c.tag!=q('pPr'):p.remove(c)
   r=E.SubElement(p,q('r'));E.SubElement(r,q('t')).text=NEW
 for t in root.xpath('//w:tbl',namespaces=NS):
  rows=t.findall(q('tr'))
  for i,row in enumerate(rows):
   rp=row.find(q('trPr'))
   if rp is None:rp=E.SubElement(row,q('trPr'))
   if i==0 and rp.find(q('tblHeader')) is None:E.SubElement(rp,q('tblHeader'))
   for pp in row.xpath('.//w:pPr',namespaces=NS):
    for e in pp.findall(q('keepNext')):pp.remove(e)
    E.SubElement(pp,q('keepNext')).set(q('val'),'0')
 for s in root.xpath('//w:sectPr',namespaces=NS):
  ty=s.find(q('type'))
  if ty is not None:ty.set(q('val'),'continuous')
 parts['word/document.xml']=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
 # Make the repository URL a real external hyperlink in the revised data statement.
 relpath='word/_rels/document.xml.rels';rels=E.fromstring(parts[relpath]);R='http://schemas.openxmlformats.org/package/2006/relationships';RID='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
 for p in root.xpath('//w:p',namespaces=NS):
  if ''.join(p.xpath('.//w:t/text()',namespaces=NS))==NEW:
   for c in list(p):
    if c.tag!=q('pPr'):p.remove(c)
   before,after=NEW.split(URL)
   r=E.SubElement(p,q('r'));E.SubElement(r,q('t')).text=before
   rid='rIdPublicRepository';E.SubElement(rels,'{'+R+'}Relationship',Id=rid,Type=RID+'/hyperlink',Target=URL,TargetMode='External')
   h=E.SubElement(p,q('hyperlink'));h.set('{'+RID+'}id',rid);r=E.SubElement(h,q('r'));rp=E.SubElement(r,q('rPr'));E.SubElement(rp,q('rStyle')).set(q('val'),'Hyperlink');E.SubElement(r,q('t')).text=URL
   r=E.SubElement(p,q('r'));E.SubElement(r,q('t')).text=after
   for tx in p.xpath('.//w:t',namespaces=NS):tx.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
 parts['word/document.xml']=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True);parts[relpath]=E.tostring(rels,xml_declaration=True,encoding='UTF-8',standalone=True)
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
  for n,b in parts.items():z.writestr(n,b)
 changes.append(path.name)
for path in OUT.rglob('*.md'):
 s=path.read_text(encoding='utf8');s=s.replace(OLD,NEW)
 path.write_text(s,encoding='utf8')
modelpath=OUT/'supporting/final_content_model.json';s=modelpath.read_text(encoding='utf8').replace(OLD,NEW);modelpath.write_text(s,encoding='utf8')
# Match the declaration and navigation text to the forthcoming public deposit.
p=OUT/'README.md';s=p.read_text(encoding='utf8');s+='\n## Public project repository\n\n'+URL+'\n\nThis edition removes forced table page breaks and repeats column headers on continued tables. It retains the thesis-derived scientific findings and limitations. The thesis document and full raw trajectories are excluded from the public deposit.\n';p.write_text(s,encoding='utf8')
print(json.dumps({'output':str(OUT),'edited_documents':changes},indent=2))
