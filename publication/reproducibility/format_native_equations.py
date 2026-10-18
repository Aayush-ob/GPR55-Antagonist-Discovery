from pathlib import Path
from copy import deepcopy
import json,zipfile,shutil,re
from lxml import etree as E
BASE=Path(__file__).resolve().parents[1]
OUT=BASE/'outputs/GPR55_Publication_Package_Proofread'
NS={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
W='{'+NS['w']+'}';M='{'+NS['m']+'}'
def node(tag,*children,**attrs):
 e=E.Element(M+tag)
 for k,v in attrs.items():e.set(M+k,str(v))
 for c in children:e.append(deepcopy(c))
 return e
def run(s,plain=False,bold=False):
 r=node('r')
 if plain or bold:r.append(node('rPr',node('sty',val='p' if plain else 'bi')))
 props=E.SubElement(r,W+'rPr');f=E.SubElement(props,W+'rFonts');f.set(W+'ascii','Cambria Math');f.set(W+'hAnsi','Cambria Math')
 t=node('t');t.text=s;t.set('{http://www.w3.org/XML/1998/namespace}space','preserve');r.append(t);return r
def part(tag,items):return node(tag,*(items if isinstance(items,list) else [items]))
def sub(base,index,roman=False):return node('sSub',part('e',base),part('sub',run(index,roman)))
def sup(base,power):return node('sSup',part('e',base),part('sup',run(power)))
def frac(top,bottom):return node('f',part('num',top),part('den',bottom))
def delim(items,left='(',right=')'):return node('d',node('dPr',node('begChr',val=left),node('endChr',val=right)),part('e',items))
def sqrt(items):return node('rad',node('radPr',node('degHide',val='1')),node('deg'),part('e',items))
def delta_r(index):return sub([run('Δ'),run('r',bold=True)],index)
def mean(items):return delim(items,'⟨','⟩')
def norm2(index):return mean(sup(delim(delta_r(index),'|','|'),'2'))
def Eorb(label):return sub(run('E'),label,True)
def lnpop():return [run('−RT '),run('ln',True),delim(frac(run('n'),sub(run('n'),'max',True)))]
SPECS=[
 ('Cij = ⟨Δri·Δrj⟩/[⟨|Δri|²⟩⟨|Δrj|²⟩]½',lambda:[sub(run('C'),'ij'),run(' = '),frac(mean([delta_r('i'),run('·'),delta_r('j')]),sqrt([norm2('i'),norm2('j')]))],r'C_{ij}=\frac{\langle\Delta\mathbf{r}_i\cdot\Delta\mathbf{r}_j\rangle}{\sqrt{\langle|\Delta\mathbf{r}_i|^2\rangle\langle|\Delta\mathbf{r}_j|^2\rangle}}'),
 ('F = −RT ln(n/nmax)',lambda:[run('F = '),*lnpop()],r'F=-RT\ln\left(\frac{n}{n_{\mathrm{max}}}\right)'),
 ('−RT ln(n/nmax)',lnpop,r'-RT\ln\left(\frac{n}{n_{\mathrm{max}}}\right)'),
 ('gap = ELUMO − EHOMO',lambda:[run('gap',True),run(' = '),Eorb('LUMO'),run(' − '),Eorb('HOMO')],r'\mathrm{gap}=E_{\mathrm{LUMO}}-E_{\mathrm{HOMO}}'),
 ('η = gap/2',lambda:[run('η = '),frac(run('gap',True),run('2'))],r'\eta=\frac{\mathrm{gap}}{2}'),
 ('σ = 1/(2η)',lambda:[run('σ = '),frac(run('1'),run('2η'))],r'\sigma=\frac{1}{2\eta}'),
 ('ω = [(EHOMO + ELUMO)/2]²/(2η)',lambda:[run('ω = '),frac(sup(delim(frac([Eorb('HOMO'),run(' + '),Eorb('LUMO')],run('2')),'[',']'),'2'),run('2η'))],r'\omega=\frac{\left[\frac{E_{\mathrm{HOMO}}+E_{\mathrm{LUMO}}}{2}\right]^2}{2\eta}'),
 ('Gap=L−H',lambda:[run('Gap',True),run(' = L − H')],r'\mathrm{Gap}=L-H'),
 ('hardness=gap/2',lambda:[run('hardness',True),run(' = '),frac(run('gap',True),run('2'))],r'\mathrm{hardness}=\frac{\mathrm{gap}}{2}'),
 ('softness=1/(2×hardness)',lambda:[run('softness',True),run(' = '),frac(run('1'),[run('2×'),run('hardness',True)])],r'\mathrm{softness}=\frac{1}{2\times\mathrm{hardness}}'),
 ('electrophilicity=[(H+L)/2]²/(2×hardness)',lambda:[run('electrophilicity',True),run(' = '),frac(sup(delim(frac(run('H+L'),run('2')),'[',']'),'2'),[run('2×'),run('hardness',True)])],r'\mathrm{electrophilicity}=\frac{\left[\frac{H+L}{2}\right]^2}{2\times\mathrm{hardness}}'),
]
def without_plain_formulas(s):
 for source,_,_ in SPECS:s=s.replace(source,'')
 return s
def replace_inline(p,source,build):
 text=''.join(t.text or '' for t in p.iter(W+'t'))
 if source not in text:return False
 start=text.index(source);end=start+len(source);offset=0;chosen=[]
 for t in p.iter(W+'t'):
  value=t.text or '';left=offset;right=offset+len(value);offset=right
  if right>start and left<end:chosen.append((t,left,right,value))
 first=chosen[0][0].getparent();assert first.tag==W+'r'
 parent=first.getparent();assert parent==p, 'Formula unexpectedly inside a link or field'
 before=deepcopy(first);after=deepcopy(chosen[-1][0].getparent())
 for t in list(before.iter(W+'t')):t.text=''
 before.find(W+'t').text=chosen[0][3][:max(0,start-chosen[0][1])]
 for t in list(after.iter(W+'t')):t.text=''
 after.find(W+'t').text=chosen[-1][3][end-chosen[-1][1]:]
 index=parent.index(first);roots=[]
 for t,_,_,_ in chosen:
  r=t.getparent()
  if r not in roots:roots.append(r)
 for r in roots:parent.remove(r)
 math=node('oMath',*build())
 for j,e in enumerate([before,math,after]):parent.insert(index+j,e)
 for t in [before.find(W+'t'),after.find(W+'t')]:t.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
 return True
def subscript_header(p):
 # Retain editable header text while applying typographic variable subscripts.
 mapping={'ΔEvdW':('ΔE','vdW'),'ΔEelec':('ΔE','elec'),'ΔGGB':('ΔG','GB'),'ΔGnp':('ΔG','np'),'ΔGbind':('ΔG','bind')}
 for r in list(p):
  if r.tag!=W+'r':continue
  t=r.find(W+'t')
  if t is None:continue
  for label,(base,index) in mapping.items():
   if label not in (t.text or ''):continue
   left,right=t.text.split(label,1);pos=p.index(r);p.remove(r)
   for value,subscript in [(left+base,False),(index,True),(right,False)]:
    if not value:continue
    clone=deepcopy(r);clone.find(W+'t').text=value;clone.find(W+'t').set('{http://www.w3.org/XML/1998/namespace}space','preserve')
    if subscript:
     pr=clone.find(W+'rPr')
     if pr is None:pr=E.Element(W+'rPr');clone.insert(0,pr)
     va=E.SubElement(pr,W+'vertAlign');va.set(W+'val','subscript')
    p.insert(pos,clone);pos+=1
   break
def main():
 backup=BASE/'work/before_native_equations';backup.mkdir(exist_ok=True)
 report=[]
 for path in OUT.glob('*.docx'):
  if not (backup/path.name).exists():shutil.copy2(path,backup/path.name)
  with zipfile.ZipFile(path) as z:data={n:z.read(n) for n in z.namelist()}
  root=E.fromstring(data['word/document.xml']);counts={}
  for p in root.xpath('//w:p',namespaces=NS):
   for source,build,latex in SPECS:
    if replace_inline(p,source,build):counts[source]=counts.get(source,0)+1
   if p.xpath('ancestor::w:tc',namespaces=NS):subscript_header(p)
  # A displayed correlation equation matches the existing endpoint-energy equation.
  for math in list(root.xpath('//m:oMath',namespaces=NS)):
   text=''.join(math.itertext())
   if math.xpath('./m:box',namespaces=NS):continue
   is_correlation=bool(math.xpath('./m:sSub[m:e/m:r/m:t="C"]',namespaces=NS))
   children=list(math)
   for c in children:math.remove(c)
   math.append(node('box',node('boxPr',node('noBreak',val='1')),part('e',children)))
   if is_correlation:
    paragraph=math.getparent();parent=paragraph.getparent();pos=parent.index(paragraph)
    following=E.Element(W+'p');props=paragraph.find(W+'pPr')
    if props is not None:following.append(deepcopy(props))
    tail=list(paragraph)[paragraph.index(math)+1:]
    for c in tail:paragraph.remove(c);following.append(c)
    paragraph.remove(math)
    display=E.Element(W+'p');pr=E.SubElement(display,W+'pPr');jc=E.SubElement(pr,W+'jc');jc.set(W+'val','center')
    spacing=E.SubElement(pr,W+'spacing');spacing.set(W+'before','100');spacing.set(W+'after','100')
    display.append(node('oMathPara',node('oMathParaPr',node('jc',val='center')),math))
    # Keep the sentence-ending full stop beside the displayed equation.
    first=next(iter(following.iter(W+'t')),None)
    if first is not None and (first.text or '').startswith('.'):
     first.text=first.text[1:];r=E.SubElement(display,W+'r');t=E.SubElement(r,W+'t');t.text='.'
    parent.insert(pos+1,display);parent.insert(pos+2,following)
  if counts or path.name=='GPR55_Manuscript_Final.docx':
   data['word/document.xml']=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
   temp=path.with_suffix('.formula.docx')
   with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED) as z:
    for n,b in data.items():z.writestr(n,b)
   temp.replace(path)
  # Prose and existing math are preserved; each conversion accounts for its removed plain text.
  with zipfile.ZipFile(backup/path.name) as z:old=E.fromstring(z.read('word/document.xml'))
  oldprose=''.join(t.text or '' for t in old.iter(W+'t'))
  newprose=''.join(t.text or '' for t in root.iter(W+'t'))
  assert without_plain_formulas(oldprose)==newprose,path.name+' prose changed'
  report.append(dict(file=path.name,conversions=counts,native_equations=len(root.xpath('//m:oMath',namespaces=NS)),prose_preserved=True))
 for path in OUT.glob('*.md'):
  s=path.read_text(encoding='utf8')
  for source,_,latex in SPECS:s=s.replace(source,'$'+latex+'$')
  path.write_text(s,encoding='utf8')
 (OUT/'supporting/NATIVE_EQUATION_QA.json').write_text(json.dumps(dict(status='PASS',documents=report),ensure_ascii=False,indent=2),encoding='utf8')
 print(json.dumps(report,ensure_ascii=True,indent=2))
if __name__=='__main__':main()
