---
title: Ordinary Differential Equations
status: tested
sources:
  - numerical-analysis-repo-derived section 10
kg_deps:
  def:numerical-analysis-runge-kutta-method:
    - def:numerical-analysis-ordinary-differential-equations
  def:numerical-analysis-stiffness:
    - def:numerical-analysis-ordinary-differential-equations
  thm:numerical-analysis-ordinary-differential-equations-test:
    - def:numerical-analysis-ordinary-differential-equations
    - def:numerical-analysis-runge-kutta-method
    - def:numerical-analysis-stiffness
exports:
  - def:numerical-analysis-ordinary-differential-equations
  - def:numerical-analysis-runge-kutta-method
  - def:numerical-analysis-stiffness
  - thm:numerical-analysis-ordinary-differential-equations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should an initial value problem be advanced in time while tracking accuracy and stability?

## Objections

One objection says that the method is only a computational recipe, so definitions and hypotheses can wait until after the answer is computed.

Another objection says that a small printed residual or a plausible graph is enough evidence of correctness.

A third objection says that error analysis is optional once a standard algorithm has been selected.

## On The Contrary

Time stepping combines a model, a local update rule, accumulated global error, and a stability restriction.

## Main Answer

> [!def] Explicit Euler method {#def:numerical-analysis-ordinary-differential-equations}
> Explicit Euler advances `y_{n+1}=y_n+h f(t_n,y_n)` for `y'=f(t,y)`.

> [!def] Runge-Kutta method {#def:numerical-analysis-runge-kutta-method}
> A Runge-Kutta method combines several slope evaluations within a step to produce a higher-order update.

> [!def] Stiffness {#def:numerical-analysis-stiffness}
> Stiffness occurs when stability forces steps much smaller than accuracy alone would suggest.

Local truncation error is one-step error from exact starting data. Global error is accumulated error over the interval.
Improved Euler and midpoint methods use additional slope information; classical RK4 uses four stages for fourth-order behavior on smooth nonstiff problems.
On `y'=lambda y`, explicit Euler has amplification factor `1+h lambda`; stability requires this factor to stay in the method's stability region.
Adaptive methods compare embedded estimates or refinements to accept, reject, and resize steps.

### Working Method

1. State the exact mathematical target and the available numerical data.
2. Choose a method whose hypotheses match the target.
3. State the relevant scale: norm, tolerance, step size, mesh, or residual.
4. Carry out the computation while tracking conditioning and stability limits.
5. Verify the result with a residual, perturbation, refinement, or invariant check.

> [!example] One Euler step {#ex:numerical-analysis-euler-step}
> **Problem.** One Euler step.
> **Setup.** Solve `y'=y`, `y(0)=1`, with `h=0.1` for one step.
> **Steps.**
> 1. Compute `y_1=1+0.1*1`.
> 2. The result is `1.1`.
> 3. The exact value is about `1.10517`.
> **Answer.** The one-step error is about `0.00517`.
> **Check.** The method and step are explicit.

> [!example] Euler stability {#ex:numerical-analysis-stability-decay}
> **Problem.** Euler stability.
> **Setup.** Apply Euler to `y'=-50y` with `h=0.1`.
> **Steps.**
> 1. The amplification factor is `1-5=-4`.
> 2. Its magnitude is greater than one.
> 3. The numerical solution grows while the exact solution decays.
> **Answer.** The step is unstable.
> **Check.** The failure is numerical, not an ODE existence failure.

> [!thm] Ordinary Differential Equations Test {#thm:numerical-analysis-ordinary-differential-equations-test}
> A solution using ordinary differential equations is complete when it states the target, names the method, checks the hypotheses, reports the error scale, and verifies the computed result against the original numerical question.
> [!proof]
> The target fixes what the computation is supposed to approximate. The method and hypotheses say when the approximation is legitimate. The error scale prevents unqualified digit claims. The final check connects the computed object back to the original problem rather than to a copied pattern.

## Common Failure Mode

The common failure is to report a number or formula without the assumptions and verification evidence that make it numerically meaningful. The repair is to write the target, method, error scale, and check before interpreting the result.

## Practice Directions

- Work one routine computation with all hypotheses named.
- Work one near-miss where a method assumption fails.
- Include one residual, refinement, perturbation, conditioning, or stability check.
- Explain what the computed answer does and does not prove.

## Replies

To the first objection: a recipe becomes numerical analysis only when the object and hypotheses are visible.

To the second objection: residuals and plots are useful evidence only after scale and conditioning have been stated.

To the third objection: standard algorithms still require an error model and a verification check for the problem at hand.
