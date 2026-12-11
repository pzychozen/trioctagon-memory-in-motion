# Memory in Motion v0.1

**Autonomous history, observable periods, and obstructions to empty-carrier recurrence.** By Hilmir Frímann Halldórsson, with mathematical and computational preparation using GPT and Codex. This release consolidates investigations 01–06 at their accepted scope; it does not claim external peer review or an experimentally validated physical theory.

[Read the paper](Memory_in_Motion_v0.1.pdf) · [Reproduce the results](REPRODUCE.md) · [Exact Lean proof catalogue](FORMAL_PROOF_STATUS.md) · [Future questions](FUTURE_RESEARCH.md)

## Central discoveries

- Retained observations distinguish histories even when native states or present carrier fields agree. Autonomous reciprocal chiral exchange (RX) lets that retained carrier history influence subsequent motion.
- A prepared nonlinear autonomous RX family has minimum signed period **2T** and minimum receiver-stock period **T**, for the analytically proved amplitude range **0 < a ≤ 0.4**.
- The symmetric invariant **C = exp(−AZ)Ω** explains why clearing the external stores cannot recreate that same orbit. The original clearing experiment also removed about **14.95%** of conserved stock.
- In the exact finite-tent continuum model, an active empty launch cannot return to an empty carrier before **T**. The endpoint **T** is also excluded in the offset symmetric sector. Later returns remain open.
- Finite-dimensional numerical stability and partial recurrence are documented with their limitations. No continuum stability theorem or new exact periodic empty-launch orbit is asserted.

![Prepared autonomous orbit over two carrier periods](publication/figures/prepared_autonomous_orbit.png)

The figure plots the existing investigation-05 samples: signed native chirality and the native, carrier, receiver and total trial stocks. It introduces no new simulation or physical energy interpretation.

## Evidence levels

**34 Lean-checked theorems** cover selected algebra, invariant derivatives, rational bounds and an abstract contraction theorem. Larger PDE existence and recurrence arguments are **analytical proofs**, with explicit formal gaps. Solver trajectories and spectra are **numerical evidence**. Identification with physical proper time or energy is a **physical hypothesis**, not an established result. See the [claim index](SOURCE_AND_CLAIM_INDEX.json) and [independent review](INDEPENDENT_REVIEW.md).

## Quick reproduction

Use Python 3.11 in a fresh virtual environment; no installed TORMENT, Nornweave or Quantum Lab application is needed.

```text
python -m venv .venv
# Windows: .venv\Scripts\activate
# POSIX:   source .venv/bin/activate
python -m pip install -r requirements-science.txt
python tools/verify_package.py
python tools/replay_originals.py
python tools/plot_prepared_orbit.py
```

The replay uses the included, byte-matched kernel sources and writes to `_reproduction/`. For the pinned Lean 4.37.0-rc2 / Mathlib project:

```text
cd lean
lake exe cache get
lake build
lake env lean Audit.lean
```

[REPRODUCE.md](REPRODUCE.md) gives the new-calculation commands, numerical caveats and PDF build. The research ZIP includes the complete Lean source and dependency pins; downloaded dependencies are not duplicated.

## Contents and reuse

`inputs/` retains the original notes, probes, results and primary sources. `research/` contains the new analytical derivations and calculations; `evidence/` contains numerical arrays, monodromy matrices, replays and accepted/failed diagnostic logs. `publication/` contains editable TeX and figures. The complete [formal catalogue](FORMAL_PROOF_STATUS.md), [source provenance](evidence/source_provenance.json), [public-copy ledger](PUBLIC_COPY_LEDGER.json), and [redistribution record](REDISTRIBUTION.md) preserve the evidence trail.

Original research documents and data: **CC BY 4.0**. Original software: **Apache-2.0**. The included TriOctagon kernel retains its inherited Apache-2.0 license. See [LICENSE_SCOPE.md](LICENSE_SCOPE.md) and [NOTICE](NOTICE); upstream papers are not assumed Apache-licensed merely because their repository is public.

The `v0.1` GitHub release carries `Memory_in_Motion_v0.1.pdf`, `Memory_in_Motion_v0.1_Research.zip`, and `SHA256SUMS.txt`. Extracted research files are versioned in Git; the research ZIP is a release asset, not a tracked repository file.
