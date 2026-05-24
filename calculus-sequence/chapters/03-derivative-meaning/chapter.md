---
title: Derivative Meaning
status: tested
sources:
  - calculus-sequence-repo-derived section 3
kg_deps:
  def:calculus-sequence-secant-slope:
    - def:calculus-sequence-average-rate-of-change
  def:calculus-sequence-derivative-at-a-point:
    - def:calculus-sequence-limit
    - def:calculus-sequence-secant-slope
  def:calculus-sequence-derivative-function:
    - def:calculus-sequence-derivative-at-a-point
  def:calculus-sequence-derivative-notation:
    - def:calculus-sequence-derivative-function
  def:calculus-sequence-differentiability:
    - def:calculus-sequence-derivative-at-a-point
  thm:calculus-sequence-differentiability-implies-continuity:
    - def:calculus-sequence-differentiability
    - def:calculus-sequence-continuity
  thm:calculus-sequence-derivative-meaning-test:
    - def:calculus-sequence-derivative-at-a-point
    - def:calculus-sequence-derivative-function
    - def:calculus-sequence-derivative-notation
    - thm:calculus-sequence-differentiability-implies-continuity
exports:
  - def:calculus-sequence-secant-slope
  - def:calculus-sequence-derivative-at-a-point
  - def:calculus-sequence-derivative-function
  - def:calculus-sequence-derivative-notation
  - def:calculus-sequence-differentiability
  - thm:calculus-sequence-differentiability-implies-continuity
  - thm:calculus-sequence-derivative-meaning-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should the derivative be understood before derivative rules are used?

## Learning Targets

- Interpret a derivative as a limit of secant slopes.
- Compute a derivative at a point from the difference quotient.
- Build the derivative function from pointwise derivatives.
- Translate among `f'(a)`, `dy/dx`, `ds/dt`, and verbal rate language.
- Track units through average and instantaneous rates.
- Use differentiability to infer continuity, while recognizing that continuity
  alone does not force differentiability.
- Use the tangent line as a local linear approximation.

## Prerequisites

This chapter uses average rate of change, limits, one-sided limits, and
continuity from the previous chapters. The source spine is the
repository-owned Calculus Sequence scope note. The source map records boundary
alignment with OpenStax Calculus Volume 1 sections 3.1 and 3.2 on tangent
lines, derivative definitions, derivative functions, notation, and the
relationship between differentiability and continuity.

## Objections

One objection says that the derivative is only a slope shortcut, so a learner
should skip the limiting process and wait for the power rule.

Another objection says that continuity already means a graph has no breaks, so
continuity should be enough to guarantee a derivative.

## On The Contrary

Derivative rules are justified by a prior meaning: the derivative is the limit
of average rates over shrinking intervals. A rule is useful only after the
limiting object has been named.

## Main Answer

The derivative measures local change by asking what average rates approach as
the measuring interval shrinks to a point. A secant slope uses two distinct
points. A tangent slope, when it exists, is the limiting value approached by
those secant slopes.

