"""Build deterministic research ZIP, extracted-file manifest and asset checksums."""
from pathlib import Path
import argparse,hashlib,shutil,zipfile
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def include(p):
 rel=p.relative_to(ROOT)
 return p.is_file() and not any(x in {'.git','.lake','.venv','__pycache__','render','dist','_build'} or x.startswith('_reproduction') for x in rel.parts) and p.suffix not in {'.aux','.out','.xdv','.pyc','.zip'} and p.name!='MANIFEST.sha256'
def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,default=ROOT/'dist');args=parser.parse_args()
 out=args.output.resolve();out.mkdir(parents=True,exist_ok=True)
 pdf=ROOT/'Memory_in_Motion_v0.1.pdf';shutil.copyfile(ROOT/'publication/main.pdf',pdf)
 files=sorted(p for p in ROOT.rglob('*') if include(p) and not p.is_relative_to(out))
 lines=[sha(p)+'  '+p.relative_to(ROOT).as_posix() for p in files]
 (ROOT/'MANIFEST.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 files.append(ROOT/'MANIFEST.sha256')
 target=out/'Memory_in_Motion_v0.1_Research.zip'
 with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for p in files:
   info=zipfile.ZipInfo('trioctagon-memory-in-motion/'+p.relative_to(ROOT).as_posix(),date_time=(2026,12,11,0,0,0))
   info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
   z.writestr(info,p.read_bytes())
 with zipfile.ZipFile(target) as z:
  assert z.testzip() is None
  for line in lines:
   h,n=line.split('  ',1);assert hashlib.sha256(z.read('trioctagon-memory-in-motion/'+n)).hexdigest()==h,n
 shutil.copyfile(pdf,out/pdf.name)
 (out/'SHA256SUMS.txt').write_text(''.join(sha(out/name)+'  '+name+'\n' for name in [pdf.name,target.name]),encoding='utf-8')
 print('Verified',len(files),'ZIP members;',target.stat().st_size,'bytes. Release assets:')
 for name in [pdf.name,target.name,'SHA256SUMS.txt']:print(name)
if __name__=='__main__':main()
