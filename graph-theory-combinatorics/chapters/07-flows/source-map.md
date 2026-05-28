# Source Map

## Manifest Source

- Gate E source key: `graph-theory-combinatorics-repo-derived` section 7.
- Chapter role: clean-room teaching chapter for Flows.
- Source hygiene: no restricted external prose, examples, tables, or exercises are copied into this chapter.

## Chapter-Specific Alignment

| Topic cluster | Alignment evidence | Teaching use |
| --- | --- | --- |
| flow network, capacity, conservation | Graph theory and algorithms source notes support capacities, conservation, residual networks, augmenting paths, cuts, integrality, and matching reductions. | Definitions, theorem statements, and proof examples are clean-room reconstructions from standard mathematical knowledge and repo source notes. |
| residual capacity, augmenting path, cut certificate | `docs/summa-graph-theory-combinatorics-source-notes.md` and the parent graph/combinatorics source notes document the allowed boundary references. | The chapter uses these as scope controls, not as copied source text. |

## 2026-05-28 Teaching Audit Repair

- Replaced generic example-sidecar scaffolds with Flows-specific worked steps.
- Added proof and procedure examples in `chapter.md` and `examples.json`.
- Expanded `knowledge.json` with load-bearing concepts, theorem dependencies, transfer prerequisites, and source-alignment notes.
- Remaining source-cache boundary: the only normalized Summa-family text cache is the repo-derived companion; external PDFs remain boundary references through source notes.
