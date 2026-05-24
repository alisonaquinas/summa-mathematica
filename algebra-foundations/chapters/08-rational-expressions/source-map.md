# Source Map

- Clean-room source: `algebra-foundations-repo-derived` section 8.
- Source-note evidence consulted in the parent repository: OpenStax-style coverage notes for rational expressions, complex rational expressions, LCD operations, rational equations, and equation checks. No external prose was copied or paraphrased into the chapter.

## Load-Bearing Coverage

| Chapter claim | Local anchor | Source role |
|---|---|---|
| Rational expressions are quotients of polynomials with nonzero denominators. | `def:algebra-foundations-rational-expressions` | Conceptual spine plus source-note topic coverage. |
| Domain restrictions come from original denominators and survive simplification. | `def:rational-expression-domain`; `ex:factor-cancel-domain` | Required audit repair: denominator exclusions before and after cancellation. |
| Cancellation is legal only for common nonzero factors, not terms. | `thm:rational-expression-equivalence-test`; `ex:illegal-term-cancellation` | Required audit repair: cancellation conditions and error diagnosis. |
| LCD addition requires factored denominator structure. | `def:least-common-denominator`; `ex:lcd-addition` | Required audit repair: operations and LCD construction. |
| Complex rational expressions can be simplified by clearing inner denominators while preserving restrictions. | `def:complex-rational-expression`; `ex:complex-rational-expression` | Required audit repair: complex rational expressions. |
| Rational equations require excluded-value checks after clearing denominators. | `thm:rational-equation-check`; `ex:rational-equation-check` | Required audit repair: rational-equation checks and extraneous candidates. |

## Originality Notes

- Examples use constructed expressions selected to expose restrictions, illegal cancellation, LCD construction, complex-expression clearing, and rational-equation checking.
- The chapter order is object-first and verification-first, matching the book's local pedagogy rather than any source's section order.
- No tables, examples, or exercise prompts are copied from source texts.
