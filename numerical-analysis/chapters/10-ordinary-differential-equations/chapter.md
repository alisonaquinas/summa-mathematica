---
title: Ordinary Differential Equations
status: tested
sources:
  - numerical-analysis-repo-derived ch.10
kg_deps:
  def:numerical-analysis-runge-kutta-method:
    - def:numerical-analysis-ordinary-differential-equations
  def:numerical-analysis-stiffness:
    - def:numerical-analysis-ordinary-differential-equations
  def:numerical-analysis-embedded-error-estimate:
    - def:numerical-analysis-runge-kutta-method
  def:numerical-analysis-implicit-step:
    - def:numerical-analysis-stiffness
  def:numerical-analysis-ode-stability-region:
    - def:numerical-analysis-ordinary-differential-equations
  thm:numerical-analysis-ordinary-differential-equations-test:
    - def:numerical-analysis-ordinary-differential-equations
    - def:numerical-analysis-runge-kutta-method
    - def:numerical-analysis-stiffness
    - def:numerical-analysis-embedded-error-estimate
    - def:numerical-analysis-implicit-step
    - def:numerical-analysis-ode-stability-region
exports:
  - def:numerical-analysis-ordinary-differential-equations
  - def:numerical-analysis-runge-kutta-method
  - def:numerical-analysis-stiffness
  - def:numerical-analysis-embedded-error-estimate
  - def:numerical-analysis-implicit-step
  - def:numerical-analysis-ode-stability-region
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

> [!def] Embedded error estimate {#def:numerical-analysis-embedded-error-estimate}
> An embedded error estimate compares two Runge-Kutta approximations of different orders that share stage data to decide acceptance and next step size.

> [!def] Implicit step {#def:numerical-analysis-implicit-step}
> An implicit step defines `y_{n+1}` through an equation involving `f(t_{n+1},y_{n+1})`, usually requiring a nonlinear or linear solve.

> [!def] ODE stability region {#def:numerical-analysis-ode-stability-region}
> An ODE stability region is the set of `z=h lambda` values for which a time-stepping method keeps the scalar test equation from artificial growth.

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

## Teaching Expansion

For `y'=f(t,y)`, explicit Euler is `y_{n+1}=y_n+h f(t_n,y_n)`. Improved Euler and midpoint methods sample an intermediate slope. Classical RK4 uses four stages: `k1=f(t_n,y_n)`, `k2=f(t_n+h/2,y_n+h k1/2)`, `k3=f(t_n+h/2,y_n+h k2/2)`, `k4=f(t_n+h,y_n+h k3)`, then `y_{n+1}=y_n+h(k1+2k2+2k3+k4)/6`.

A step table teaches more than a method name. For `y'=y`, `y(0)=1`, `h=0.1`, Euler gives `y1=1.1`. RK4 gives `1 + 0.1(1 + 2*1.05 + 2*1.0525 + 1.10525)/6 = 1.1051708`, matching `e^0.1` to about seven digits.

Stability is separate from local accuracy. For the test equation `y'=lambda y`, explicit Euler multiplies by `1+h lambda`. If `lambda=-100` and `h=0.05`, the factor is `-4`, so the numerical solution grows in magnitude even though the exact solution decays. Backward Euler gives factor `1/(1-h lambda)`, which is stable for this negative real case but requires solving an implicit equation.

Adaptive methods compare two estimates of different orders from shared stages. If the error estimate is too large, reject the step and retry with smaller `h`; if it is much smaller than tolerance, enlarge `h`. Embedded Runge-Kutta pairs are standard for nonstiff problems. Stiff problems often need implicit Runge-Kutta, backward differentiation formulas, or specialized solvers.

Pseudocode for adaptive stepping:

```text
while t < T:
  compute high-order and low-order estimates over proposed h
  err = scaled norm of their difference
  if err <= tolerance, accept step and advance
  choose next h using safety * h * err^(-1/(order+1))
  if repeated rejections occur, suspect stiffness or bad scaling
```

Multistep methods reuse previous values; they need startup values and have their own stability regions. No ODE answer is complete without naming local error, global error, stability restriction, and how tolerances scale across components.

Embedded-pair accept/reject trace:

| step try | `h` | scaled error estimate | decision | next `h` with safety |
|---:|---:|---:|---|---:|
| 1 | `0.20` | `3.2` | reject | `0.20*0.9*(1/3.2)^(1/5) approx 0.143` |
| 1 retry | `0.143` | `0.62` | accept | `0.143*0.9*(1/0.62)^(1/5) approx 0.141` |
| 2 | `0.141` | `0.08` | accept and enlarge cautiously | cap increase to avoid oscillation |

The local estimate controls proposed steps only. A final answer still needs interval refinement or comparison with a stricter tolerance.

Implicit backward Euler trace for `y'=-50y`, `h=0.1`:

| method | update equation | amplification | result from `y0=1` |
|---|---|---:|---:|
| explicit Euler | `y1=1-5` | `-4` | unstable sign-changing growth |
| backward Euler | `y1=1-5y1` | `1/(1+5)=1/6` | stable decay |

For nonlinear `f`, backward Euler requires solving `G(y1)=y1-y0-h f(t1,y1)=0`, often by Newton iteration. This implicit solve is the cost paid for better stiff stability.

Stability-region practice for explicit Euler:

| `lambda` | `h` | `z=h lambda` | `|1+z|` | verdict |
|---:|---:|---:|---:|---|
| `-10` | `0.1` | `-1` | `0` | stable |
| `-10` | `0.25` | `-2.5` | `1.5` | unstable |
| `-100` | `0.01` | `-1` | `0` | stable but small step |

When accuracy permits `h=0.25` but stability rejects it, the problem is showing stiffness relative to the explicit method.

2026-05-29 ODE solver and stability trace:

| solver evidence | numeric trace | decision | certificate |
|---|---:|---|---|
| Euler on `y'=y`, `h=0.1` | `1.1` versus exact `1.10517` | first-order method visible | one-step local error reported |
| RK4 on same step | `1.1051708` | higher-order slope averaging visible | compare against exact/refined value |
| embedded pair try | scaled error `3.2` | reject step | retry from old state with smaller `h` |
| embedded retry | scaled error `0.62` | accept step | record accepted `h` and next proposal |
| explicit Euler on `lambda=-50`, `h=0.1` | amplification `-4` | unstable | stability region rejects step |
| backward Euler on same test | amplification `1/6` | stable decay | implicit solve cost acknowledged |

The ODE certificate requires both tolerance accounting and stability accounting; local error control alone is not enough for stiff or fast-decay modes.

## Common Failure Mode

The common failure is to tune `h` from local error alone. The repair is to check amplification factors or stability regions, record rejected adaptive steps, and use an implicit method when stiffness dominates.

## Practice Directions

- Work one routine computation with all hypotheses named.
- Work one near-miss where a method assumption fails.
- Include one residual, refinement, perturbation, conditioning, or stability check.
- Explain what the computed answer does and does not prove.

## Replies

To the first objection: a recipe becomes numerical analysis only when the object and hypotheses are visible.

To the second objection: residuals and plots are useful evidence only after scale and conditioning have been stated.

To the third objection: standard algorithms still require an error model and a verification check for the problem at hand.
