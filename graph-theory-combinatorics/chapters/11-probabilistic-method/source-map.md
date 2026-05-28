# Source Map

## Manifest Source

- Gate E source key: `graph-theory-combinatorics-repo-derived` section 11.
- Chapter role: clean-room teaching chapter for Probabilistic Method.
- Source hygiene: no restricted external prose, examples, tables, or exercises are copied into this chapter.

## Chapter-Specific Alignment

| Topic cluster | Alignment evidence | Teaching use |
| --- | --- | --- |
| random construction, indicator variable, first moment | Alon-Spencer source notes support expectation, alterations, second moment, local lemma, dependence graphs, and random-construction parameter tuning. | Definitions, theorem statements, and proof examples are clean-room reconstructions from standard mathematical knowledge and repo source notes. |
| alteration, second moment, dependence graph | `docs/summa-graph-theory-combinatorics-source-notes.md` and the parent graph/combinatorics source notes document the allowed boundary references. | The chapter uses these as scope controls, not as copied source text. |

## 2026-05-28 Teaching Audit Repair

- Replaced generic example-sidecar scaffolds with Probabilistic Method-specific worked steps.
- Added proof and procedure examples in `chapter.md` and `examples.json`.
- Expanded `knowledge.json` with load-bearing concepts, theorem dependencies, transfer prerequisites, and source-alignment notes.
- Remaining source-cache boundary: the only normalized Summa-family text cache is the repo-derived companion; external PDFs remain boundary references through source notes.
