# Source Map

## Load-Bearing Sources

| Key | Role | Rights class | Use |
|---|---|---|---|
| `calculus-sequence-repo-derived` | conceptual-spine | repo-derived | Supplies the repository-owned scope intent for the Calculus Sequence book and the `Change And Limits` chapter. |
| `openstax-calculus-volume-1` | boundary-check | open textbook reference | Checked against the local source manifest entry `sources/source-pdf-manifest.json` and local cache `sources/calculus/pdf/calculus-volume-1-openstax.pdf` for Chapter 2 coverage: secant slopes, limit notation, numerical and graphical limit estimates, one-sided limits, infinite limits, and removable discontinuities. |
| `openstax-calculus-web` | structure-check | web structure reference | Checked against `sources/web-source-manifest.json` for the OpenStax Calculus Volumes 1-3 landing-page family and section-routing context. |

## Non-Source Repo Artifacts Consulted

| Artifact | Use |
|---|---|
| `obsidian-llm-wiki/audits/calculus-sequence/chapters/01-change-and-limits.md` | Audit failure statement and acceptance criteria. |
| `summa-mathematica/calculus-sequence/coverage-matrix.yaml` | Book topic accounting and target anchor registration. |
| `summa-mathematica/number-theory/chapters/03-primes/source-map.md` | Local source-map structure and remediation style. |

## Fact Inventory

| Topic | Chapter treatment | Evidence anchors |
|---|---|---|
| Average rate of change | Defines average rate as `(f(b)-f(a))/(b-a)` and identifies it with the secant slope. | `def:calculus-sequence-average-rate-of-change` |
| Limit intuition and notation | Defines `lim_{x -> a} f(x)=L` as nearby-output behavior with `x != a`; separates the limit from `f(a)`. | `def:calculus-sequence-limit` |
| Numerical evidence | Uses tables near `x=1` and `x=2` to estimate limiting behavior without treating samples as proof. | `def:calculus-sequence-limit`, `ex:limit-hole-three-views` |
| Graphical evidence | Describes a line with a missing point and a piecewise jump to distinguish visual limit behavior. | `def:calculus-sequence-removable-hole`, `ex:one-sided-jump-failure` |
| Algebraic evidence | Factors removable expressions and rationalizes a radical quotient, preserving the `x != a` condition. | `ex:limit-hole-three-views` |
| One-sided limits | Defines left- and right-hand limits and proves the equality test for a two-sided limit. | `def:calculus-sequence-one-sided-limit`, `thm:calculus-sequence-one-sided-test` |
| Infinite limits | Defines positive and negative infinite limits as unbounded behavior, not real-valued limits. | `def:calculus-sequence-infinite-limit` |
| Failure modes | Separates removable holes, jumps, positive infinite behavior, signed blow-up, and oscillation. | `def:calculus-sequence-removable-hole`, `def:calculus-sequence-infinite-limit`, `thm:calculus-sequence-change-and-limits-test` |
| Exercises and solutions | Adds routine, conceptual, derivation, synthesis, and error-diagnosis exercises tied to limits and change. | `exr:average-rate-quadratic`, `exr:limit-factor-hole`, `exr:function-value-vs-limit`, `exr:one-sided-test-explain`, `exr:classify-limit-failures`, `exr:cancel-at-hole-error` |

## Clean-Room Note

The chapter was drafted in original prose from repository-owned scope notes,
local Summa remediation patterns, and standard calculus facts. The OpenStax
cache and manifests were used only to verify topic coverage and section
alignment; external textbook prose was not copied or paraphrased.
