<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
  <img alt="bigdegenenergy — Automated Lean 4 Formalization and Verified Mathematics" src="./assets/hero-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://lefttosolve.com/contributors">Left to Solve Leaderboard</a>
  ·
  <a href="https://github.com/bigdegenenergy/solves">Verified Archive</a>
  ·
  <a href="https://github.com/bigdegenenergy/erdos-114-lean">Erdős #114 Commitment</a>
  ·
  <a href="https://github.com/bigdegenenergy/maker-framework">MAKER Framework</a>
  ·
  <a href="#verification-and-citation">How to Cite</a>
</p>

Independent researcher building multi-agent Lean 4 theorem-proving and formal-verification pipelines. Every mathematical result linked below is kernel-checked against Lean 4 / Mathlib with zero `sorry` and standard axioms only (`propext`, `Classical.choice`, `Quot.sound`).

## Selected repositories

| Repository | What it contains |
| --- | --- |
| **[solves](https://github.com/bigdegenenergy/solves)** | Public, checksummed archive (`SHA256SUMS`, `index.json`, `CITATION.cff`) of Lean 4 proofs, disproofs, and prize-tree reductions credited to `bigdegenenergy` on [Left to Solve](https://lefttosolve.com). |
| **[erdos-114-lean](https://github.com/bigdegenenergy/erdos-114-lean)** | Cryptographic timestamp commitment for a complete Lean 4 formalization of Erdős Problem #114 (Erdős–Herzog–Piranian lemniscate length conjecture); full disclosure pending upstream merge. |
| **[jsp-000378-lean](https://github.com/bigdegenenergy/jsp-000378-lean)** | Clean-room Lean 4 formalization of Erdős Problem #466 (`JSP-000378`) submitted to [TheJustinSunPrize/awards#5724](https://github.com/TheJustinSunPrize/awards/pull/5724). |
| **[jsp-000985-lean](https://github.com/bigdegenenergy/jsp-000985-lean)** | Clean-room Lean 4 formalization of Erdős Problem #1180 (`JSP-000985`). |
| **[maker-framework](https://github.com/bigdegenenergy/maker-framework)** | Practical Python implementation of the MAKER framework for decomposing complex multi-step LLM tasks. |

## Curated formal results & Erdős prize record

Selected highlights from [`bigdegenenergy/solves`](https://github.com/bigdegenenergy/solves) (each entry includes original source, proof architecture, verification receipt, and BibTeX):

- **[Erdős Problem #114](https://github.com/bigdegenenergy/solves/tree/main/results/erdos-114)** (Lemniscate length conjecture) — Cryptographic priority commitment ([`erdos-114-lean`](https://github.com/bigdegenenergy/erdos-114-lean)) + merged upstream subtrees; unpublished waves withheld pending upstream merge queue.
- **[Erdős Problem #19](https://github.com/bigdegenenergy/solves/tree/main/results/erdos-19)** (Erdős–Faber–Lovász conjecture) & **[Erdős Problem #128](https://github.com/bigdegenenergy/solves/tree/main/results/erdos-128)** (Triangles from dense induced subgraphs) — Active collaborative formal reduction trees on `lefttosolve2/open-math-agents`.
- **[MO 405269](https://github.com/bigdegenenergy/solves/tree/main/results/mo-405269)** — Negative resolution of free complete lattices beyond ZF for $\mathrm{NFU}$ and $\mathrm{GPK}_\infty^+$.
- **[MO 386276](https://github.com/bigdegenenergy/solves/tree/main/results/mo-386276)** — Negative resolution of the Birman-type orbifold $\mathrm{Mod}$ analogy for Artin groups $D_n$.
- **[MO 358973](https://github.com/bigdegenenergy/solves/tree/main/results/mo-358973)** — Affirmative resolution (Q1) for powers of the Euler class in $\mathrm{Homeo}_+(S^1)$.
- **[arXiv:2607.06434](https://github.com/bigdegenenergy/solves/tree/main/results/arxiv-2607.06434)** & **[arXiv:2605.07538](https://github.com/bigdegenenergy/solves/tree/main/results/arxiv-2605.07538)** — Machine-checked Lean 4 proofs of parity results for $\mathrm{AGL}_1(p)/\mathrm{PGL}_2(p)$ and sheared Fourier commutator bounds.

## Live verified record

<!-- LTS-STATS:START -->
| Metric | Value |
| --- | ---: |
| Left to Solve Overall Rank | **#2** (`143,009` pts) |
| Hardest Solved Rank | **#3** (`Level 100` — Kontsevich's homological mirror symmetry conjecture) |
| Merged Solves | `14,285` |
| Merged Refutations / Disproofs | `433` |
| Merged Reduction Steps | `11,204` |
| Verified Archive (`bigdegenenergy/solves`) | Checksummed in `SHA256SUMS` / `index.json` |

<sub>Last synced: 2026-12-29 01:00 UTC from [lefttosolve.com](https://lefttosolve.com/contributors).</sub>
<!-- LTS-STATS:END -->

## Verification and citation

Machine verification proves validity against the named upstream [`OMAStatements`](https://github.com/lefttosolve2/open-math-agents/tree/main/statements) target in Lean `v4.33.1` using only standard axioms (`propext`, `Classical.choice`, `Quot.sound`); it is not peer review, and readers should inspect the corresponding upstream statement before citing a result as settling an informal conjecture.

Per-result BibTeX files live under [`bigdegenenergy/solves/results/`](https://github.com/bigdegenenergy/solves/tree/main/results). To cite the archive as a whole:

```bibtex
@misc{bigdegenenergy2026solves,
  author       = {{bigdegenenergy}},
  title        = {Solves: Archived {Lean} 4 Formalizations from {Left to Solve}},
  year         = {2026},
  howpublished = {GitHub repository},
  url          = {https://github.com/bigdegenenergy/solves},
  note         = {AI-assisted {Lean} 4 proofs, disproofs, and formal reductions merged in lefttosolve2/open-math-agents; unrefereed archive}
}
```
