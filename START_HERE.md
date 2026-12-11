# Memory in Motion v0.1 — detailed evidence guide

**11 December 2026. Investigations 01–06 are complete and accepted at the bounded scope reported here. Version 0.1.**

Read `Memory_in_Motion_v0.1.pdf` for the consolidated paper, `INDEPENDENT_REVIEW.md` for the review of 01–05, and `research/NEW_RESULTS.md` for the detailed new arguments. The complete research is preserved. Open mathematical questions are in `FUTURE_RESEARCH.md` and remain outside this edition's completion scope.

## What survived review

All 14 original files match the supplied hash manifest. All five actual scripts passed unchanged in isolated copies, using the established torment scientific environment and an archived kernel matching the hashes recorded in probe 02. Original and new results coexist. The source ledger includes the RX defining equations, fixed-yaw projection invariant, causal-transport extension, SRG geometry and original time equations. The older native model, C1/C6, T extension and continuous RX remain distinct.

The central 05 prepared periodic-family proof survives analytical review for 0<a≤.4. It constructs an autonomous full RX orbit with minimum signed period 2T and minimum receiver-stock period T. The original finite-width Green formula, infinite-dimensional contraction bounds, reconstruction regularity and stock accounts check out. The .8 calculation remains numerical only. The independent replay reproduces the original decreasing spatial errors, reaching relative return error about 2.46e-10 at cutoff N=256.

Investigations 01–04 also survive their stated scopes: EMA retains visit order despite stationary/equal native endpoints; delayed C6 observations distinguish equal terminal fields; prepared added transport can awaken dormant order; and empty RX launches generate endogenous carrier history and receiver-path bending. Neither prescribed phase visits nor kinematic rectangles prove autonomous motion of those prescribed schedules. Global native phase equivariance needs the source's nonzero-prestage qualification.

## What is new

**A sharper obstruction for the original orbit.** In the reflection-symmetric sector, C=exp(-AZ)Ω is conserved. The 05 orbit has C=sqrt(D)e₁. Empty carrier and receiver on that same leaf force a real dark native state, so uniqueness makes the whole trajectory stationary. The old cleared-state experiment also removed 14.9549% of total stock. Its failure cannot decide whether some other empty launch recurs.

**Matching energy, D and the fixed-yaw invariant still does not match the orbit.** A different empty launch with δ≈.69086969456 matches H,D and J=-D, but has a different C. Its strictly convex effective potential confines Z to approximately [-.79632490334,0]. Returning to Z=0 would exhaust carrier stock and be an exact full-state return. The numerical roots are not rigorous interval enclosures.

**No active subcircuit empty-carrier return in this exact continuum model.** Both propagation directions require individual temporal Fourier moments to vanish at every spatial index except the actual tent zeros n=32m. The contact phases are nondegenerate. If a return occurred before T, zero-extending the continuous source to one circuit would make it T/32-periodic. A nonzero initial-source jump would then have 32 translated jumps, but there are at most two joining points: a contradiction. In the offset symmetric sector, strict convexity also rules out a return at exactly T. These are analytical proofs, not yet Lean formalizations. They exclude neither later returns nor near returns, and do not apply automatically to a finite truncation.

**Finite-dimensional conservative recurrence structure.** In real Fourier-Galerkin coordinates every diagonal Jacobian entry vanishes. Positive conserved stock bounds trajectories, so finite-dimensional volume preservation and almost-everywhere recurrence apply on energy balls. This excludes an attracting periodic orbit with an open full-dimensional basin. It does not establish recurrence for the measure-zero empty-launch class, a particular invariant leaf, or the continuum PDE.

## Stability and genuinely empty launches

The strongest supported stability verdict is **finite-dimensional numerical spectral stability evidence; nonlinear and continuum orbital stability remain unproved**. Initial apparent Floquet growth came from evolving a truncated continuum preparation that was not quite periodic in the truncated system. Re-solving each finite system's own harmonic balance removes that defect. Refined N=32,64 runs show no resolved multipliers outside the unit circle. The tight N=64 run has full return defect 3.12e-15 and maximum modulus 1+2.58e-14, with determinant/conditioning diagnostics retained. Twenty-period perturbations, including reflection breaking and invariant-preserving perturbations, stay close modulo orbit phase. This is finite-time evidence.

Genuinely zero-external launches were integrated for 60 circuits. The dark control stays stationary. Other launches show multiple endogenous frequencies and partial returns, but **no new exact periodic empty-launch orbit was established**. Best relative full-state returns are approximately .1103 for the energy/D/J-matched offset, .0689 for the original native state unloaded, .0315 for phase .2, and .2175 for phase π/2. Much of the residual distinction is in the carrier even when native and receiver states look close. Frequency peaks emerge from the coupled transfer function; they do not certify exact locking or a universal 2:1 period relation. Asymmetric paths have area, but no certified closed autonomous loop is claimed.

## What Lean actually certifies

Lean 4.37.0-rc2 and a compatible pinned Mathlib revision are installed. **34 theorems across seven modules build**, with an axiom audit reporting only standard Lean/Mathlib foundations. There are no project axioms, `sorry`, `admit`, or `native_decide` calls in the certified sources.

Checked statements cover EMA closed forms and signed order, cross-product and fixed-yaw algebra, stock/bilinear/projection rate identities, two boost-integral derivatives, curvature positivity, rational multiplier/contraction arithmetic, an abstract unique-fixed-point theorem, and finite Fourier algebra. `FORMAL_PROOF_STATUS.md` and `SOURCE_AND_CLAIM_INDEX.json` give exact names and assumptions. The concrete Wiener/PDE bridge and new no-return proof remain analytical. The complete periodic orbit is not labeled Lean-verified.

## Relationship to the time mathematics

The archived native clock, staged decay and retained EMA are different constructions. Count inference becomes ill-conditioned near EMA saturation. The older scalar recursive-time laws explicitly couple a phase to a scalar state; no conjugacy to RX has been derived. A known orbit gives phase modulo its period, not an unlimited elapsed-time counter. Receiver area records order but is not monotone. Physical spacetime, proper time, consciousness and physical energy remain outside the established claims.

## Bundle map

| Path | Purpose |
|---|---|
| `Memory_in_Motion_v0.1.pdf`, `publication/main.tex` | Consolidated paper and editable mathematical source |
| `INDEPENDENT_REVIEW.md` | Claim/proof review and corrections for 01–05 |
| `research/NEW_RESULTS.md` | Full new analytical derivations, qualifications and numerical scope |
| `lean/` | Pinned buildable project; `Audit.lean` prints theorem axioms |
| `FORMAL_PROOF_STATUS.md` | Exact formal statement/assumption catalog and remaining gaps |
| `SOURCE_AND_CLAIM_INDEX.json` | Compact source, claim, status and reproduction map |
| `evidence/` | Raw runs, states, matrices, logs, convergence, failures and plots |
| `inputs/` | Read-only original inputs and selected primary sources |
| `REPRODUCE.md` | Exact commands, dependencies and expected outcomes |
| `FUTURE_RESEARCH.md` | Concise unresolved and promising directions |
| `MANIFEST.sha256` | Extracted public-file integrity manifest, excluding dependency caches |

The portable archive omits downloaded Lean/Mathlib caches, Python environments and Git metadata; the original complete private workspace remains preserved. Selected sources are included with their hashes and portable provenance. Public-copy changes, licensing and private-path removal are recorded in `PUBLIC_COPY_LEDGER.json` and `REDISTRIBUTION.md`. This publication introduces no application integration or repair work.
