---
title: Conditioning And Stability
status: tested
sources:
  - numerical-analysis-repo-derived ch.2
kg_deps:
  def:numerical-analysis-algorithmic-stability:
    - def:numerical-analysis-conditioning-and-stability
  def:numerical-analysis-forward-backward-error:
    - def:numerical-analysis-conditioning-and-stability
  def:numerical-analysis-normwise-residual-warning:
    - def:numerical-analysis-forward-backward-error
  def:numerical-analysis-unstable-formula:
    - def:numerical-analysis-algorithmic-stability
  thm:numerical-analysis-conditioning-and-stability-test:
    - def:numerical-analysis-conditioning-and-stability
    - def:numerical-analysis-algorithmic-stability
    - def:numerical-analysis-forward-backward-error
    - def:numerical-analysis-normwise-residual-warning
    - def:numerical-analysis-unstable-formula
exports:
  - def:numerical-analysis-conditioning-and-stability
  - def:numerical-analysis-algorithmic-stability
  - def:numerical-analysis-forward-backward-error
  - def:numerical-analysis-normwise-residual-warning
  - def:numerical-analysis-unstable-formula
  - thm:numerical-analysis-conditioning-and-stability-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can one tell whether numerical error comes from the problem itself or from the algorithm used to solve it?

## Objections

One objection says that the method is only a computational recipe, so definitions and hypotheses can wait until after the answer is computed.

Another objection says that a small printed residual or a plausible graph is enough evidence of correctness.

A third objection says that error analysis is optional once a standard algorithm has been selected.

## On The Contrary

A problem may be sensitive even for a stable algorithm, and an unstable algorithm may damage a well-conditioned problem.

## Main Answer

