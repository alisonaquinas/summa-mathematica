# Source Map

- Clean-room source: `proof-and-sets-repo-derived` ch.12.
- Source-note evidence consulted in the parent repository: proof-and-sets coverage notes for sets, functions, relations, orders, counting, cardinality, proof strategy, proof repair, and counterexamples. No external prose was copied or paraphrased into the chapter.

## Load-Bearing Coverage

| Chapter claim | Local anchor | Source role |
|---|---|---|
| Synthesis coordinates definitions, strategies, and dependencies from the full book. | `def:proof-and-sets-synthesis`; `def:dependency-map` | Required audit repair: integrated proof practice. |
| Mixed proof threads name prerequisites and obligations. | `def:cumulative-proof-thread` | Required audit repair: cumulative dependencies. |
| A function-induced relation connects functions, equivalence relations, fibers, and set equality. | `ex:sets-functions-relations-cardinality-thread` | Required audit repair: thread combining sets, functions, relations, and cardinality. |
| Subset order on a power set uses set containment and order clauses. | `ex:order-set-proof-thread` | Required audit repair: orders and sets. |
| Counting equivalence classes requires partition checks. | `ex:counting-cardinality-thread` | Required audit repair: counting and cardinality. |
| Proof repair locates missing obligations. | `def:proof-repair`; `ex:repair-function-proof` | Required audit repair: proof repair. |
| Counterexamples must satisfy hypotheses and fail conclusions. | `ex:counterexample-hypothesis-check` | Required audit repair: disproof/counterexample. |
| Mixed proofs are complete when all obligations and original-claim checks close. | `thm:mixed-proof-verification-test`; `thm:proof-and-sets-synthesis-test` | Required audit repair: replacement-readiness gate. |

## Originality Notes

- Examples are constructed from small sets and maps to make dependencies visible.
- Mixed problem contexts are original and explicitly name prerequisite concepts.
- Exercises include proof, disproof, repair, and cumulative synthesis with complete solutions.
