# License scope for Memory in Motion v0.1

Copyright 2026 Hilmir Frímann Halldórsson, to the extent copyright subsists in the original contributions. Research and software were prepared with assistance from GPT and Codex; this acknowledgement is not a claim that those tools hold copyright.

## Research documents and data — CC BY 4.0

The owner-authorized research documents and data in this distribution are licensed under [Creative Commons Attribution 4.0 International](licenses/CC-BY-4.0.txt): the paper/PDF/TeX, figures, original research notes and reviews, analytical derivations, numerical JSON/NPZ/results/logs, provenance and catalogues, and other explanatory Markdown documents. This includes the retained owner-authored earlier research sources under `inputs/sources/`, except the separately licensed kernel software.

This is an explicit grant for the included owner-authored copies. It does not assert that every item in an earlier repository was already CC BY or Apache licensed, and it does not relicense any third-party material. Changes to inherited text are identified in `PUBLIC_COPY_LEDGER.json` and, where applicable, within the modified file. Earlier scientific status statements remain historical records.

## Original software — Apache-2.0

The unmodified Apache License 2.0 in `LICENSE` applies to original `.py`, `.lean`, and build/packaging/configuration software: the five original probes and their replay copies, `research/*.py`, `tools/*.py`, and the `lean/` source/project files. The full theorem statements and proofs are included. Documentation and numerical outputs remain in the research scope above.

## Inherited software and external dependencies

The 20 files under `inputs/sources/character_runtime/kernel_physics/` match the public TriOctagon kernel at commit `83a7c0f5e21e1314a7fcf542dafebd2556433ff7`. They retain Apache-2.0 under the original software-only scope notice in `licenses/trioctagon-physics-LICENSE_SCOPE.md`. The inherited source is unmodified, with its notices retained. No separate upstream NOTICE file was present in the inspected repository root.

Lean, Mathlib, and Python packages are dependencies obtained separately under their own licenses; their implementations and caches are not bundled. `lean/lean-toolchain` and `lean/lake-manifest.json` pin the formal dependencies. External papers cited by URL are not relicensed or copied merely by citation. License texts and inherited scope notices retain their original terms.

Attribution should name Hilmir Frímann Halldórsson, *Memory in Motion*, v0.1, identify the source and licenses, and indicate modifications. See `CITATION.cff` for citation metadata.
