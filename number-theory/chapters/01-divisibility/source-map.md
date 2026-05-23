# Source Map

## Load-Bearing Source

| Key | Role | Rights class | Metadata | Chapter use |
| --- | --- | --- | --- | --- |
| `number-theory-repo-derived` | conceptual-spine | repo-derived | `bibliography.yaml`; repository-owned note, 2026, access date 2026-05-21 | Establishes that the Number Theory volume begins with divisibility, congruences, primes, multiplicative functions, quadratic reciprocity, and Diophantine equations. This chapter expands the divisibility topic in clean-room prose. |

## Non-Source Repo Artifacts Used

| Artifact | Use |
| --- | --- |
| `obsidian-llm-wiki/audits/number-theory/chapters/01-divisibility.md` | Failure note and remediation acceptance criteria. |
| `summa-mathematica/number-theory/book.json` | Book roster, source roster, and Phase 6 gate requirements. |
| `summa-mathematica/number-theory/coverage-matrix.yaml` | Declared target anchors for the divisibility topic. |
| `scripts/summa/*.py` | Local validation gates and sidecar schema expectations. |

## Fact Inventory

| Topic | Chapter anchors |
| --- | --- |
| Divisibility relation and witnesses | `def:number-theory-divisibility`, `def:number-theory-divides`, `thm:number-theory-divisibility-test` |
| Units and sign conventions | `def:number-theory-divisibility`, `def:number-theory-gcd` |
| Gcd and coprimality | `def:number-theory-gcd`, `def:number-theory-coprime` |
| Euclidean algorithm | `thm:number-theory-euclidean-algorithm`, `ex:euclidean-gcd` |
| Bezout identity | `thm:number-theory-bezout`, `ex:bezout-back-substitution` |
| Prime divisibility | `def:number-theory-prime`, `thm:number-theory-euclid-lemma` |
| Lcm and gcd-lcm relation | `def:number-theory-lcm`, `ex:gcd-lcm` |
| Coprime cancellation and error diagnosis | `thm:number-theory-bezout`, `thm:number-theory-euclid-lemma`, `exr:coprime-cancellation`, `exr:illegal-cancellation` |

## Clean-Room Note

Raw external textbook prose was not used. The chapter was drafted from the
repository-owned scope note and standard mathematical facts, in original prose
and with newly constructed examples and exercises.
