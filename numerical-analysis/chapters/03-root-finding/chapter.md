---
title: Root Finding
status: tested
sources:
  - numerical-analysis-repo-derived ch.3
kg_deps:
  def:numerical-analysis-newton-method:
    - def:numerical-analysis-root-finding
  def:numerical-analysis-convergence-order:
    - def:numerical-analysis-root-finding
  def:numerical-analysis-safeguarded-newton:
    - def:numerical-analysis-root-finding
    - def:numerical-analysis-newton-method
  def:numerical-analysis-root-stopping-certificate:
    - def:numerical-analysis-root-finding
  thm:numerical-analysis-root-finding-test:
    - def:numerical-analysis-root-finding
    - def:numerical-analysis-newton-method
    - def:numerical-analysis-convergence-order
    - def:numerical-analysis-safeguarded-newton
    - def:numerical-analysis-root-stopping-certificate
exports:
  - def:numerical-analysis-root-finding
  - def:numerical-analysis-newton-method
  - def:numerical-analysis-convergence-order
  - def:numerical-analysis-safeguarded-newton
  - def:numerical-analysis-root-stopping-certificate
  - thm:numerical-analysis-root-finding-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should one choose and verify an iteration for solving `f(x)=0`?

## Objections

One objection says that the method is only a computational recipe, so definitions and hypotheses can wait until after the answer is computed.

Another objection says that a small printed residual or a plausible graph is enough evidence of correctness.

A third objection says that error analysis is optional once a standard algorithm has been selected.

## On The Contrary

Root-finding methods trade bracketing guarantees, local speed, derivative information, and failure risk.

## Main Answer