> [!def] Conditioning {#def:numerical-analysis-conditioning-and-stability}
> Conditioning measures how much the exact solution changes when the exact input data are perturbed.

> [!def] Algorithmic stability {#def:numerical-analysis-algorithmic-stability}
> Algorithmic stability measures whether the algorithm controls the propagation of rounding and intermediate errors.

> [!def] Forward and backward error {#def:numerical-analysis-forward-backward-error}
> Forward error compares computed and exact answers; backward error asks how much the input must be changed to make the computed answer exact.

> [!def] Normwise residual warning {#def:numerical-analysis-normwise-residual-warning}
> A normwise residual warning reports residual scale together with a condition estimate before translating residual evidence into possible solution error.

> [!def] Unstable formula {#def:numerical-analysis-unstable-formula}
> An unstable formula is an algebraically valid expression whose floating-point evaluation introduces avoidable amplification or cancellation compared with an equivalent stable expression.

For a scalar map `y=f(x)`, a relative condition number often has the form `|x f'(x)/f(x)|` when the expression is meaningful.
For `Ax=b`, a small residual does not by itself guarantee a small solution error; conditioning controls how residual scale can become forward-error scale.
Backward stability is valuable because it says the algorithm solved a nearby problem. It does not remove the sensitivity of the exact problem.
Every error statement needs a norm, unit, or relative scale.

### Working Method

1. State the exact mathematical target and the available numerical data.
2. Choose a method whose hypotheses match the target.
3. State the relevant scale: norm, tolerance, step size, mesh, or residual.
4. Carry out the computation while tracking conditioning and stability limits.
5. Verify the result with a residual, perturbation, refinement, or invariant check.

> [!example] An ill-conditioned difference {#ex:numerical-analysis-ill-conditioned-difference}
> **Problem.** An ill-conditioned difference.
> **Setup.** Compute `x-y` when `x=1.000001` and `y=1.000000`.
> **Steps.**
> 1. The exact output is `1e-6`.
> 2. A perturbation of `1e-9` in either input changes the result by about `0.1%`.
> 3. The formula is exact, but the problem is sensitive near `x=y`.
> **Answer.** The problem is ill-conditioned near cancellation.
> **Check.** This is data sensitivity, not an algorithmic instability claim.

> [!example] Residual and condition number {#ex:numerical-analysis-residual-condition}
> **Problem.** Residual and condition number.
> **Setup.** A linear solve has relative residual `1e-12` and estimated condition number `1e8`.
> **Steps.**
> 1. Multiply scales to estimate possible forward-error amplification.
> 2. The rough scale is `1e-4`.
> 3. The residual is reassuring but does not prove all digits of the solution.
> **Answer.** Residual and conditioning must be read together.
> **Check.** The norm and amplification scale are explicit.

> [!thm] Conditioning And Stability Test {#thm:numerical-analysis-conditioning-and-stability-test}
> A solution using conditioning and stability is complete when it states the target, names the method, checks the hypotheses, reports the error scale, and verifies the computed result against the original numerical question.
> [!proof]
> The target fixes what the computation is supposed to approximate. The method and hypotheses say when the approximation is legitimate. The error scale prevents unqualified digit claims. The final check connects the computed object back to the original problem rather than to a copied pattern.

## Teaching Expansion

Conditioning asks how much the exact answer changes under small input changes. Stability asks whether the algorithm behaves like the exact problem with small input changes. These are independent questions. A stable subtraction can still lose all reliable relative digits in `x-y` when the data nearly agree, because the problem itself is sensitive. A well-conditioned expression can also be damaged by a poor formula, such as `sqrt(x+1)-sqrt(x)` for large `x`; the stable rewrite is `1/(sqrt(x+1)+sqrt(x))`.

For linear systems, residuals need a condition number. If `r=b-A xhat`, then `xhat` exactly solves `A x = b-r`. This is backward evidence. A forward warning is roughly `cond(A) * ||r||/||b||`. Thus `||r||/||b||=1e-8` means different things for `cond(A)=10` and `cond(A)=1e8`: the first suggests about `1e-7` relative solution uncertainty, while the second can allow order-one solution error.

Pseudocode for diagnosis:

```text
compute xhat and residual r
estimate backward error eta = ||r|| / (||A|| ||xhat|| + ||b||)
estimate or bound condition number kappa
report forward warning kappa * eta
separately state whether chosen algorithm is known to be backward stable
```

Example contrast: solving a Hilbert-like system by a backward stable method may have tiny backward error but poor coefficients because the matrix is ill-conditioned. Solving a benign least-squares problem by normal equations may introduce avoidable instability because forming `A^T A` squares the condition number. Good interpretation requires both parts: what the problem permits and what the algorithm adds.

Worked normwise comparison:

| case | `||r||/||b||` | `kappa(A)` | forward warning `kappa(A)||r||/||b||` | interpretation |
|---|---:|---:|---:|---|
| well conditioned | `1e-10` | `20` | `2e-9` | residual supports many digits |
| ill conditioned | `1e-10` | `5e8` | `5e-2` | residual alone overstates accuracy |

Same residual, different problem conditioning. The algorithm may have produced a small backward error in both cases, but the second problem can still lose coefficient accuracy.

Same problem, different formula:

| target | input | unstable expression | stable expression |
|---|---:|---:|---:|
| `sqrt(x+1)-sqrt(x)` | `x=1e8` | subtracts two numbers near `10000` | `1/(sqrt(x+1)+sqrt(x))` |
| expected scale |  | about `5e-5` after cancellation | about `5e-5` without cancellation |

The stable formula does not improve conditioning of the exact target. It removes avoidable algorithmic damage.

2026-05-29 audit diagnostic table:

| question | numerical evidence | conclusion | required stop before claiming digits |
|---|---:|---|---|
| Is the problem sensitive? | `kappa(A)=5e8` | yes, small residual can become `5e-2` forward warning | report conditioning with the residual |
| Is the algorithm stable? | residual is backward evidence for `b-r` | possibly, but not enough for forward accuracy | state backward and forward scales separately |
| Is the formula avoidably unstable? | `sqrt(1e8+1)-sqrt(1e8)` subtracts close values | yes, use rationalized form | compare against stable expression |
| Is the residual meaningful? | same `1e-10` residual under `kappa=20` and `5e8` | meaning changes by problem | do not use residual alone as a certificate |

The stopping certificate for this chapter is interpretive: a solve is not reported until residual, condition estimate, norm, and algorithmic-stability claim are all present.

## Common Failure Mode

The common failure is to treat small residual as a small forward error. The repair is to state the norm, estimate conditioning, and then decide whether the algorithm or the problem is responsible for the observed risk.

## Practice Directions

- Work one routine computation with all hypotheses named.
- Work one near-miss where a method assumption fails.
- Include one residual, refinement, perturbation, conditioning, or stability check.
- Explain what the computed answer does and does not prove.

## Replies

To the first objection: a recipe becomes numerical analysis only when the object and hypotheses are visible.

To the second objection: residuals and plots are useful evidence only after scale and conditioning have been stated.

To the third objection: standard algorithms still require an error model and a verification check for the problem at hand.
