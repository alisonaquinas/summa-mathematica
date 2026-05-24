# Source Map

- Clean-room source: `algebra-foundations-repo-derived` section 13.
- Source-note evidence consulted in the parent repository: algebra-foundations coverage notes for arithmetic sequences, geometric sequences, recursive and explicit forms, finite sums, geometric series, sigma notation, modeling contexts, and a scoped binomial-theorem bridge. No external prose was copied or paraphrased into the chapter.
- Rights class: repo-derived synthesis for replacement drafting.
- Citation locator used in chapter frontmatter: `algebra-foundations-repo-derived section 13`.

## Load-Bearing Coverage

| Chapter claim | Local anchor | Source role |
|---|---|---|
| A sequence is an indexed ordered list, while a series is a sum of sequence terms. | `def:sequence`; `def:series` | Required audit repair: distinguishes term object from sum object. |
| Sigma notation records first index, last index, and term rule. | `def:sigma-notation`; `ex:sigma-index-bounds` | Required audit repair: clear index bounds. |
| Arithmetic sequences have constant difference \(d\). | `def:arithmetic-sequence`; `ex:arithmetic-common-difference` | Required audit repair: derives common difference. |
| Arithmetic recursive and explicit forms are equivalent when the same first index is used. | `thm:arithmetic-explicit-recursive-conversion`; `ex:recursive-to-explicit-arithmetic` | Required audit repair: converts between recursive and explicit formulas. |
| Geometric sequences have constant ratio \(r\). | `def:geometric-sequence`; `ex:geometric-common-ratio` | Required audit repair: derives common ratio. |
| Geometric recursive and explicit forms are equivalent when repeated multiplication is counted from the first term. | `thm:geometric-explicit-recursive-conversion` | Required audit repair: converts geometric recursive and explicit formulas. |
| Finite arithmetic sums use paired first and last terms. | `thm:arithmetic-finite-sum`; `ex:arithmetic-finite-sum` | Required audit repair: computes finite sums with formula checks. |
| Finite geometric sums come from subtracting \(rS_n\) from \(S_n\), with a separate \(r=1\) case. | `thm:finite-geometric-sum`; `ex:finite-geometric-series` | Required audit repair: computes finite geometric series. |
| Modeling contexts must state what \(n\), \(a_n\), and \(S_n\) measure. | `ex:geometric-modeling` | Required audit repair: includes modeling contexts. |
| The binomial theorem can be read as a bounded finite indexed sum when used. | `prop:binomial-sequence-bridge`; `ex:binomial-coefficient-sequence` | Scoped bridge required by audit note when included. |
| Complete work states index bounds, sequence type, formula form, sum bounds, and checks original terms. | `thm:sequences-and-series-verification-test` | Required audit repair: replacement-readiness gate. |

## Originality Notes

- Numerical examples use constructed small-integer sequences with explicit first-index checks.
- Modeling uses an original newsletter readership context and states units.
- Derivations are written from algebraic invariants, not copied source order.
- No graph, table, exercise prompt, or worked example is copied from source texts.
