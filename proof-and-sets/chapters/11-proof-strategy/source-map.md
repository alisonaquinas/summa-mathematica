# Source Map

- Clean-room source: `proof-and-sets-repo-derived` ch.11.
- Source-note evidence consulted in the parent repository: proof-and-sets coverage notes for proof forms, sets, functions, relations, orders, counting, and cardinality. No external prose was copied or paraphrased into the chapter.

## Load-Bearing Coverage

| Chapter claim | Local anchor | Source role |
|---|---|---|
| Proof strategy starts from statement form and proof obligation. | `def:proof-strategy`; `def:proof-obligation` | Required audit repair: strategy selection. |
| A decision tree routes by universal, conditional, existential, biconditional, equality, containment, induction, disproof, function, relation, and cardinality forms. | `def:strategy-decision-tree`; strategy table | Required audit repair: method selection across proof forms. |
| Fallback strategies are planned switches when a route stalls. | `def:fallback-proof-strategy` | Required audit repair: fallback strategies. |
| Method choice should follow statement form, not topic label. | `thm:statement-form-strategy-principle` | Required audit repair: choose-and-justify method. |
| Examples justify the first legal move before proving. | `ex:direct-or-contrapositive`; `ex:set-equality-routing`; `ex:existence-uniqueness-routing`; `ex:counterexample-routing`; `ex:function-proof-routing` | Required audit repair: original examples. |
| Strategy is complete only when first move, definitions, and original conclusion align. | `thm:first-legal-move-test`; `thm:proof-strategy-test` | Required audit repair: verification gate. |

## Originality Notes

- Examples use small constructed claims chosen to expose method choice.
- The decision table is original synthesis of local chapter dependencies.
- Exercises require classifying proof obligations before proof work.
