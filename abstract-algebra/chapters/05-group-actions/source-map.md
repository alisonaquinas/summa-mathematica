# Source Map

Drafting source: `abstract-algebra-repo-derived` clean-room notes. External
texts were used as boundary and pedagogy checks only; no external prose was
copied.

## Citation Metadata

The bibliography keys used by this chapter are declared in the book
`bibliography.yaml`: `abstract-algebra-repo-derived`, `judson-aata`, and
`dummit-foote-abstract-algebra`.

Relevant local source-note and manifest evidence:

- `judson-aata`: Thomas W. Judson, *Abstract Algebra: Theory and Applications*,
  2020 open-access edition; manifest path
  `abstract-algebra/pdf/judson-aata-2020.pdf`; source-note locators Ch. 14
  group actions, orbit-stabilizer, and Burnside; Ch. 15 Sylow.
- `dummit-foote-abstract-algebra`: David S. Dummit and Richard M. Foote,
  *Abstract Algebra*, 3rd ed.; manifest path
  `abstract-algebra/pdf/dummit-foote-abstract-algebra-3e.pdf`; source-note
  locators Part I Ch. 4, especially sections 4.1, 4.3, and 4.5.
- `abstract-algebra-repo-derived`: repository-owned clean-room source note;
  manifest path `summa-abstract-algebra/text/abstract-algebra-repo-derived.txt`.

## Fact Inventory

| Chapter item | Anchor or artifact | Source evidence |
|---|---|---|
| Group action definition and homomorphism-to-symmetric-group viewpoint | `def:group-action`, `def:abstract-algebra-group-actions` | Dummit-Foote section 4.1; Judson Ch. 14; glossary locator A1 Ch. 4.1, A2 Ch. 14 |
| Orbit definition and partition theorem | `def:orbit`, `thm:orbits-partition` | Dummit-Foote section 4.1; Judson Ch. 14.1 |
| Stabilizer definition and subgroup property | `def:stabilizer` | Dummit-Foote section 4.1; Judson Ch. 14.2 |
| Orbit-stabilizer theorem and proof | `thm:orbit-stabilizer-theorem`; Exercises 1 and 3 | Dummit-Foote section 4.1; Judson Ch. 14.2; Lagrange theorem dependency from Ch. 02 |
| Conjugation action, centralizers, and conjugacy classes | `def:centralizer-conjugacy-class`, `thm:conjugation-centralizer-class`, `ex:s3-conjugation-centralizer`; Exercises 4 and 5 | Dummit-Foote section 4.1; Judson Ch. 14 conjugation-action treatment |
| Class equation context | `thm:class-equation`; Exercise 5 | Dummit-Foote section 4.1; Judson Ch. 14 |
| Fixed point sets and Burnside lemma | `def:fixed-point-set`, `thm:burnside-lemma`, `ex:burnside-square-colorings`; Exercise 6 | Dummit-Foote section 4.3; Judson Ch. 14.4; glossary locator for Burnside/Cauchy-Frobenius |
| Fixed-point congruence for `p`-group actions | `thm:p-group-fixed-point-congruence`; Exercise 11 | Dummit-Foote section 4.5; Judson Ch. 15 | Chapter proves the orbit-size congruence used in both Sylow existence and conjugacy. |
| Sylow existence proof | `thm:sylow-existence-by-subset-action`; Exercise 12 | Dummit-Foote section 4.5; Judson Ch. 15 | Chapter gives a subset-action proof: act on `p^a`-element subsets, choose an orbit of index prime to `p`, and identify its stabilizer as order `p^a`. |
| Sylow conjugacy by coset action | `thm:sylow-theorems`, `ex:sylow-conjugacy-coset-action`; Exercise 13 | Dummit-Foote section 4.5; Judson Ch. 15 | Chapter makes the `Q` acting on `G/P` step explicit, including the fixed coset and containment `g^{-1}Qg subseteq P`. |
| Sylow subgroups, proof route, and constraints | `def:sylow-subgroup`, `thm:sylow-theorems`, `ex:sylow-order-twenty-one`, `ex:sylow-proof-route-order-forty-five`; Exercises 7-13 | Dummit-Foote section 4.5; Judson Ch. 15; glossary locator for Sylow existence, conjugacy, count divisibility, and `n_p = 1 mod p` |
| Simple-group endpoint | Simple groups and Jordan-Holder endpoint section; Exercise 9 | Dummit-Foote section 4.5 and Jordan-Holder source notes; uses Sylow normality tests as a first-course bridge toward composition factors. |
| Exercise set and complete solutions | `exercises.json`; chapter Exercises and Complete Solutions sections | Original exercises derived from the chapter theorem inventory and examples |

## Integrity Notes

- Restricted references serve as verification and locator evidence, not as
  drafting spines.
- Examples use fresh labels and task framing. The square and symmetric-group
  examples are standard canonical contexts, but the exposition, checks, and
  exercises are original.
- No figure is required for this chapter; no cross-book references are used.
  Existing public cross-book exports remain the generic chapter definition/test
  anchors.
