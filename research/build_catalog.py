from pathlib import Path
import json,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
mapping={
 'EMA':('01-EMA;02-ORDER','Affine recurrence with real scalar retention/innovation; theorems specify positivity/nonzero hypotheses where needed.'),
 'Geometry':('04-GEOMETRY','Explicit three-real-coordinate definitions; no PDE or receiver dynamics assumed.'),
 'Exchange':('RX-INVARIANTS','Algebraic instantaneous rates in the declared real cross-product model. Does not formalize solution existence or integration in time.'),
 'InvariantSector':('06-I','Local HasDerivAt hypotheses are precisely the boost ODE and receiver derivative; global constancy requires the analytical calculus link. Other lemmas are explicit scalar arithmetic.'),
 'PeriodicBounds':('05-EXISTENCE','Kernel-checked rational arithmetic conditional on the analytical estimates supplying those constants. Tent lemma checks antiderivative values, not an integral theorem.'),
 'PeriodicExistence':('05-EXISTENCE','Complete nonempty metric space; an actual self-map with ContractingWith q. Does not define the concrete RX Wiener space or prove its analytic bounds.'),
 'History':('06-R1;06-R2','Nonzero profile coefficient/determinant for algebraic cancellation; periodicity with nonzero period for observer noninjectivity. No Fourier completeness theorem is asserted.')}
theorems=[];sections=[]
for module,(claims,scope) in mapping.items():
    file=ROOT/'lean/MemoryInMotion'/f'{module}.lean';txt=file.read_text(encoding='utf-8')
    prefix='MemoryInMotion.V3.' if module=='Geometry' else f'MemoryInMotion.{module}.'
    sections.append(f'## {module}\n\n{scope}\n')
    for match in re.finditer(r'^theorem (\w+)(.*?)(?= := by)',txt,re.M|re.S):
        # Match starts at an actual theorem; statement ends at its proof separator.
        name=prefix+match.group(1);statement='theorem '+match.group(1)+match.group(2)
        line=txt[:match.start()].count('\n')+1
        ids=claims.split(';')
        if match.group(1)=='periodic_observer_not_injective':ids=['06-CLOCK']
        if match.group(1) in {'echo_sign_reversal','stock_second_harmonic_margin'}:ids=['05-PERIODS']
        if match.group(1) in {'energy_gap_norm','exact_decimal_stock_gap'}:ids=['05-NEGATIVE']
        row=dict(theorem=name,file=str(file.relative_to(ROOT)).replace('\\','/'),line=line,claim_ids=ids,status='LEAN_CHECKED',statement=statement,scope=scope)
        theorems.append(row);sections.append(f'### `{name}`\n\nSource: `{row["file"]}:{line}`.\n\n```lean\n{statement}\n```\n')
claims=[
 ('RX-INVARIANTS','Conserved RX stock, native bilinear invariant and fixed-yaw projection invariant','ANALYTIC_REVIEWED','inputs/sources/RX_PROOF.md;inputs/sources/RECOVERABLE_TRANSFER_AND_PROJECTION_CAPACITY__projection.tex','research/NEW_RESULTS.md','evidence/solver_checks.json'),
 ('01-EMA','Stationary regular native family and EMA count/order identities','ANALYTIC_REVIEWED','inputs/sources/character_runtime/kernel_physics/dynamics.py;inputs/sources/character_runtime/kernel_physics/z_manifold.py','INDEPENDENT_REVIEW.md','evidence/replays/probe01_conda.stdout'),
 ('02-ORDER','Equal native endpoints and finite binary-word injectivity','ANALYTIC_REVIEWED','inputs/memory_motion_02_research_note.md','INDEPENDENT_REVIEW.md','evidence/replays/probe02_conda.stdout'),
 ('02-C1C6','Zero terminal carrier and strict delayed contrast','ANALYTIC_REVIEWED','inputs/sources/EXTERIOR_OBSERVATION_20261018__primary_REPORT.md','INDEPENDENT_REVIEW.md','evidence/replays/probe02_conda.stdout'),
 ('02-QUANTUM','Conditional reference-destination information 0,1,2 bits','ANALYTIC_REVIEWED','inputs/sources/QK22.md','INDEPENDENT_REVIEW.md','evidence/replays/probe02_conda.stdout'),
 ('03-T','Dormant loaded transport and chronological moment','ANALYTIC_REVIEWED','inputs/sources/T_PROOF.md','INDEPENDENT_REVIEW.md','evidence/replays/probe03_conda.stdout'),
 ('04-ECHO','Endogenous early source contribution repeats under carrier translation','ANALYTIC_REVIEWED','inputs/sources/SHARED_CARRIER_20261018__primary_REPORT.md','INDEPENDENT_REVIEW.md','evidence/replays/probe04_conda.stdout'),
 ('04-GEOMETRY','Noncommuting receiver transport and autonomous t^6 area','ANALYTIC_REVIEWED','inputs/memory_motion_04_research_note.md','INDEPENDENT_REVIEW.md','evidence/replays/probe04_conda.stdout'),
 ('05-EXISTENCE','Prepared continuum periodic family for 0<a<=.4','ANALYTIC_REVIEWED','inputs/memory_motion_05_research_note.md','INDEPENDENT_REVIEW.md','evidence/replays/memory_motion_probe_05_results.json'),
 ('05-PERIODS','Minimum complete signed period 2T and receiver-stock period T','ANALYTIC_REVIEWED','inputs/memory_motion_05_research_note.md','INDEPENDENT_REVIEW.md','evidence/replays/memory_motion_probe_05_results.json'),
 ('05-NEGATIVE','Unloaded comparison rules out recurrence for every empty launch','REFUTED_INTERPRETATION','inputs/memory_motion_probe_05_results.json','research/NEW_RESULTS.md','evidence/derived_constants.json'),
 ('06-I','Symmetric C integral, offset potential and same-leaf obstruction','ANALYTIC_REVIEWED','inputs/sources/RX_PROOF.md;inputs/sources/RECOVERABLE_TRANSFER_AND_PROJECTION_CAPACITY__projection.tex','research/NEW_RESULTS.md','evidence/derived_constants.json'),
 ('06-R1','No active empty-carrier return for 0<P<T in exact continuum model','ANALYTIC_REVIEWED','inputs/sources/SHARED_CARRIER_20261018__primary_REPORT.md','research/NEW_RESULTS.md',''),
 ('06-R2','No empty-carrier return at T in offset symmetric sector','ANALYTIC_REVIEWED','inputs/memory_motion_05_research_note.md','research/NEW_RESULTS.md',''),
 ('06-VOLUME','Real Galerkin divergence zero and full-space measure recurrence','ANALYTIC_REVIEWED','research/rx_experiments.py','research/NEW_RESULTS.md','evidence/solver_checks.json'),
 ('06-FLOQUET','No resolved unstable finite-branch multipliers in stated runs','NUMERICAL_EVIDENCE','research/rx_experiments.py','research/NEW_RESULTS.md','evidence/floquet_N64_a0.4_tol2e-12_finiteTrue.json'),
 ('06-NONLINEAR','20-period invariant-labeled perturbations stay near the orbit','NUMERICAL_EVIDENCE','research/rx_experiments.py','research/NEW_RESULTS.md','evidence/nonlinear_perturbations.json'),
 ('06-EMPTY','Partial returns and multiple frequencies from true empty launch','NUMERICAL_EVIDENCE','research/rx_experiments.py','research/NEW_RESULTS.md','evidence/launch_matched_offset_N64_60T.json'),
 ('06-PDE-STABILITY','Continuum nonlinear orbital stability','UNRESOLVED','','FUTURE_RESEARCH.md',''),
 ('06-EMPTY-PERIODIC','Exact nonstationary empty-launch orbit after T','UNRESOLVED','','FUTURE_RESEARCH.md',''),
 ('06-CLOCK','No global injective clock from a periodic state/observer','ANALYTIC_REVIEWED','inputs/sources/Continuous_time.txt;inputs/sources/Time_induced_symmetry.txt','research/NEW_RESULTS.md','evidence/derived_constants.json'),
 ('PHYSICAL','Identification with physical proper time or physical energy','PHYSICAL_HYPOTHESIS','','publication/main.tex','')]
