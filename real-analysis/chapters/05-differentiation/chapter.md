---
title: Differentiation
status: tested
sources:
- real-analysis-repo-derived §5
kg_deps:
  def:real-analysis-differentiation: []
  def:real-analysis-differentiation-local-linear: []
  def:real-analysis-differentiation-taylor: []
  def:real-analysis-differentiation-critical: []
  thm:real-analysis-differentiation-mvt:
  - def:real-analysis-differentiation
  - def:real-analysis-differentiation-local-linear
  thm:real-analysis-differentiation-rolle:
  - def:real-analysis-differentiation
  - def:real-analysis-differentiation-local-linear
  thm:real-analysis-differentiation-estimates:
  - def:real-analysis-differentiation
  - def:real-analysis-differentiation-local-linear
  thm:real-analysis-differentiation-taylor:
  - def:real-analysis-differentiation
  - def:real-analysis-differentiation-local-linear
exports:
- def:real-analysis-differentiation
- def:real-analysis-differentiation-local-linear
- def:real-analysis-differentiation-taylor
- def:real-analysis-differentiation-critical
- thm:real-analysis-differentiation-mvt
- thm:real-analysis-differentiation-rolle
- thm:real-analysis-differentiation-estimates
- thm:real-analysis-differentiation-taylor
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does the derivative connect local linear behavior with global estimates?

## Topic-Specific Objections

1. A derivative formula is enough without checking the point or interval.
2. The mean value theorem applies on any open set.
3. Taylor polynomials are equal to the function without a remainder term.

## On The Contrary

A replacement-quality chapter must show the proof route, the hypothesis ledger, the worked method, and the boundary failure. A theorem name alone is not instruction.

## Main Answer

