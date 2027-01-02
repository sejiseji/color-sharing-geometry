# Reproducing the January 3, 2027 formal supplements

**Result: 3 selected source files and 51 explicit named theorem declarations compiled with Lean 4.19.0 in isolated builds, with axiom dependencies audited for every listed declaration.** Only standard propext, Quot.sound, Classical.choice, or no axioms. Counts include helper lemmas and counterexamples, not that many independent novel mathematical results.

| Selected proof source | Explicit declarations |
|---|---:|
| [formal/affine-cell-20270103/AffineCell.lean](../../formal/affine-cell-20270103/AffineCell.lean) | 26 |
| [formal/certified-threshold-20270103/CertifiedThreshold.lean](../../formal/certified-threshold-20270103/CertifiedThreshold.lean) | 10 |
| [formal/finite-direction-cost-20270103/CrossCost.lean](../../formal/finite-direction-cost-20270103/CrossCost.lean) | 15 |

## Reproduce

Use Python 3 standard library and Lean 4.19.0 on PATH (or pass an absolute executable path). From the repository root:

```sh
python3 formal/verification-20270103/audit_formal.py . formal/verification-20270103/proofs.json lean formal/verification-20270103/audit-results.json
```

The script compiles the curated sources in a temporary directory in dependency order, reports axiom dependencies of every supported explicit line-leading theorem declaration, and compares source hashes, declaration counts and axiom lists against the recorded audit. It does not modify repository sources. This is not a general Lean parser or security scanner: use only trusted curated files with the supported syntax. It deliberately rejects detected unsupported formats, warnings, missing dependencies, proof gaps and custom axioms. Compiler-generated declarations, anonymous examples, all historical files, runtime floating-point behavior, performance and physical behavior are not exhaustively certified by this audit.

[Proof list](proofs.json) · [Full results, SHA256 and axiom lists](audit-results.json) · [Verifier](audit_formal.py). Individual finite checks, independent falsification and measured conditions are in the linked research reports.

Independent verifier fixture tests: four valid fixtures accepted and 29 malformed, mismatched or unsupported fixtures rejected. [Portable test script](independent-review/review_audit.py) · [Results](independent-review/review-results.json).

[Cross-series research map, verified evidence and scope](https://github.com/sejiseji/color-sharing-geometry/blob/d8f07028a3574200e894e5760b9d1fa417727a78/research-cross-series-20270103/README.md).
