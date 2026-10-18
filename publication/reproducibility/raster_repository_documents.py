from pathlib import Path
import importlib.util,os,shutil,json
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'work/build_final_package.py').exists());QA=ROOT/'work/repository_revision/word_render'
import tempfile
tempfile.tempdir=str(ROOT/'work/repository_revision/render_temp')
Path(tempfile.tempdir).mkdir(exist_ok=True)
os.environ['TEMP']=os.environ['TMP']=tempfile.tempdir
POPPLER=Path(r'C:\Users\ayush\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\poppler\Library\bin')
os.environ['PATH']=str(POPPLER)+os.pathsep+os.environ.get('PATH','')
path=Path(r'C:\Users\ayush\.codex\plugins\cache\openai-primary-runtime\documents\26.1015.12040\skills\documents\render_docx.py')
spec=importlib.util.spec_from_file_location('packaged_docx_renderer',path);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
def convert(doc_path,user_profile,convert_tmp_dir,stem,verbose):
 source=QA/(stem+'.pdf');assert source.exists(),source
 target=Path(convert_tmp_dir)/(stem+'.pdf');shutil.copy2(source,target)
 return str(target),'Converted using a new hidden Microsoft Word COM instance; bundled LibreOffice unavailable on this Windows runtime'
mod.convert_to_pdf=convert
results=[]
for doc in sorted((ROOT/'outputs/GPR55_Publication_Package_Repository').glob('*.docx')):
 dest=QA/doc.stem
 pages=mod.rasterize(str(doc),str(dest),130,False,False)
 results.append(dict(name=doc.name,pages=len(pages),images=list(pages)))
 print(doc.name,len(pages),flush=True)
(QA/'raster_results.json').write_text(json.dumps(results,indent=2))


