# Reproduce Memory in Motion v0.1

The repository and research ZIP are self-contained research sources. No installed TORMENT, Nornweave or Quantum Lab application, private archive, private account or original machine path is required. A network connection is needed only for public Python and Lean dependencies.

## Python and original probes

The accepted numerical environment is Python 3.11.15, NumPy 2.4.4, SciPy 1.17.1, SymPy 1.14.0, Matplotlib 3.10.9 and threadpoolctl 3.6.0. Use Python 3.11 and the pinned `requirements-science.txt`.

```text
python -m venv .venv
# Windows: .venv\Scripts\activate
# POSIX:   source .venv/bin/activate
python -m pip install -r requirements-science.txt
python tools/verify_package.py
python tools/replay_originals.py
```

The five original scripts are copied byte-for-byte to `_reproduction/` and executed there. The helper sets numerical thread counts to one, disables user-site imports/bytecode writes, and supplies only the bundled kernel source to probes 01 and 02. Probe 02's temporary ZIP is created from those files; no application snapshot is needed. Delivered evidence remains untouched. Use `--output DIRECTORY` for another replay directory.

Expected: all five probes exit zero. Probe 05's relative full-return error decreases from about 2.10e-7 at N=64 to 2.46e-10 at N=256. Its tight replay conserves total stock to about 4e-15. Probe 04's smallest-time holonomy ratios are sensitive to binary64 cancellation; `evidence/reproduction_comparison.json` documents the discrepancy. Exact last digits, step counts and neutral eigenvalues are not portable precision guarantees.

## Investigation 06 calculations

These scripts write into `evidence/`; use a disposable extraction. Set `OPENBLAS_NUM_THREADS=1` and `OMP_NUM_THREADS=1` before starting Python (PowerShell: `$env:OPENBLAS_NUM_THREADS='1'`; POSIX: `export OPENBLAS_NUM_THREADS=1`).

```text
python -B research/rx_experiments.py basic
python -B research/rx_experiments.py floquet_finite 32 0.4
python -B research/rx_experiments.py floquet_finite 64 0.4
python -B research/rx_experiments.py floquet_finite 64 0.4 2e-12
python -B research/rx_experiments.py floquet_finite 64 0.05
python -B research/rx_experiments.py nonlinear
```

For empty launches, run `python -B research/rx_experiments.py launch NAME N 60`, with NAME one of `matched_offset`, `old_unloaded`, `phase_0.2`, or `phase_1.5707963267948966`, at N=32 and N=64. The dark control is `launch dark 32 2`. The tighter matched case is `launch matched_offset 64 60 2e-12`. Launch filenames depend on family/N/horizon: copy aside a default-tolerance result before rerunning the same case. The delivered default matched N64 result is retained with suffix `_tol2e-10`.

The preliminary `floquet` mode without `_finite` uses a truncated continuum base that is not exactly periodic in the finite system; those diagnostics are not the accepted stability evidence. The finite mode solves each finite system's own preparation. Expected tight N64 return defect is about 3.12e-15, maximum multiplier modulus near one, and log-determinant defect about 1.6e-8. These remain finite-dimensional numerical statements.

```text
python -B research/analyze_evidence.py
python tools/plot_prepared_orbit.py
```

The first command regenerates comparisons, constants and the original summary from retained evidence. The second only plots existing probe-05 samples over two carrier periods; it performs no new simulation. Full states and monodromy matrices are in NPZ files.

## Lean and Mathlib

Install Elan using the [official instructions](https://lean-lang.org/install/manual/), then run inside the copied project:

```text
cd lean
lake exe cache get
lake build
lake env lean Audit.lean
```

Pins: Lean **4.37.0-rc2**, Mathlib **0c200c9b54fe785fbaeea52be8f47c60245788bc**. `lake-manifest.json` pins all transitive revisions. No global toolchain default or dependency update is required. The binary cache avoids rebuilding all of Mathlib. Expect a successful build and 34 audited theorem names using only `propext`, `Classical.choice`, and `Quot.sound` where needed. The exact formal scope and missing analytical links are in `FORMAL_PROOF_STATUS.md`.

Both Git and the research ZIP include the complete Lean source and pins. Generated `.lake` caches are omitted. Original accepted logs remain under `evidence/`; fresh-extraction checks are under `evidence/release_verification/`.

## Paper and integrity

With Tectonic and Poppler installed:

```text
python tools/plot_prepared_orbit.py
cd publication
tectonic main.tex --keep-logs
```

Copy the rebuilt PDF to root filename `Memory_in_Motion_v0.1.pdf`. Create `render/`, run `pdftoppm -r 100 -png main.pdf render/page`, and inspect every page. All figures are included locally. `MANIFEST.sha256` checks extracted public files. Release asset `SHA256SUMS.txt` checks the PDF and research ZIP; it sits beside the assets rather than recursively inside the ZIP. Use `Get-FileHash -Algorithm SHA256` on Windows or `sha256sum -c SHA256SUMS.txt` on POSIX.

`PUBLIC_COPY_LEDGER.json` records omissions and changed public copies against the unchanged private archive. All 14 original inputs and all 20 inherited kernel modules retain their original bytes. The private archive and local dependency caches remain preserved separately. See `LICENSE_SCOPE.md` and `REDISTRIBUTION.md` for reuse rights.