> [!def] Derivative {#def:real-analysis-differentiation}
> f'(a) is the limit of (f(a+h)-f(a))/h as h -> 0, when that limit exists.

> [!def] Local linear approximation {#def:real-analysis-differentiation-local-linear}
> Differentiability at a means f(a+h)=f(a)+f'(a)h+r(h) with r(h)/h -> 0.

> [!def] Taylor remainder {#def:real-analysis-differentiation-taylor}
> A Taylor formula is a polynomial approximation plus a controlled remainder term.

> [!def] Critical point {#def:real-analysis-differentiation-critical}
> An interior point is critical when f'(c)=0 or the derivative fails to exist.

### Derivative As Approximation

Differentiability is stronger than continuity because it gives a best linear first-order model. The error must be small compared with h, not merely small.

### Rolle To MVT

The mean value theorem is not a black box. It rests on compactness for extrema, interior derivative behavior at extrema, and a secant-line subtraction trick.

### Global Consequences

Derivative sign and size control monotonicity, Lipschitz estimates, and uniqueness arguments. The theorem is global only because the hypotheses cover the closed interval and its interior.

### Taylor Boundaries

Taylor work is incomplete without a remainder. The useful question is not only what polynomial appears, but which derivative bound makes the remainder small.

### Proof Ladders

> [!thm] Mean value theorem {#thm:real-analysis-differentiation-mvt}
> If f is continuous on [a,b] and differentiable on (a,b), then f(b)-f(a)=f'(c)(b-a) for some c in (a,b).
> [!proof]
> 1. First prove Rolle's theorem by applying EVT to get an interior extremum when endpoints match.
> 2. At an interior extremum, the derivative is 0 by comparing one-sided difference quotients.
> 3. Subtract the secant line from f to reduce MVT to Rolle.
> 4. Solve the resulting derivative equation for the secant slope.

> [!thm] Rolle theorem {#thm:real-analysis-differentiation-rolle}
> If f(a)=f(b), f is continuous on [a,b], and differentiable on (a,b), then f'(c)=0 for some c in (a,b).
> [!proof]
> 1. EVT gives a maximum and minimum.
> 2. If both occur only at endpoints, equal endpoint values force f constant.
> 3. Otherwise an interior extremum exists.
> 4. Difference quotients from left and right force derivative 0.

> [!thm] Derivative estimate {#thm:real-analysis-differentiation-estimates}
> If |f'| <= M on an interval, then |f(x)-f(y)| <= M|x-y|.
> [!proof]
> 1. Apply MVT on the interval between x and y.
> 2. The difference quotient equals f'(c).
> 3. Take absolute values.
> 4. Insert the derivative bound.

> [!thm] Taylor theorem with remainder {#thm:real-analysis-differentiation-taylor}
> Under enough derivatives, f is a Taylor polynomial plus a remainder controlled by a higher derivative.
> [!proof]
> 1. Subtract the Taylor polynomial and impose zero derivatives at the base point.
> 2. Apply Rolle repeatedly to the error function.
> 3. The last derivative controls the error.
> 4. State the exact remainder form before using an estimate.

## Worked Examples

> [!example] Use MVT to bound |sin x - sin y|. {#ex:05-differentiation-1}
> **Problem.** Use MVT to bound |sin x - sin y|.
> **Setup.** Derivative of sin is cos.
> **Steps.**
> 1. On the interval between x and y, sin is continuous and differentiable.
> 2. MVT gives sin x - sin y = cos(c)(x-y).
> 3. |cos(c)| <= 1.
> 4. Therefore |sin x - sin y| <= |x-y|.
> **Answer.** sin is 1-Lipschitz on R.
> **Check.** MVT converts derivative bound to function bound.

> [!example] Show |x| is not differentiable at 0. {#ex:05-differentiation-2}
> **Problem.** Show |x| is not differentiable at 0.
> **Setup.** Compare one-sided difference quotients.
> **Steps.**
> 1. For h>0, (|h|-0)/h = 1.
> 2. For h<0, (|h|-0)/h = -1.
> 3. The two-sided limit does not exist.
> **Answer.** |x| has no derivative at 0.
> **Check.** Continuity does not imply differentiability.

> [!example] Prove x^3 is increasing on R. {#ex:05-differentiation-3}
> **Problem.** Prove x^3 is increasing on R.
> **Setup.** Use derivative sign plus MVT.
> **Steps.**
> 1. For x<y, MVT gives y^3-x^3 = 3c^2(y-x).
> 2. This is nonnegative.
> 3. A direct factorization shows strict positivity for x<y.
> 4. Thus the function is strictly increasing.
> **Answer.** x^3 is strictly increasing.
> **Check.** Derivative nonnegative alone may need extra reasoning for strictness.

> [!example] Estimate e^x near 0 with Taylor's theorem. {#ex:05-differentiation-4}
> **Problem.** Estimate e^x near 0 with Taylor's theorem.
> **Setup.** Use second-order expansion and remainder.
> **Steps.**
> 1. e^x = 1+x+x^2 e^c/2 for some c between 0 and x.
> 2. If |x| <= 1, then e^c <= e.
> 3. The error after 1+x is at most e x^2/2.
> 4. This gives a quantitative approximation.
> **Answer.** e^x = 1+x+O(x^2) near 0.
> **Check.** The remainder bound is the teaching target.

## Theorem Selection And Boundary Checks

Before applying a theorem, record the object, domain, convergence mode, size bound, and target conclusion. Then remove one hypothesis and name the standard failure mode. If the failure mode matches the problem, the theorem has not been earned.

## Exercise Set

1. **routine.** Prove that differentiability at a point implies continuity at that same point.
   **Solution.** Write f(a+h)-f(a)=h times the difference quotient. The quotient tends to f'(a), hence stays bounded near h=0, and multiplication by h forces f(a+h)-f(a) to tend to 0.
2. **routine.** State all hypotheses of Rolle's theorem and explain where each is used.
   **Solution.** Continuity on [a,b], differentiability on (a,b), and equal endpoint values.
3. **medium.** Use MVT to prove |cos x - cos y| <= |x-y|.
   **Solution.** Apply the mean value theorem to cos on the interval between x and y. Then cos x - cos y = -sin(c)(x-y) for some c, and |sin(c)| <= 1 gives the estimate.
4. **medium.** Show that f'=0 on an interval implies f is constant on that interval.
   **Solution.** For any x<y in the interval, the mean value theorem gives f(y)-f(x)=f'(c)(y-x) for some c between them. Since f'(c)=0, all values are equal.
5. **medium.** Explain why MVT can fail without continuity at an endpoint.
   **Solution.** A jump at an endpoint can make the secant slope unrelated to interior derivatives.
6. **challenge.** Prove the interior extremum derivative test from one-sided quotient inequalities.
   **Solution.** Use nonnegative and nonpositive one-sided difference quotient inequalities.
7. **challenge.** Use Taylor theorem to bound |sin x - x| for |x| <= 1.
   **Solution.** Taylor with third derivative bounded by 1 gives error at most |x|^3/6.
8. **challenge.** Give a differentiable function whose derivative is not continuous.
   **Solution.** x^2 sin(1/x^2) at x != 0 and 0 at x=0 works with derivative oscillation.

## Replies

Reply to objection 1: A derivative formula is enough without checking the point or interval. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 2: The mean value theorem applies on any open set. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 3: Taylor polynomials are equal to the function without a remainder term. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.
