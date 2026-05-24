# Source Map

## Sources Used For Drafting

| Source key | Role | Rights class | Use |
|---|---|---|---|
| `calculus-sequence-repo-derived` | conceptual-spine | repo-derived | Supplies repository-owned teaching scope for derivative applications in the Calculus Sequence book. |

No external prose, example sequence, exercise shape, or numeric setup was used
for drafting. Standard calculus topic boundaries were checked only at the
level of scope: extrema, Mean Value Theorem use, monotonicity, concavity,
optimization, linearization and differentials, related rates, Newton's method,
and L'Hopital's rule.

## Non-Source Repo Artifacts Consulted

| Artifact | Use |
|---|---|
| `summa-mathematica/calculus-sequence/book.json` | Confirmed manifest slug `05-applications-of-derivatives`. |
| `summa-mathematica/calculus-sequence/chapters/03-derivative-meaning/chapter.md` | Checked local notation for derivative meaning and tangent-line approximation. |
| `summa-mathematica/calculus-sequence/chapters/04-derivative-rules/chapter.md` | Checked local rule names and implicit-differentiation dependency. |
| `summa-mathematica/calculus-sequence/coverage-matrix.yaml` | Registered expanded chapter coverage targets. |
| `obsidian-llm-wiki/audits/calculus-sequence/chapters/05-applications-of-derivatives.md` | Used audit failure statement and acceptance criteria. |

## Fact Inventory

| Topic | Claim in chapter | Anchor |
|---|---|---|
| Derivative applications | Derivative information answers behavior, estimation, and modeling questions only with domain, units, and hypotheses visible. | `def:calculus-sequence-applications-of-derivatives` |
| Critical numbers | Candidates occur where `f'=0` or `f'` does not exist while `f` is defined. | `def:calculus-sequence-critical-number` |
| Absolute extrema | On a continuous closed interval, compare endpoints and interior critical numbers. | `thm:calculus-sequence-extreme-value-method` |
| Monotonicity | Signs of `f'` on intervals determine increasing/decreasing behavior through MVT reasoning. | `thm:calculus-sequence-monotonicity-concavity-test` |
| Concavity | Signs of `f''` determine concavity; concavity changes identify inflection points on the graph. | `thm:calculus-sequence-monotonicity-concavity-test` |
| Optimization | Applied optimization requires variables, constraint, one-variable objective, feasible domain, and units. | `def:calculus-sequence-optimization-model` |
| Linearization | `L(x)=f(a)+f'(a)(x-a)` and `dy approx f'(a)dx` are local estimates. | `def:calculus-sequence-linearization` |
| Related rates | Differentiate the symbolic relation with respect to time before substituting instant values. | `def:calculus-sequence-related-rates-model` |
| Newton method | Tangent-line iteration requires nonzero derivative and local caution. | `thm:calculus-sequence-applications-of-derivatives-test` |
| L'Hopital's rule | Applies only after checking an indeterminate quotient form and differentiability hypotheses. | `thm:calculus-sequence-applications-of-derivatives-test` |

## Original Example Inventory

| Example | Originality note |
|---|---|
| `ex:applications-curve-sketch` | Repository-authored quartic sign-chart example. |
| `ex:applications-closed-interval` | Repository-authored cubic closed-interval comparison. |
| `ex:applications-fence-optimization` | Repository-authored river-fence model with local numeric setup. |
| `ex:applications-linearization` | Repository-authored square-root estimate. |
| `ex:applications-related-rates` | Repository-authored ladder-rate setup with local numeric choices. |
| `ex:applications-newton-lhopital` | Repository-authored paired Newton/L'Hopital scope check. |
