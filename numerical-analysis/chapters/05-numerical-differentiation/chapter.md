---
title: Numerical Differentiation
status: tested
sources:
  - numerical-analysis-repo-derived ch.5
kg_deps:
  def:numerical-analysis-central-difference:
    - def:numerical-analysis-numerical-differentiation
  def:numerical-analysis-richardson-extrapolation:
    - def:numerical-analysis-numerical-differentiation
  def:numerical-analysis-differentiation-step-scan:
    - def:numerical-analysis-numerical-differentiation
  def:numerical-analysis-differentiation-noise-floor:
    - def:numerical-analysis-differentiation-step-scan
  thm:numerical-analysis-numerical-differentiation-test:
    - def:numerical-analysis-numerical-differentiation
    - def:numerical-analysis-central-difference
    - def:numerical-analysis-richardson-extrapolation
    - def:numerical-analysis-differentiation-step-scan
    - def:numerical-analysis-differentiation-noise-floor
exports:
  - def:numerical-analysis-numerical-differentiation
  - def:numerical-analysis-central-difference
  - def:numerical-analysis-richardson-extrapolation
  - def:numerical-analysis-differentiation-step-scan
  - def:numerical-analysis-differentiation-noise-floor
  - thm:numerical-analysis-numerical-differentiation-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should derivatives be approximated from nearby values while balancing truncation and roundoff error?

## Objections

One objection says that the method is only a computational recipe, so definitions and hypotheses can wait until after the answer is computed.

Another objection says that a small printed residual or a plausible graph is enough evidence of correctness.

A third objection says that error analysis is optional once a standard algorithm has been selected.

## On The Contrary

Difference quotients improve as Taylor truncation decreases, but finite-precision subtraction and division by small steps amplify roundoff.

## Main Answer

