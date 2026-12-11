"""Replay the five accepted probes using only bundled source and Python packages.

Results go to an ignored local directory; delivered evidence is never overwritten.
"""
from pathlib import Path
import argparse,hashlib,json,os,shutil,subprocess,sys,time,zipfile
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--output',type=Path,default=ROOT/'_reproduction')
 args=parser.parse_args();out=args.output.resolve();out.mkdir(parents=True,exist_ok=True)
 env=os.environ.copy();env.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1',PYTHONNOUSERSITE='1',PYTHONPATH=str(ROOT/'inputs/sources/character_runtime'))
 archive=out/'kernel_for_probe02.zip'
 with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
  for p in sorted((ROOT/'inputs/sources/character_runtime/kernel_physics').glob('*.py')):
   z.write(p,'character_runtime/kernel_physics/'+p.name)
 rows=[]
 for n in range(1,6):
  name=f'memory_motion_probe_{n:02d}.py';source=ROOT/'inputs'/name;target=out/name
  shutil.copyfile(source,target)
  cmd=[sys.executable,'-B',str(target)]+([str(archive)] if n==2 else [])
  start=time.monotonic()
  with (out/f'probe{n:02d}.stdout').open('w',encoding='utf-8') as stdout,(out/f'probe{n:02d}.stderr').open('w',encoding='utf-8') as stderr:
   proc=subprocess.run(cmd,cwd=out,env=env,stdout=stdout,stderr=stderr)
  row=dict(probe=n,command=['python','-B',name]+(['kernel_for_probe02.zip'] if n==2 else []),exit_code=proc.returncode,elapsed_seconds=time.monotonic()-start,source_sha256=sha(source),stdout_sha256=sha(out/f'probe{n:02d}.stdout'),stderr_sha256=sha(out/f'probe{n:02d}.stderr'))
  rows.append(row);print(json.dumps(row),flush=True)
  (out/'replay_runs.json').write_text(json.dumps(rows,indent=2))
  if proc.returncode:raise SystemExit(proc.returncode)
 import numpy,scipy,sympy,matplotlib,threadpoolctl
 (out/'environment.json').write_text(json.dumps(dict(python=sys.version,numpy=numpy.__version__,scipy=scipy.__version__,sympy=sympy.__version__,matplotlib=matplotlib.__version__,threadpoolctl=threadpoolctl.__version__,bundled_kernel=True,application_installation_required=False),indent=2))
 print('All five original probes passed using bundled kernel source.')
if __name__=='__main__':main()
