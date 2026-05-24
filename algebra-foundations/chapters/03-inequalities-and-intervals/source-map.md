# Source Map

## Source Policy

Drafting used repository-owned synthesis as the clean-room source. OpenStax
coverage was used only through repository-maintained notes, cross-index rows,
and glossary entries as a boundary check for required topics. No external prose
or exercise data was copied.

## Bibliographic Metadata

| Key | Type | Metadata | Use |
| --- | --- | --- | --- |
| `algebra-foundations-repo-derived` | repo-owned bibliography entry | Summa Mathematica maintainers, 2026, repository-owned, access date 2026-05-21 | conceptual spine and clean-room prose source |
| `openstax-college-algebra-notes` | documented external reference via repo notes | Jay Abramson, *College Algebra*, OpenStax, published 2015-02-13, landing page `https://openstax.org/books/college-algebra/pages/2-introduction-to-equations-and-inequalities` | boundary coverage for Chapter 2.7 linear and absolute-value inequalities |
| `docs/openstax-basic-algebra-source-notes.md` | repo source note | Chapter 2.7 row records linear inequalities, compound inequalities, absolute-value inequalities, and interval notation | section-level coverage locator |
| `docs/openstax-basic-algebra-cross-index.md` | repo cross-index | row `inequality` maps Chapter 2.7 to linear equations and number-line prerequisites | topic-to-skill locator and prerequisite routing |
| `docs/openstax-basic-algebra-glossary.md` | repo glossary | entry `inequality` defines comparisons using \(<\), \(>\), \(\le\), and \(\ge\), with interval notation as standard output | term control and output-form boundary |

## Load-Bearing Coverage Links

| Chapter artifact | Coverage locator | Role |
| --- | --- | --- |
| `def:algebra-foundations-inequalities-and-intervals` | `algebra-foundations-repo-derived` section 3; OpenStax-derived notes Chapter 2.7 | clean-room chapter scope |
| `def:linear-inequality-one-variable` | source notes Chapter 2.7; cross-index row `inequality` | object definition and one-variable linear scope |
| `def:inequality-solution-set` | Chapter 2.7 inequality coverage plus Chapter 2 equation solution-set discipline | solution-set target |
| `def:interval-notation` | source notes Chapter 2.7; glossary entry `inequality`; domain/range interval notation notes as later-use boundary | interval output convention |
| `def:endpoint-and-number-line-convention` | Chapter 2.7 interval notation and number-line prerequisite | strict versus non-strict endpoints and graph interpretation |
| `def:equivalent-inequality-move` and `thm:sign-reversal-rule` | Chapter 2.7 linear inequalities; Chapter 1 signed-number order prerequisite | legal solving moves and negative-scaling reversal |
| `ex:linear-inequality-sign-reversal` | Chapter 2.7 solve linear inequalities | routine solving with boundary tests |
| `ex:interval-translation` | Chapter 2.7 interval notation | inequality, set-builder, interval, graph translation |
| `def:compound-inequality`, `ex:compound-inequality-and`, `ex:compound-inequality-or` | Chapter 2.7 compound inequality coverage | intersection and union cases |
| `def:absolute-value-inequality`, `thm:absolute-value-distance-test`, `ex:absolute-value-less`, `ex:absolute-value-greater` | Chapter 2.7 absolute-value inequality coverage; Chapter 3.6 later absolute-value function boundary | distance interpretation, bounded intervals, outward rays |
| `thm:linear-inequality-completeness-test` | repo-derived assessment policy plus Chapter 2.7 solve/check coverage | completeness standard for linear inequality solutions |
| `thm:algebra-foundations-inequalities-and-intervals-test` | repo-derived assessment policy plus all Chapter 2.7 topic locators | final replacement-readiness test |
| Practice and solutions | Same locators as above | routine, conceptual, derivation, synthesis, and error-diagnosis exercise coverage |

## Originality Notes

- Worked examples use newly constructed coefficients, constants, endpoints, and
  contexts rather than source exercise data.
- Number-line material is represented by original text descriptions and tables,
  so no external visual asset is required.
- The chapter order follows the audit remediation needs: solution sets, interval
  notation, boundary cases, graph interpretation, sign reversal, compound
  inequalities, absolute-value inequalities, and test-value verification.
