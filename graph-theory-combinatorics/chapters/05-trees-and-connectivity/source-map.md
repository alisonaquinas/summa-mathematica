# Source Map

## Manifest Source

- Gate E source key: `graph-theory-combinatorics-repo-derived` section 5.
- Chapter role: clean-room teaching chapter for Trees And Connectivity.
- Source hygiene: no restricted external prose, examples, tables, or exercises are copied into this chapter.

## Chapter-Specific Alignment

| Topic cluster | Alignment evidence | Teaching use |
| --- | --- | --- |
| tree, unique path, edge count | Graph theory source notes support trees, spanning trees, bridges, cut vertices, connectivity, and Menger-style boundary language. | Definitions, theorem statements, and proof examples are clean-room reconstructions from standard mathematical knowledge and repo source notes. |
| bridge, cut vertex, spanning tree | `docs/summa-graph-theory-combinatorics-source-notes.md` and the parent graph/combinatorics source notes document the allowed boundary references. | The chapter uses these as scope controls, not as copied source text. |

## 2026-05-28 Teaching Audit Repair

- Replaced generic example-sidecar scaffolds with Trees And Connectivity-specific worked steps.
- Added proof and procedure examples in `chapter.md` and `examples.json`.
- Expanded `knowledge.json` with load-bearing concepts, theorem dependencies, transfer prerequisites, and source-alignment notes.
- Remaining source-cache boundary: the only normalized Summa-family text cache is the repo-derived companion; external PDFs remain boundary references through source notes.
