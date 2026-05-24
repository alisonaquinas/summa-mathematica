# Source Map

- Clean-room source: `algebra-foundations-repo-derived` section 12.
- Source-note evidence consulted in the parent repository: OpenStax-style coverage notes for systems by graphing, substitution, elimination, application setup, solution-type classification, and matrix-style elimination. No external prose was copied or paraphrased into the chapter.

## Load-Bearing Coverage

| Chapter claim | Local anchor | Source role |
|---|---|---|
| A system solution must satisfy all equations simultaneously. | `def:system-of-equations`; `def:system-solution` | Required audit repair: distinguishes system solving from single-equation solving. |
| Graphing interprets solutions as intersections. | `ex:graph-interpretation-system` | Required audit repair: graph interpretation. |
| Linear systems have one, no, or infinitely many solutions. | `def:system-solution-types`; `ex:solution-type-classification` | Required audit repair: solution types. |
| Substitution and elimination preserve the common solution set when moves are legal. | `thm:substitution-elimination-equivalence`; `ex:substitution-system`; `ex:elimination-system` | Required audit repair: substitution and elimination methods. |
| Application systems come from named variables and independent constraints. | `ex:application-system-setup` | Required audit repair: application setup. |
| Augmented matrices are compact elimination bookkeeping. | `def:augmented-matrix` | Scoped matrix bridge. |
| Ordered-pair answers must be checked in every original equation. | `thm:systems-verification-test` | Required audit repair: verification anchors. |

## Originality Notes

- Examples use constructed systems with small integer solutions and explicit verification in both equations.
- The application example uses original ticket counts and prices to expose count/revenue constraints.
- No graph, table, example, or exercise prompt is copied from source texts.
