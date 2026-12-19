# Xausa's matched-run sum and its extensions

**Authors:** Haobo Ma, Wenlin Zhang

We prove the empirical recurrence in Paolo Xausa’s OEIS A386705 (Formula field, revision 16, 3 September 2025). A bivariate generating function counts and sums integers in any base whose nonzero runs consist of the largest digit and whose paired run lengths differ by a fixed amount. The formulas include row sums for A387269 and A387270.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25398396](https://doi.org/10.5281/zenodo.25398396)
- Concept DOI: [https://doi.org/10.5281/zenodo.25398395](https://doi.org/10.5281/zenodo.25398395)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [oeis-a386705-equal-binary-run-sum-recurrence](https://mathesis-omega-research.apps.chrono-ai.fun/papers/oeis-a386705-equal-binary-run-sum-recurrence?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Xausa's matched-run sum and its extensions. Mathesis, version 2. https://doi.org/10.5281/zenodo.25398396

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5e018914728cd616ad34c76bece23221af5c7df4/D5/S1/Digit/EqualBinaryRunBridge.lean) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5e018914728cd616ad34c76bece23221af5c7df4/D5/S1/Digit/EqualBinaryRunBridge.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5e018914728cd616ad34c76bece23221af5c7df4/D5/S1/Digit/EqualBinaryRunBridge.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