records=[dict(id=i,claim=c,status=s,sources=src.split(';') if src else [],review=review,evidence=ev or None,formal_components=[t['theorem'] for t in theorems if i in t['claim_ids']]) for i,c,s,src,review,ev in claims]
assert {c for t in theorems for c in t['claim_ids']} <= {r['id'] for r in records}
out=dict(date='2026-12-11',status_vocabulary=['LEAN_CHECKED','ANALYTIC_REVIEWED','NUMERICAL_EVIDENCE','UNRESOLVED','REFUTED_INTERPRETATION','PHYSICAL_HYPOTHESIS'],scientific_claims=records,formal_theorems=theorems,source_provenance='evidence/source_provenance.json',reproduction='REPRODUCE.md')
(ROOT/'SOURCE_AND_CLAIM_INDEX.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf-8')
head='''# Formal proof status

Accepted project: **34 theorems, seven modules**, Lean 4.37.0-rc2, pinned Mathlib revision `0c200c9b54fe785fbaeea52be8f47c60245788bc`. Run `lake build` then `lake env lean Audit.lean`. The initial accepted build and axiom output are in `evidence/lean_build.log` and `evidence/lean_axioms.log`; the successful final verification is retained as `evidence/lean_final_build.log` and `evidence/lean_final_axioms.log`.

All audited results use only standard `propext`, `Classical.choice`, `Quot.sound` where required. No custom project axiom, `sorry`, `admit`, `native_decide` or externally trusted Python result appears in the certified build. Earlier failed build logs are preserved. Mathlib's optional style linter set is disabled; the compiler and kernel proof checking are not disabled.

**Not formalized:** the full RX global PDE flow; matrix-exponential invariant as a global flow statement; concrete Wiener Banach space, analytic multiplier/trigonometric/Taylor estimates and carrier reconstruction; exact continuum periodic solution and minimum periods as one connected theorem; Fourier completeness and the new no-subcircuit-return argument; finite-word EMA injectivity; volume preservation/recurrence, Floquet stability or physical claims. The abstract contraction theorem takes a genuine contracting self-map hypothesis, not the desired fixed point. Its concrete application is analytical. Rational arithmetic certificates do not themselves prove the analytic hypotheses that supply those numbers.

The exact theorem statements below are extracted from accepted source and include every explicit hypothesis. `V3` is the three-real-coordinate structure defined in Geometry; its `dot`, `cross` and `sub` have exposed component definitions. Scope notes prevent algebraic statements from being mistaken for PDE theorems.

'''
assert len(theorems)==34,len(theorems)
(ROOT/'FORMAL_PROOF_STATUS.md').write_text(head+'\n'.join(sections),encoding='utf-8')
print('Cataloged',len(theorems),'Lean theorems and',len(records),'scientific claims')
