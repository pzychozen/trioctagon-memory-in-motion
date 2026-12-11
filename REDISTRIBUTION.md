# Redistribution and public-copy record

This package separates the owner's original research/software from the inherited kernel and separately obtained dependencies. Public visibility of an earlier repository was not treated as blanket permission to relicense its scientific content.

## Rights and attribution

| Material | Rights basis and release treatment |
|---|---|
| Memory in Motion notes, paper, analytical arguments, figures and numerical evidence | Owner's original research; explicit CC BY 4.0 grant for this release under `LICENSE_SCOPE.md`. |
| Retained earlier owner-authored manuscripts and research reviews, including time-model texts and the QK22 observation report | Included scientific source record; the release's CC BY 4.0 scope must be approved by the owner, since the earlier repository's Apache scope does not cover papers/research. |
| Original Python probes, research tools and Lean proofs | Apache-2.0 under the approved original-software scope; exact probes and all Lean proof statements retained. |
| 20 bundled `kernel_physics` Python modules | Exact public Git-blob matches at commit `83a7c0f5e21e1314a7fcf542dafebd2556433ff7`; inherited Apache-2.0 scope and license retained. No source modifications. |
| Lean/Mathlib and scientific Python packages | Not redistributed; separately installed under their own upstream licenses. Exact formal revisions and scientific package versions are pinned. |
| Externally cited papers | Linked and attributed; no third-party full-text cache included or relicensing inferred. |

The author is Hilmir Frímann Halldórsson; assistance by GPT and Codex is disclosed. Ownership/authority to grant rights in the included original and earlier research is an owner approval item, not something established by a public-file search. The full scope, attribution and inherited notices are in `LICENSE_SCOPE.md`, `LICENSE`, `NOTICE` and `licenses/`. The Creative Commons legal text was obtained from the SPDX license-text mirror and checked against the official CC BY 4.0 designation; the official canonical URL is https://creativecommons.org/licenses/by/4.0/.

## Preservation and privacy

`PUBLIC_COPY_LEDGER.json` records each file in the private review archive, its SHA-256, whether it is retained/omitted/modified, and the public-copy hash. The original private archive is unchanged. All 14 original investigation inputs and all 20 kernel modules are byte-identical to the accepted versions.

The public copy removes absolute host/user paths, the private operational work order, a redundant kernel ZIP, source-search output and unused generated workflows. Host-specific wrappers are replaced by a bundled-source replay runner. Source identities, hashes, research notes, numerical arrays, failed scientific diagnostics, proof status and dependency pins remain available. A location label is changed in one inherited review with a prominent notice; the underlying scientific text is unchanged.

Historical records such as `evidence/final_verification.json` describe the accepted private investigation snapshot and its earlier PDF. They are preserved as evidence, not presented as current release checks. Current public-release verification is under `evidence/release_verification/`; the released file manifest and asset checksums identify the final bytes.

Text was scanned for private host paths, common credential/token patterns, private keys and credential-bearing URLs. One initial match was the mathematical notation `\B:\R`, manually identified as a false positive; no scientific formula was altered. Numerical NPZ containers are inspected as arrays without enabling object deserialization. PDF metadata and all rendered pages are inspected. A pattern scan is not a universal guarantee against every possible secret encoding; its scope and results are recorded in `evidence/release_verification/`.

## Public references

Five earlier TriOctagon editions were verified through anonymous HTTPS requests to immutable public source URLs. Their URLs, HTTP results, content hashes and check date are in `evidence/public_reference_links.json`. Source copies are not silently equated to an entire upstream repository revision; byte-level matches are stated only where verified.

Publication preparation is limited to presentation, licensing, portability and distribution. It does not expand the accepted mathematical investigation or change TORMENT, Nornweave or Quantum Lab.
