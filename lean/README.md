# MemoryInMotion

This is the reusable proof workspace for the Memory in Motion review candidate. The seven imported research modules contain 34 theorems. The complete PDE existence and recurrence arguments are not formalized here; see `../FORMAL_PROOF_STATUS.md` for exact statements, assumptions and gaps.

From this directory, with Elan installed:

```text
lake exe cache get
lake build
lake env lean Audit.lean
```

`lean-toolchain` and `lake-manifest.json` pin the accepted toolchain and dependencies. The generated `Basic.lean` template is unused and is not counted among the research modules. No GitHub setup, publication or production integration is required. Full Windows commands and accepted logs are documented in `../REPRODUCE.md`.
