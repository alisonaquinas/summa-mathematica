# Source Map

## Manifest Source

- Gate E source key: `graph-theory-combinatorics-repo-derived` section 10.
- Chapter role: clean-room teaching chapter for Extremal Graphs.
- Source hygiene: no restricted external prose, examples, tables, or exercises are copied into this chapter.

## Chapter-Specific Alignment

| Topic cluster | Alignment evidence | Teaching use |
| --- | --- | --- |
| forbidden subgraph, extremal number, Mantel theorem | Graph and combinatorics source notes support Mantel, Turan, Ramsey/KST boundaries, exact versus asymptotic statements, and construction-plus-upper-bound proofs. | Definitions, theorem statements, and proof examples are clean-room reconstructions from standard mathematical knowledge and repo source notes. |
| Turan construction, upper bound, lower-bound construction | `docs/summa-graph-theory-combinatorics-source-notes.md` and the parent graph/combinatorics source notes document the allowed boundary references. | The chapter uses these as scope controls, not as copied source text. |

## 2026-05-28 Teaching Audit Repair

- Replaced generic example-sidecar scaffolds with Extremal Graphs-specific worked steps.
- Added proof and procedure examples in `chapter.md` and `examples.json`.
- Expanded `knowledge.json` with load-bearing concepts, theorem dependencies, transfer prerequisites, and source-alignment notes.
- Remaining source-cache boundary: the only normalized Summa-family text cache is the repo-derived companion; external PDFs remain boundary references through source notes.
