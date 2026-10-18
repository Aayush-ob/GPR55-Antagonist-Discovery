"""Validate deposited results and publication navigation using the Python standard library."""
from pathlib import Path
import csv,json,math,re,statistics,zipfile,hashlib,xml.etree.ElementTree as ET
from urllib.parse import unquote,urlsplit

ROOT=Path(__file__).resolve().parents[1]
NS={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
W='{'+NS['w']+'}'
errors=[]
def check(ok,message):
    if not ok:errors.append(message)

systems=sorted((ROOT/'data/derived').glob('*/corrected_metrics.csv'))
check(len(systems)==12,'Expected twelve corrected system datasets')
frames=0;separated=0
for path in systems:
    summary=json.loads(path.with_name('summary.json').read_text(encoding='utf8'))
    with path.open(newline='',encoding='utf8') as f:rows=[{k:float(v) for k,v in r.items()} for r in csv.DictReader(f)]
    frames+=len(rows);check(len(rows)==summary['frames'],path.parent.name+': frame count')
    check(all(all(math.isfinite(v) for v in row.values()) for row in rows),path.parent.name+': non-finite values')
    times=[r['time_ns'] for r in rows]
    check(times[0]==0 and abs(times[-1]-100)<1e-6 and all(b>a for a,b in zip(times,times[1:])),path.parent.name+': time axis')
    separated+=rows[0]['minimum_heavy_atoms_nm']>=0.6
    for name,stats in summary['metrics'].items():
        vals=[r[name] for r in rows]
        for key,value in [('mean',statistics.mean(vals)),('sd',statistics.stdev(vals)),('min',min(vals)),('max',max(vals)),('final',vals[-1])]:
            check(math.isclose(value,stats[key],rel_tol=1e-7,abs_tol=1e-8),f'{path.parent.name}: {name} {key}')
check(frames==14012,'Expected 14,012 saved frames');check(separated==6,'Expected six initially separated systems')

main=ROOT/'publication/GPR55_Manuscript_Final.docx'
with zipfile.ZipFile(main) as z:doc=ET.fromstring(z.read('word/document.xml'))
bookmarks=[e.get(W+'name') for e in doc.findall('.//w:bookmarkStart',NS)]
anchors=[e.get(W+'anchor') for e in doc.findall('.//w:hyperlink',NS) if e.get(W+'anchor')]
check(len(anchors)==112 and all(a in bookmarks for a in anchors),'Main internal hyperlink coverage')
for prefix,count in [('table_',13),('figure_',17),('ref_',46)]:
    check([b for b in bookmarks if b.startswith(prefix)]==[prefix+str(i) for i in range(1,count+1)],prefix+' sequence')
check(len(doc.findall('.//w:tbl',NS))==13,'Main table count')
check(len(doc.findall('.//m:oMath',NS))==12,'Native equation count')
check(not doc.findall('.//w:drawing',NS),'Main manuscript contains an image')
for path in (ROOT/'publication').glob('*.docx'):
    with zipfile.ZipFile(path) as z:d=ET.fromstring(z.read('word/document.xml'))
    for section in d.findall('.//w:sectPr',NS):
        size=section.find('w:pgSz',NS);check(size is not None and abs(int(size.get(W+'w'))-11906)<3 and abs(int(size.get(W+'h'))-16838)<3,path.name+': A4 portrait')
    for table in d.findall('.//w:tbl',NS):
        check(table.find('w:tr/w:trPr/w:tblHeader',NS) is not None,path.name+': missing repeated header')
    text=''.join(e.text or '' for e in d.findall('.//w:t',NS))
    check('Gemini' not in text and 'Meshram' not in text,path.name+': outdated disclosure')

links_checked=0
for path in ROOT.rglob('*.md'):
    if '.git' in path.parts or 'archive' in path.relative_to(ROOT).parts:continue
    for target in re.findall(r'\]\(([^\n)]+)\)',path.read_text(encoding='utf8')):
        target=target.strip().strip('<>')
        if target.startswith(('#','http:','https:','mailto:','data:')):continue
        raw=unquote(urlsplit(target).path)
        if not raw:continue
        links_checked+=1;check((path.parent/raw).exists(),f'{path.relative_to(ROOT)}: missing local link {target}')
for path in ROOT.rglob('*'):
    if not path.is_file() or '.git' in path.parts:continue
    check(not (re.search('thesis',path.name,re.I) and path.suffix.lower() in ['.pdf','.doc','.docx']),f'Thesis document found: {path.relative_to(ROOT)}')
    check(path.suffix.lower() not in ['.xtc','.trr','.dcd','.nc','.edr','.tpr'],f'Raw simulation file found: {path.relative_to(ROOT)}')
manifest=json.loads((ROOT/'MANIFEST.json').read_text(encoding='utf8'))
for entry in manifest:
    path=ROOT/entry['path']
    check(path.is_file(),entry['path']+': manifest file missing')
    if path.is_file():check(hashlib.sha256(path.read_bytes()).hexdigest()==entry['sha256'],entry['path']+': checksum mismatch')
print(json.dumps(dict(status='FAIL' if errors else 'PASS',systems=len(systems),frames=frames,initially_separated=separated,main_internal_links=len(anchors),local_markdown_links=links_checked,manifest_files=len(manifest),errors=errors),indent=2))
raise SystemExit(bool(errors))