> [!def] Forward difference {#def:numerical-analysis-numerical-differentiation}
> The forward difference `(f(x+h)-f(x))/h` has first-order truncation error for smooth functions.

> [!def] Central difference {#def:numerical-analysis-central-difference}
> The central difference `(f(x+h)-f(x-h))/(2h)` has second-order truncation error for smooth functions.

> [!def] Richardson extrapolation {#def:numerical-analysis-richardson-extrapolation}
> Richardson extrapolation combines approximations at related step sizes to cancel a known leading error term.

> [!def] Differentiation step scan {#def:numerical-analysis-differentiation-step-scan}
> A differentiation step scan computes derivative estimates over decreasing step sizes to locate the asymptotic range, plateau, and roundoff or noise deterioration.

> [!def] Differentiation noise floor {#def:numerical-analysis-differentiation-noise-floor}
> The differentiation noise floor is the error scale below which smaller steps mostly amplify measurement noise or roundoff instead of improving the derivative estimate.

Taylor expansion gives the forward and backward formulas and shows their first-order truncation error.
Symmetric subtraction cancels the first-order term and gives the central difference its second-order behavior.
A simple total-error model is `C_1 h^p + C_2 u/h`, where the first term is truncation and the second is roundoff amplification.
Richardson extrapolation uses `D(h)=D+c h^p+...` to remove the leading term when the asymptotic model is valid.

### Working Method

1. State the exact mathematical target and the available numerical data.
2. Choose a method whose hypotheses match the target.
3. State the relevant scale: norm, tolerance, step size, mesh, or residual.
4. Carry out the computation while tracking conditioning and stability limits.
5. Verify the result with a residual, perturbation, refinement, or invariant check.

> [!example] Central difference for sine {#ex:numerical-analysis-central-sine}
> **Problem.** Central difference for sine.
> **Setup.** Approximate `d/dx sin x` at zero with `h=0.1`.
> **Steps.**
> 1. Compute `(sin(0.1)-sin(-0.1))/0.2`.
> 2. This equals `sin(0.1)/0.1`.
> 3. The value is about `0.998334`.
> **Answer.** The estimate is close to the exact derivative `1`.
> **Check.** Halving `h` should reduce truncation by about four until roundoff dominates.

> [!example] Richardson correction {#ex:numerical-analysis-richardson}
> **Problem.** Richardson correction.
> **Setup.** Suppose central estimates are `D(h)=1.0100` and `D(h/2)=1.0025`.
> **Steps.**
> 1. Use order `p=2` because central differences have leading error proportional to `h^2`.
> 2. Combine the two estimates as `(4D(h/2)-D(h))/3` to cancel that leading term.
> 3. Substitute the numbers: `(4*1.0025-1.0100)/3=1.0000`.
> **Answer.** The leading second-order error cancels.
> **Check.** The check depends on the assumed expansion.

> [!thm] Numerical Differentiation Test {#thm:numerical-analysis-numerical-differentiation-test}
> A solution using numerical differentiation is complete when it states the target, names the method, checks the hypotheses, reports the error scale, and verifies the computed result against the original numerical question.
> [!proof]
> The target fixes what the computation is supposed to approximate. The method and hypotheses say when the approximation is legitimate. The error scale prevents unqualified digit claims. The final check connects the computed object back to the original problem rather than to a copied pattern.

## Teaching Expansion

Finite-difference formulas come from Taylor expansion. `f(x+h)=f(x)+h f'(x)+h^2 f''(x)/2+...`, so the forward difference is `f'(x)+h f''(x)/2+O(h^2)`. Subtracting `f(x-h)` from `f(x+h)` cancels even terms and gives the central difference `f'(x)+h^2 f'''(x)/6+O(h^4)`.

Endpoint formulas are not optional in tabulated data. At a left endpoint, a second-order one-sided stencil is `(-3f(x)+4f(x+h)-f(x+2h))/(2h)`. Nonuniform stencils are found by solving moment equations so the formula differentiates constants, linears, and other low-degree polynomials correctly.

The useful error model is `C1 h^p + C2 u/h`, or `C1 h^p + noise/h` for measured data. The truncation term decreases as `h` shrinks; roundoff and noise grow because subtraction error is divided by `h`. A step scan should improve, plateau, then deteriorate. The plateau is more trustworthy than the smallest step.

Pseudocode for step selection:

```text
choose h values decreasing by factor 2
compute the derivative estimate at each h
look for predicted order before the plateau
avoid values after estimates begin oscillating or growing
use Richardson only inside the asymptotic smooth range
```

Worked Richardson check: if central estimates for `sin'(0)` are `D(0.2)=0.993347` and `D(0.1)=0.998334`, then `(4D(0.1)-D(0.2))/3 approx 0.999996`. The improvement is justified because the function is smooth and the central-difference leading error is proportional to `h^2`.

Observed step scan for `sin'(0)=1` with central differences:

| `h` | estimate `sin(h)/h` | absolute error | reading |
|---:|---:|---:|---|
| `0.4` | `0.973546` | `2.65e-2` | truncation visible |
| `0.2` | `0.993347` | `6.65e-3` | error about four times smaller |
| `0.1` | `0.998334` | `1.67e-3` | second-order pattern |
| `0.05` | `0.999583` | `4.17e-4` | still asymptotic |

If samples carry noise of size `1e-5`, then the central quotient can inherit about `1e-5/h` derivative noise. At `h=0.05` that is `2e-4`, already comparable with the truncation error. A smaller step may look more precise while being less reliable.

Endpoint stencil trace at `x0`:

| condition matched | stencil `(-3f0+4f1-f2)/(2h)` |
|---|---|
| constant data | numerator `-3+4-1=0` |
| linear data `x` | numerator `0+4h-2h=2h` |
| derivative returned | `(2h)/(2h)=1` |

The moment checks explain the coefficients and protect against copying a stencil outside its grid assumptions.

2026-05-29 roundoff and noise scan:

| `h` | central estimate | truncation reading | noise scale if samples have `1e-5` error |
|---:|---:|---|---:|
| `0.2` | `0.993347` | second-order range starting | `5.0e-5` |
| `0.1` | `0.998334` | error about quartered | `1.0e-4` |
| `0.05` | `0.999583` | still improves | `2.0e-4` |
| `0.025` | near plateau expected | roundoff/noise starts competing | `4.0e-4` |

The stopping certificate is a plateau, not the smallest `h`: accept a derivative estimate only after observed order, roundoff trend, and measurement-noise amplification have been checked together.

## Common Failure Mode

The common failure is to choose the smallest available `h`. The repair is to run a step scan, identify an asymptotic plateau, and stop before roundoff or measurement noise dominates.

## Practice Directions

- Work one routine computation with all hypotheses named.
- Work one near-miss where a method assumption fails.
- Include one residual, refinement, perturbation, conditioning, or stability check.
- Explain what the computed answer does and does not prove.

## Replies

To the first objection: a recipe becomes numerical analysis only when the object and hypotheses are visible.

To the second objection: residuals and plots are useful evidence only after scale and conditioning have been stated.

To the third objection: standard algorithms still require an error model and a verification check for the problem at hand.
