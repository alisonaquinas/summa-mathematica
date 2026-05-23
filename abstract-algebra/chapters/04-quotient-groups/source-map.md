# Source Map

Drafting source: `abstract-algebra-repo-derived` clean-room notes. External
texts were used as boundary and pedagogy checks only; no external prose was
copied.

## Citation Metadata

The bibliography keys used by this chapter are declared in the book
`bibliography.yaml`: `abstract-algebra-repo-derived`, `judson-aata`,
`pinter-book-of-abstract-algebra`, and `dummit-foote-abstract-algebra`.

Relevant local source-note and manifest evidence:

- `judson-aata`: Thomas W. Judson, *Abstract Algebra: Theory and Applications*,
  2020 open-access edition; manifest path
  `abstract-algebra/pdf/judson-aata-2020.pdf`; source-note locators Ch. 10
  normal subgroups/factor groups and Ch. 11.2 isomorphism theorems.
- `pinter-book-of-abstract-algebra`: Charles C. Pinter, *A Book of Abstract
  Algebra*, 2nd ed.; manifest path
  `abstract-algebra/pdf/pinter-book-of-abstract-algebra-2e.pdf`;
  source-note locators Ch. 15 quotient groups and Ch. 16 fundamental
  homomorphism theorem.
- `dummit-foote-abstract-algebra`: David S. Dummit and Richard M. Foote,
  *Abstract Algebra*, 3rd ed.; manifest path
  `abstract-algebra/pdf/dummit-foote-abstract-algebra-3e.pdf`;
  source-note locators Part I, especially quotient groups and homomorphisms.
- `abstract-algebra-repo-derived`: repository-owned clean-room source note;
  manifest path `summa-abstract-algebra/text/abstract-algebra-repo-derived.txt`.

## Fact Inventory

| Chapter item | Anchor or artifact | Source evidence |
|---|---|---|
| Normal subgroup definition and left-right coset criterion | `def:normal-subgroup`, `thm:normality-tests` | Judson Ch. 10; Pinter Ch. 15; Dummit-Foote section 3.1; glossary locators A1 Ch. 3.1, A2 Ch. 10, A3 Ch. 13 |
| Quotient group construction and well-defined coset multiplication | `def:quotient-group`, `def:abstract-algebra-quotient-groups`, `thm:quotient-group-construction` | Judson Ch. 10.1; Pinter Ch. 15; Dummit-Foote section 3.1 |
| Integer residue-class quotient | `ex:z-mod-n-quotient`; Exercise 1 | Judson Ch. 10 exercises include `Z/8Z`; Pinter Ch. 15 quotient construction pacing |
| Symmetric-group quotient | `ex:s3-mod-a3`; Exercise 4 | Judson Ch. 10 factor group example for `S3/N`; Judson Theorem 11.10 for sign-map quotient interpretation |
| Nonnormal subgroup failure | `ex:nonnormal-coset-failure`; Exercise 8 | Judson Ch. 10 normality requirement; Pinter Ch. 15 quotient construction requires normal subgroup |
| First Isomorphism Theorem | `thm:first-isomorphism-theorem` | Judson Theorem 11.10; Pinter Ch. 16; Dummit-Foote section 3.3 |
| Second Isomorphism Theorem | `thm:second-isomorphism-theorem` | Judson Theorem 11.12; Dummit-Foote section 3.3 |
| Third Isomorphism Theorem | `thm:third-isomorphism-theorem` | Dummit-Foote section 3.3 |
| Commutator subgroup quotient | `def:commutator-subgroup`, `thm:commutator-quotient-abelian`, `ex:commutator-quotient-s3`; Exercise 6 | Pinter Ch. 15 commutator quotient discussion; Judson Ch. 10 exercise evidence that normal subgroups containing commutators produce abelian quotients |
| Exercise set and complete solutions | `exercises.json`; chapter Exercises and Complete Solutions sections | Original exercises derived from the chapter theorem inventory and examples |

## Integrity Notes

- Restricted references serve as verification and locator evidence, not as
  drafting spines.
- The commutator quotient material was written from standard group-theory
  reasoning after locator verification; no source prose was copied.
- Examples use fresh numbers and task framing except for canonical named groups
  required by the audit (`Z/nZ`, `S3/A3`, and commutator quotients).
- No figure is required for this chapter; no cross-book references are used.
  Existing public cross-book exports for the chapter remain the generic
  chapter definition/test anchors.
