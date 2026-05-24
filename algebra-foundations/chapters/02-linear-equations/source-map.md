# Source Map

## Source Policy

Drafting used repository-owned synthesis as the clean-room source. OpenStax
coverage was used through repository-maintained notes, cross-index rows, and
glossary entries as a boundary check for required topics, not as copied prose.

## Bibliographic Metadata

| Key | Type | Metadata | Use |
| --- | --- | --- | --- |
| `algebra-foundations-repo-derived` | repo-owned bibliography entry | Summa Mathematica maintainers, 2026, repository-owned, access date 2026-05-21 | conceptual spine and clean-room prose source |
| `openstax-college-algebra-notes` | documented external reference via repo notes | Jay Abramson, *College Algebra*, OpenStax, published 2015-02-13, landing page `https://openstax.org/books/college-algebra/pages/2-introduction-to-equations-and-inequalities` | boundary coverage for Chapter 2.2 linear equations in one variable |
| `docs/openstax-basic-algebra-source-notes.md` | repo source note | Chapter 2.2 row records solving linear equations, classifying conditional/identity/contradiction cases, and rational equations with linear expressions | section-level coverage locator |
| `docs/openstax-basic-algebra-cross-index.md` | repo cross-index | row `linear equation in one variable` maps Chapter 2.2 to prerequisite expression and rational-expression ideas | topic-to-skill locator and prerequisite routing |
| `docs/openstax-basic-algebra-glossary.md` | repo glossary | entry `linear equation` defines reducibility to \(ax+b=0\) and the three solution classes | term control and classification boundary |

## Load-Bearing Coverage Links

| Chapter artifact | Coverage locator | Role |
| --- | --- | --- |
| `def:algebra-foundations-linear-equations` | `algebra-foundations-repo-derived` section 2; OpenStax-derived notes Chapter 2.2 | clean-room chapter scope |
| `def:linear-equation-one-variable` | source notes Chapter 2.2; cross-index row `linear equation in one variable`; glossary entry `linear equation` | object definition and \(ax+b=0\) reduction |
| `def:equivalent-equation-move` | source notes Chapter 2.2 plus Chapter 1 property notes; cross-index rows for algebraic expression and inverse properties | legal solving moves and solution-set preservation |
| `ex:linear-equation-isolate` | Chapter 2.2 boundary topic `solve linear equations` | routine variable isolation |
| `ex:linear-equation-distribute` | Chapter 2.2 with Chapter 1 distributive-property prerequisite | distribution and like-term collection |
| `ex:linear-equation-clear-fractions` | Chapter 2.2 rational-equation boundary; Chapter 1 fraction prerequisite | clearing numeric denominators |
| Decimal-clearing paragraph | Chapter 2.2 solving linear equations; Chapter 1 decimal/fraction arithmetic prerequisite | decimal equation arithmetic |
| `def:linear-solution-classification` and `ex:linear-equation-classify` | source notes Chapter 2.2; glossary entry `linear equation` | conditional, identity, contradiction cases |
| `ex:linear-equation-word` | Chapter 2.2 solving linear equations; algebra-foundations assessment policy | verbal condition setup and interpretation |
| `thm:algebra-foundations-linear-equations-test` | repo-derived assessment policy plus Chapter 2.2 solve/classify/check coverage | completeness standard for student work |
| `thm:linear-equation-completeness-test` | glossary entry `linear equation`; source notes Chapter 2.2 | decisive \(a\neq0\), \(a=0\) classification |
| Practice and solutions | Same locators as above | routine, conceptual, derivation, synthesis, and error-diagnosis exercise coverage |

## Originality Notes

- All worked examples use newly constructed coefficients, constants, and
  contexts rather than source exercise data.
- The chapter sequence follows the audit's requested remediation concepts:
  equivalent moves, distribution, fraction/decimal clearing, classification,
  substitution checks, and word setup.
- External source names and section labels are cited only as locators.