> [!def] Secant Slope {#def:calculus-sequence-secant-slope}
> For a function `f` and two distinct inputs `a` and `a+h`, the secant slope is
> `(f(a+h)-f(a))/h`. It is the average rate of change on the interval with
> endpoints `a` and `a+h`.

The word "average" is essential. If `s(t)` is measured in meters and `t` in
seconds, then `(s(a+h)-s(a))/h` has units meters per second. It reports the
mean velocity on that interval, not yet the velocity at the instant `t=a`.

### Secants Approaching A Tangent

For `f(x)=x^2`, measure slopes through the fixed point `(2,4)` and a moving
point `(2+h,(2+h)^2)`:

| `h` | Secant slope `(f(2+h)-f(2))/h` |
|---:|---:|
| `1` | `5` |
| `0.5` | `4.5` |
| `0.1` | `4.1` |
| `-0.1` | `3.9` |
| `-0.5` | `3.5` |

The values approach `4`. Algebra explains the pattern:

`((2+h)^2-2^2)/h = (4+4h+h^2-4)/h = 4+h`, for `h != 0`.

As `h -> 0`, the secant slope approaches `4`. The tangent line at `(2,4)` is
therefore the line through `(2,4)` with slope `4`, namely

`y-4 = 4(x-2)`.

> [!figure] Secant Slopes Approaching A Tangent
> Alt text: A curve `y=f(x)` has a fixed point `(a,f(a))`. Several secant lines
> pass through that fixed point and through moving points `(a+h,f(a+h))`. As
> `h` moves toward `0` from both sides, the secants approach one limiting line,
> the tangent at `(a,f(a))`.

### Derivative At A Point

> [!def] Derivative at a Point {#def:calculus-sequence-derivative-at-a-point}
> Let `f` be defined on an open interval containing `a`, except possibly at
> nearby points used only for a punctured limit. The derivative of `f` at `a`
> is
> `f'(a) = lim_{h -> 0} (f(a+h)-f(a))/h`,
> provided this finite two-sided limit exists. Equivalently,
> `f'(a) = lim_{x -> a} (f(x)-f(a))/(x-a)`.

The two formulas are the same test written with different moving variables:
`x=a+h`. The `h` form emphasizes a small input change. The `x` form emphasizes
a second point on the graph. Both exclude the zero denominator.

For `f(x)=3x^2-x`, the derivative at `a=1` is

`lim_{h -> 0} (f(1+h)-f(1))/h`.

Since `f(1)=2` and

`f(1+h)=3(1+h)^2-(1+h)=2+5h+3h^2`,

the quotient is

`(2+5h+3h^2-2)/h = 5+3h`, for `h != 0`.

Thus `f'(1)=5`. This number is a slope, but it is also a rate. If `f` measured
dollars of cost and `x` measured thousands of units, then `f'(1)=5` would have
units dollars per thousand units at production level `1`.

### Derivative As A Function

> [!def] Derivative Function {#def:calculus-sequence-derivative-function}
> The derivative function `f'` assigns to each input `x` the derivative of `f`
> at that input, wherever the derivative limit exists:
> `f'(x)=lim_{h -> 0} (f(x+h)-f(x))/h`.

For `f(x)=x^2+3x`, compute before using any rule:

`f(x+h)-f(x) = (x+h)^2+3(x+h) - (x^2+3x)`

`= 2xh+h^2+3h`.

For `h != 0`,

`(f(x+h)-f(x))/h = 2x+h+3`.

Taking `h -> 0` gives `f'(x)=2x+3`. Now one formula stores all pointwise
answers: `f'(0)=3`, `f'(2)=7`, and `f'(-3)=-3`.

The derivative function is not a new copy of the original function. Its output
is a rate. If `s(t)=t^2+3t` is position in meters at time `t` seconds, then
`s'(t)=2t+3` is velocity in meters per second.

### Notation And Units

> [!def] Derivative Notation {#def:calculus-sequence-derivative-notation}
> The symbols `f'(a)`, `(df/dx)(a)`, `dy/dx |_{x=a}`, and `D f(a)` can name the
> same derivative when `y=f(x)`. The denominator variable names the input with
> respect to which change is measured.

Notation should preserve the quantities. If `C(q)` is cost in dollars and `q`
is output in tons, then `dC/dq` has units dollars per ton. If `T(h)` is
temperature in degrees Fahrenheit at height `h` feet, then `dT/dh` has units
degrees Fahrenheit per foot. A derivative without units has lost part of its
meaning.

Leibniz notation is especially helpful when variables have names from an
application. Writing `ds/dt` says that position changes with respect to time.
Writing `dy/dx` says that vertical output changes with respect to horizontal
input. The notation is not a fraction in the basic definition, but it remembers
the quotient of small changes that produced the limit.

### Local Linear Change

If `f'(a)` exists, then near `a` the function is often estimated by the tangent
line

`L(x)=f(a)+f'(a)(x-a)`.

This is not an identity; it is a local model. It says that for a small input
change `Delta x`, the corresponding output change is approximately

`Delta y approx f'(a) Delta x`.

For the earlier function `f(x)=3x^2-x`, we found `f(1)=2` and `f'(1)=5`. The
local linear model at `1` is

`L(x)=2+5(x-1)`.

At `x=1.02`, this predicts `L(1.02)=2.10`. The actual value is
`f(1.02)=3(1.02)^2-1.02=2.1012`. The estimate is close because the input change
is small. The difference is not a failure of the derivative; it is the
curvature left out by a line.

### Differentiability And Continuity

> [!def] Differentiability {#def:calculus-sequence-differentiability}
> A function is differentiable at `a` when its derivative at `a` exists as a
> finite two-sided limit. It is differentiable on an interval when it is
> differentiable at every interior point of the interval and has the appropriate
> one-sided derivative at endpoints when endpoint language is used.

> [!thm] Differentiability Implies Continuity {#thm:calculus-sequence-differentiability-implies-continuity}
> If `f` is differentiable at `a`, then `f` is continuous at `a`.
> [!proof]
> For `x != a`,
> `f(x)-f(a) = ((f(x)-f(a))/(x-a))(x-a)`.
> If `f'(a)` exists, the first factor approaches the finite number `f'(a)` as
> `x -> a`, while the second factor approaches `0`. Therefore
> `f(x)-f(a) -> 0`, so `f(x) -> f(a)`. This is continuity at `a`.

The converse is false. Continuity can hold while the derivative fails.

For `f(x)=|x|`, the function is continuous at `0`. The right-hand difference
quotient is

`(|h|-0)/h = 1` for `h>0`,

while the left-hand quotient is

`(|h|-0)/h = -1` for `h<0`.

The two one-sided limits disagree, so `f'(0)` does not exist. The graph has a
corner. Other failures include vertical tangent behavior, where slopes grow
without bound, and oscillating behavior, where nearby slopes never settle.

> [!thm] Derivative Meaning Test {#thm:calculus-sequence-derivative-meaning-test}
> A derivative claim is complete when it identifies the changing quantities,
> writes the relevant difference quotient, takes a two-sided limit, reports the
> derivative with correct units or geometric meaning, and checks whether the
> derivative is being used at a point or as a function.
> [!proof]
> The changing quantities determine the quotient and units. The limit turns
> average rate into instantaneous rate. The two-sided requirement rules out
> corners and jumps. The point/function distinction prevents replacing one
> local slope by a whole derivative function or replacing a derivative function
> by one evaluated number.

## Worked Examples

> [!example] Secants to a Tangent {#ex:derivative-secant-tangent}
> **Problem.** For `f(x)=x^2-x`, find the tangent slope at `x=3` by secant
> slopes.
> **Setup.** Use the fixed point `x=3` and a moving point `3+h`.
> **Steps.**
> 1. Compute `f(3)=6`.
> 2. Compute `f(3+h)=(3+h)^2-(3+h)=6+5h+h^2`.
> 3. Form the secant slope `(f(3+h)-f(3))/h=(5h+h^2)/h`.
> 4. For `h != 0`, simplify to `5+h`.
> 5. Take `lim_{h -> 0}(5+h)=5`.
> **Answer.** The tangent slope at `x=3` is `5`.
> **Check.** The computation starts with average rates and only then takes the
> limiting value. It does not use a derivative rule from the next chapter.

> [!example] Derivative at a Point with Units {#ex:derivative-point-units}
> **Problem.** A package moves along a line with position
> `s(t)=2t^2+4t+1` meters after `t` seconds. Find and interpret `s'(2)`.
> **Setup.** The derivative is instantaneous velocity, so the units must be
> meters per second.
> **Steps.**
> 1. Compute `s(2)=17`.
> 2. Compute `s(2+h)=2(2+h)^2+4(2+h)+1=17+12h+2h^2`.
> 3. Form `(s(2+h)-s(2))/h=(12h+2h^2)/h`.
> 4. Simplify to `12+2h` for `h != 0`.
> 5. Take the limit as `h -> 0`.
> **Answer.** `s'(2)=12` meters per second.
> **Check.** The answer is not `12` meters and not an average over a visible
> interval. It is the limiting velocity at the instant `t=2`.

> [!example] Derivative Function Before Rules {#ex:derivative-function-limit}
> **Problem.** Find the derivative function of `p(x)=4-x^2` from the limit
> definition.
> **Setup.** Keep `x` variable until the end.
> **Steps.**
> 1. Compute `p(x+h)=4-(x+h)^2=4-x^2-2xh-h^2`.
> 2. Subtract: `p(x+h)-p(x)=-2xh-h^2`.
> 3. Divide by `h`: `(p(x+h)-p(x))/h=-2x-h` for `h != 0`.
> 4. Take `h -> 0`.
> **Answer.** `p'(x)=-2x`.
> **Check.** Substituting `x=3` gives `p'(3)=-6`, which matches the tangent
> slope found by applying the point definition at `3`.

> [!example] Continuity Is Not Enough {#ex:derivative-continuity-not-enough}
> **Problem.** Explain why `r(x)=|x-2|+1` is continuous at `2` but not
> differentiable there.
> **Setup.** Continuity concerns values approaching `r(2)`. Differentiability
> concerns slopes approaching one limiting slope.
> **Steps.**
> 1. Since `|x-2| -> 0`, `r(x) -> 1 = r(2)`, so `r` is continuous at `2`.
> 2. For `h>0`, `(r(2+h)-r(2))/h=(h+1-1)/h=1`.
> 3. For `h<0`, `(r(2+h)-r(2))/h=(-h+1-1)/h=-1`.
> 4. The one-sided slope limits disagree.
> **Answer.** `r` is continuous at `2`, but `r'(2)` does not exist.
> **Check.** The failure is not a break in the graph. It is a corner: values
> meet, but slopes do not.

## Common Failure Modes

- Treating `f'(a)` and `f'(x)` as the same object. The first is a number; the
  second is a function where it exists.
- Canceling `h` before forming a correct difference quotient. The subtraction
  `f(a+h)-f(a)` must be complete first.
- Reporting a derivative without units in an applied setting.
- Assuming continuity implies differentiability. It does not.
- Using a derivative rule before the derivative has been defined as a limit.

## Practice Directions

- Compute at least one derivative at a point from the limit definition.
- Compute at least one derivative function from the limit definition.
- Give a unit interpretation for every applied derivative.
- Diagnose one example where differentiability fails despite continuity.
- Use one tangent line to estimate a nearby function value and state why the
  estimate is local.

## Replies

To the first objection: derivative rules are efficient later, but they are not
the meaning of the derivative. The meaning is the limiting rate that the rules
must preserve.

To the second objection: continuity is necessary for differentiability, but it
is not sufficient. A graph may have no break and still have no single tangent
slope at a point.
