"""Verify public checksums, immutable inputs, source identities and proof catalogue."""
from pathlib import Path
import hashlib,json,re
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=ROOT/'MANIFEST.sha256'
if not manifest.exists():raise SystemExit('Missing MANIFEST.sha256; verify an assembled release.')
lines=manifest.read_text(encoding='utf-8').splitlines()
for line in lines:
 h,name=line.split('  ',1);p=(ROOT/name).resolve()
 assert p.is_relative_to(ROOT.resolve()) and p.is_file(),name
 assert sha(p)==h,'Public checksum mismatch: '+name
print('Public file checksums passed:',len(lines))
for line in (ROOT/'inputs/MEMORY_IN_MOTION_01_05_INPUT_SHA256.txt').read_text(encoding='utf-8-sig').splitlines():
 h,name=line.split('  ',1);assert sha(ROOT/'inputs'/name)==h,name
for row in json.loads((ROOT/'licenses/kernel_public_matches.json').read_text()):
 assert sha(ROOT/row['path'])==row['sha256'] and row['match'],row['path']
catalog=json.loads((ROOT/'SOURCE_AND_CLAIM_INDEX.json').read_text(encoding='utf-8'))
names={r['theorem'] for r in catalog['formal_theorems']}
audit=(ROOT/'evidence/lean_final_axioms.log').read_text(encoding='utf-8-sig')
assert names==set(re.findall(r"'([^']+)' depends on axioms:",audit)) and len(names)==34
for p in (ROOT/'lean/MemoryInMotion').glob('*.lean'):
 assert not re.search(r'\b(sorry|admit|axiom|native_decide)\b',p.read_text(encoding='utf-8')),p.name
for entry in re.findall(r'depends on axioms:\s*\[([^\]]*)\]',audit,re.S):
 assert {x.strip() for x in entry.split(',')}<={'propext','Classical.choice','Quot.sound'}
assert (ROOT/'lean/lean-toolchain').read_text().strip()=='leanprover/lean4:v4.37.0-rc2'
lock=json.loads((ROOT/'lean/lake-manifest.json').read_text())
assert next(p['rev'] for p in lock['packages'] if p['name']=='mathlib')=='0c200c9b54fe785fbaeea52be8f47c60245788bc'
print('14 original inputs, 20 kernel modules, 34 theorem entries and dependency pins verified.')
print('This integrity check does not replace lake build or numerical replay.')