> [!def] Bracketing method {#def:numerical-analysis-root-finding}
> A bracketing method maintains an interval on which a continuous function changes sign, preserving at least one root inside.

> [!def] Newton method {#def:numerical-analysis-newton-method}
> Newton's method applies `x_{n+1}=x_n-f(x_n)/f'(x_n)` when the derivative is available and not too small.

> [!def] Order of convergence {#def:numerical-analysis-convergence-order}
> An iteration has order `p` near a root when the next error is approximately a constant times the current error raised to `p`.

> [!def] Safeguarded Newton method {#def:numerical-analysis-safeguarded-newton}
> A safeguarded Newton method proposes a Newton step but falls back to a bracket-preserving step when the derivative, residual, or trial point is unsafe.

> [!def] Root stopping certificate {#def:numerical-analysis-root-stopping-certificate}
> A root stopping certificate combines residual size, step size, bracket width or contraction evidence, and an iteration limit on the scale requested by the problem.

Bisection is linearly convergent but reliable under the sign-change hypothesis; after `n` steps the interval length is `(b-a)/2^n`.
Fixed-point iteration `x_{n+1}=g(x_n)` is locally reliable when `g` maps a neighborhood into itself and has derivative magnitude less than one there.
Newton is locally quadratic for a simple root from a good seed. The secant method avoids derivatives and is usually superlinear but less predictable.
Stopping rules should combine residual, step size, iteration limit, and method-specific guarantees.

### Working Method

1. State the exact mathematical target and the available numerical data.
2. Choose a method whose hypotheses match the target.
3. State the relevant scale: norm, tolerance, step size, mesh, or residual.
4. Carry out the computation while tracking conditioning and stability limits.
5. Verify the result with a residual, perturbation, refinement, or invariant check.

> [!example] Bisection and Newton on `x^2-2` {#ex:numerical-analysis-bisection-newton}
> **Problem.** Bisection and Newton on `x^2-2`.
> **Setup.** Use the bracket `[1,2]` and Newton seed `1.5`.
> **Steps.**
> 1. Bisection midpoint `1.5` gives positive residual, so the new bracket is `[1,1.5]`.
> 2. Newton gives `1.5-0.25/3=1.4166667`.
> 3. A second Newton step gives about `1.4142157`.
> **Answer.** Bisection certifies containment; Newton gives rapid local improvement.
> **Check.** The two methods have different verification evidence.

> [!example] A secant step {#ex:numerical-analysis-secant-update}
> **Problem.** A secant step.
> **Setup.** Use two approximations without evaluating a derivative.
> **Steps.**
> 1. Form the slope through the two recent points.
> 2. Use `x_{n+1}=x_n-f(x_n)(x_n-x_{n-1})/(f(x_n)-f(x_{n-1}))`.
> 3. Reject or safeguard the step if the denominator is too small.
> **Answer.** The secant method is an open method and must be monitored.
> **Check.** Failure conditions are named.

> [!thm] Root Finding Test {#thm:numerical-analysis-root-finding-test}
> A solution using root finding is complete when it states the target, names the method, checks the hypotheses, reports the error scale, and verifies the computed result against the original numerical question.
> [!proof]
> The target fixes what the computation is supposed to approximate. The method and hypotheses say when the approximation is legitimate. The error scale prevents unqualified digit claims. The final check connects the computed object back to the original problem rather than to a copied pattern.

## Teaching Expansion

Root-finding begins with existence evidence. Bisection needs continuity and a sign change. After `n` bisections, interval length is `(b-a)/2^n`, so an interval of length `1` needs `10` bisections to get below `1e-3`. False position keeps the same bracket but uses a secant intercept; it can stagnate, so reliable solvers use safeguards.

Fixed-point iteration must be checked as a contraction, not only tried. If `g` maps an interval into itself and `|g'(x)| <= L < 1` there, then the iteration converges and the error can be estimated from successive iterates. Without this check, a rearrangement of the same equation can diverge.

Newton is locally quadratic for a simple root when the derivative is nonzero and the start is close enough. It can fail from a poor start, a small derivative, or a step outside the trusted region. For a multiple root such as `(x-1)^2`, ordinary Newton converges only linearly; if the multiplicity `m` is known, `x_{n+1}=x_n - m f(x_n)/f'(x_n)` repairs the local order.

Pseudocode for safeguarded Newton:

```text
start with bracket [a,b] and trial x inside it
propose y = x - f(x) / f'(x)
if derivative unsafe or y outside [a,b], set y = (a+b)/2
replace the endpoint with the same sign as f(y)
stop only when residual, step, and bracket width meet requested scales
```

Worked comparison for `x^2-2`: bisection on `[1,2]` gives midpoint `1.5` and bracket `[1,1.5]`; the next midpoint is `1.25`, so bracket `[1.25,1.5]`. Newton from `1.5` gives `1.4166667`, then about `1.4142157`. Bisection supplies a certificate; Newton supplies fast local digits.

Iteration trace for `f(x)=x^2-2`:

| step | bisection bracket | midpoint | Newton iterate from `1.5` | evidence |
|---:|---|---:|---:|---|
| 0 | `[1,2]` |  | `1.5000000` | sign change and seed |
| 1 | `[1,1.5]` | `1.5000000` | `1.4166667` | bracket halves; Newton residual drops |
| 2 | `[1.25,1.5]` | `1.2500000` | `1.4142157` | bisection still certified |
| 3 | `[1.375,1.5]` | `1.3750000` | `1.4142136` | Newton near machine-scale residual |

Failure and repair trace for `f(x)=x^3-2x+2` from `x0=0`:

| step | ordinary Newton | issue | safeguarded action |
|---:|---:|---|---|
| 0 | `0` | derivative `-2`, step to `1` | allowed if bracketed |
| 1 | `1` | derivative `1`, step to `-1` | leaves trusted interval |
| 2 | `-1` | derivative `1`, step to `0` | cycle risk |
| repair |  | no monotone progress | use bracket or damp step |

Method choice is evidence choice. Bisection gives containment, fixed point needs contraction, Newton needs a good local model, and secant needs denominator and progress checks.

2026-05-29 stopping-certificate trace:

| method | numeric state | certificate supplied | certificate missing if omitted |
|---|---|---|---|
| bisection | bracket `[1.375,1.5]` after three displayed steps | root contained and width is `0.125` | no fast local digit claim |
| Newton | iterate `1.4142136` for `x^2-2` | residual and step have collapsed locally | no global containment from this alone |
| fixed point | `\|g'\| <= 0.6` on invariant interval | contraction and unique fixed point | no guarantee for an arbitrary rearrangement |
| safeguarded Newton | trial step leaves trusted interval | fallback bisection preserves bracket | avoids cycling trace shown above |

A root is accepted only when the method's certificate matches the user's tolerance: bracket width for bracketing, residual plus step for Newton-like methods, and contraction evidence for fixed-point iteration.

## Common Failure Mode

The common failure is to stop when two iterates look close but residual or bracket evidence is missing. The repair is to record residual, step, and a method-specific certificate before claiming a root.

## Practice Directions

- Work one routine computation with all hypotheses named.
- Work one near-miss where a method assumption fails.
- Include one residual, refinement, perturbation, conditioning, or stability check.
- Explain what the computed answer does and does not prove.

## Replies

To the first objection: a recipe becomes numerical analysis only when the object and hypotheses are visible.

To the second objection: residuals and plots are useful evidence only after scale and conditioning have been stated.

To the third objection: standard algorithms still require an error model and a verification check for the problem at hand.
