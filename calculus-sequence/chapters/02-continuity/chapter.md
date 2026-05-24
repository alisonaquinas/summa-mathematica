---
title: Continuity
status: tested
sources:
  - calculus-sequence-repo-derived section 2
kg_deps:
  def:calculus-sequence-continuity:
    - def:calculus-sequence-limit
  def:calculus-sequence-one-sided-continuity:
    - def:calculus-sequence-continuity
    - def:calculus-sequence-one-sided-limit
  def:calculus-sequence-continuity-on-interval:
    - def:calculus-sequence-one-sided-continuity
  def:calculus-sequence-removable-discontinuity:
    - def:calculus-sequence-continuity
  def:calculus-sequence-jump-discontinuity:
    - def:calculus-sequence-one-sided-limit
  def:calculus-sequence-infinite-discontinuity:
    - def:calculus-sequence-infinite-limit
  thm:calculus-sequence-continuity-test:
    - def:calculus-sequence-continuity
  thm:calculus-sequence-continuity-laws:
    - def:calculus-sequence-continuity
  thm:calculus-sequence-intermediate-value-theorem:
    - def:calculus-sequence-continuity-on-interval
exports:
  - def:calculus-sequence-continuity
  - def:calculus-sequence-one-sided-continuity
  - def:calculus-sequence-continuity-on-interval
  - def:calculus-sequence-removable-discontinuity
  - def:calculus-sequence-jump-discontinuity
  - def:calculus-sequence-infinite-discontinuity
  - thm:calculus-sequence-continuity-test
  - thm:calculus-sequence-continuity-laws
  - thm:calculus-sequence-intermediate-value-theorem
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When is a function continuous, and what does continuity permit a calculus
student to conclude that a limit, a graph, or a formula alone does not yet
justify?

## Learning Targets

- Test continuity at a point by checking definition, limiting behavior, and
  equality of value and limit.
- Distinguish continuity at an interior point from one-sided continuity at an
  endpoint.
- State where a function is continuous on open, closed, and half-open
  intervals.
- Classify removable, jump, and infinite discontinuities by the limit behavior
  that causes the failure.
- Use algebraic continuity laws without hiding domain restrictions.
- Apply the Intermediate Value Theorem as an existence theorem, including its
  hypotheses and its limits.

## Prerequisites

This chapter uses the previous chapter's language of limits, one-sided limits,
infinite limits, and removable holes. It also assumes routine algebra with
piecewise, rational, polynomial, root, and trigonometric expressions. The
source spine is the repository-owned Calculus Sequence source note. OpenStax
Calculus Volume 1 section 2.4 was checked as a boundary source for standard
topic order, terminology, and theorem scope; its prose and examples were not
used for drafting.

## Objections

One objection says that continuity means only that the graph can be drawn
without lifting a pencil. Since a graph can often be inspected by eye, the
three-part limit definition seems unnecessary.

Another objection says that the Intermediate Value Theorem is only a fancy way
to find roots. If a calculator can approximate a zero, the theorem appears to
add little.

## On The Contrary

A visible graph can hide a missing value, a wrong filled point, or a one-sided
jump. A root-finder can approximate a candidate without proving that any root
must exist. Continuity is the hypothesis that turns nearby behavior into a
legitimate pointwise and interval claim.

## Main Answer

Continuity joins two facts that limits deliberately separate: what the function
does near a point and what the function actually does at the point. A limit may
exist even when the function is undefined at the target input. A function value
may exist even when nearby values approach something else. Continuity says that
there is no such mismatch.

> [!def] Continuity at a Point {#def:calculus-sequence-continuity}
> A real-valued function `f` is continuous at an interior point `a` of its
> domain when three conditions hold: `f(a)` is defined, `lim_{x -> a} f(x)`
> exists as a finite real number, and `lim_{x -> a} f(x) = f(a)`.

Each condition blocks a different failure.

| Condition | Failure it detects | Model |
|---|---|---|
| `f(a)` is defined | missing point | `(x^2-4)/(x-2)` at `2` |
| `lim_{x -> a} f(x)` exists | incompatible nearby behavior | left value `1`, right value `3` |
| limit equals value | wrong filled point | value at `a` moved away from approached height |

The order matters. If the function is undefined at `a`, it is not continuous at
`a`, even if a removable limit exists. If the limit does not exist, the
function is not continuous at `a`, even if someone assigns a value there. If
both the value and the limit exist but disagree, the function is still not
continuous at `a`.

> [!thm] Point Continuity Test {#thm:calculus-sequence-continuity-test}
> To decide whether `f` is continuous at an interior point `a`, compute or
> justify `f(a)`, compute or justify `lim_{x -> a} f(x)`, and compare them.
> The conclusion is continuous exactly when both quantities exist as finite
> real numbers and are equal.
>
> [!proof]
> The test is the definition written as a procedure. Definition gives the
> three necessary and sufficient conditions. Checking the value handles the
> domain condition. Checking the two-sided limit handles nearby behavior from
> both sides. Comparing the two quantities handles agreement at the point.
> Since the definition contains no additional condition, satisfying all three
> proves continuity, and failing any one proves discontinuity.

### A Point Is Not A Neighborhood

Consider

`f(x) = (x^2 - 9)/(x - 3)` for `x != 3`.

For nearby `x != 3`, algebra gives `f(x)=x+3`, so the nearby values approach
`6` as `x` approaches `3`. But `f(3)` is not defined in the original formula.
Therefore the function is not continuous at `3`. The limit exists; continuity
does not.

Now define

`g(x) = (x^2 - 9)/(x - 3)` for `x != 3`, and `g(3)=10`.

The same nearby behavior gives `lim_{x -> 3} g(x)=6`, but the function value
is `10`. Thus `g` is also not continuous at `3`. The failure is different: the
point exists, but it is placed at the wrong height.

Finally define

`h(x) = (x^2 - 9)/(x - 3)` for `x != 3`, and `h(3)=6`.

Then `h(3)=6`, the limit is `6`, and the two agree. The hole has been filled
with the only value that makes the function continuous at `3`.

> [!example] Filling the Only Continuous Value {#ex:continuity-fill-hole}
> **Problem.** Let `f(x)=(x^2+kx-10)/(x-2)` for `x != 2`. Choose `k` and
> then choose `f(2)` so that the resulting function is continuous at `2`.
>
> **Setup.** Continuity at `2` requires the expression to have a finite limit
> at `2`, and then the assigned value must equal that limit.
>
> **Steps.**
> 1. Force the numerator to vanish at `x=2` so the factor `x-2` can cancel.
> 2. Solve `2^2+2k-10=0`, giving `k=3`.
> 3. With `k=3`, factor `x^2+3x-10=(x-2)(x+5)`.
> 4. For `x != 2`, simplify to `x+5`, so the limit at `2` is `7`.
> 5. Assign `f(2)=7`.
>
> **Answer.** The continuous extension uses `k=3` and `f(2)=7`.
>
> **Check.** The original expression is still undefined at `2` until a value
> is assigned. Continuity is achieved only because the assigned value equals
> the finite limit `7`.

### One-Sided Continuity And Intervals

At an endpoint of an interval, continuity cannot demand points from both
sides. A function defined only on `[0,4]` should not be penalized at `0` for
lacking values to the left of `0`.

> [!def] One-Sided Continuity {#def:calculus-sequence-one-sided-continuity}
> A function `f` is continuous from the right at `a` when `f(a)` is defined and
> `lim_{x -> a^+} f(x)=f(a)`. It is continuous from the left at `b` when
> `f(b)` is defined and `lim_{x -> b^-} f(x)=f(b)`.

> [!def] Continuity on an Interval {#def:calculus-sequence-continuity-on-interval}
> A function is continuous on an open interval when it is continuous at every
> point of that interval. It is continuous on a closed interval `[a,b]` when it
> is continuous at every point of `(a,b)`, continuous from the right at `a`,
> and continuous from the left at `b`. Half-open intervals use the appropriate
> one-sided endpoint condition.

For `r(x)=sqrt(x)`, the natural domain is `[0,infinity)`. The function is
continuous at every positive input. At `0`, the right-hand limit is `0`, and
`r(0)=0`, so `r` is continuous from the right at `0`. It is therefore
continuous on `[0,infinity)`. It is not meaningful to require left-continuity
at `0` inside this domain, because negative inputs are not part of the real
square-root function.

### Continuity Laws

Continuity is often checked by structure rather than by recomputing every
limit. Polynomials are continuous for all real inputs. Rational functions are
continuous where their denominators are nonzero. Root, trigonometric,
exponential, logarithmic, and composite functions are continuous on their
domains when their component functions are continuous there.

> [!thm] Continuity Laws {#thm:calculus-sequence-continuity-laws}
> If `f` and `g` are continuous at `a`, then `f+g`, `f-g`, `fg`, and `cf` are
> continuous at `a`; `f/g` is continuous at `a` when `g(a) != 0`. If
> `lim_{x -> a} g(x)=L` and `f` is continuous at `L`, then
> `lim_{x -> a} f(g(x)) = f(L)`. In particular, a composition of continuous
> functions is continuous at points where the composition is defined.
>
> [!proof]
> The limit laws give the corresponding limit of each algebraic combination
> from the limits of `f` and `g`. Since continuity gives
> `lim_{x -> a} f(x)=f(a)` and `lim_{x -> a} g(x)=g(a)`, the combined limit
> equals the combined function value. The quotient case also requires a
> nonzero denominator at the point. The composition statement follows by
> passing the inner function values near `L` and then applying continuity of
> the outer function at `L`.

Domain restrictions are not clerical. The function

`m(x) = (x^2-1)/(x-1)`

agrees with `x+1` for `x != 1`, but the original rational function is not
defined at `1`. It is continuous on `(-infinity,1)` and `(1,infinity)`, not on
all real numbers. The simplified expression describes the nearby behavior; it
does not erase the original domain.

### Discontinuity Classification

To classify a discontinuity, first prove that continuity fails, then identify
the limit behavior causing the failure.

> [!def] Removable Discontinuity {#def:calculus-sequence-removable-discontinuity}
> A function has a removable discontinuity at `a` when it is not continuous at
> `a`, but `lim_{x -> a} f(x)` exists as a finite real number. The value at
> `a` is missing or differs from the limiting value.

> [!def] Jump Discontinuity {#def:calculus-sequence-jump-discontinuity}
> A function has a jump discontinuity at `a` when the left-hand and right-hand
> limits at `a` both exist as finite real numbers but are unequal.

> [!def] Infinite Discontinuity {#def:calculus-sequence-infinite-discontinuity}
> A function has an infinite discontinuity at `a` when at least one one-sided
> limit increases or decreases without bound as `x` approaches `a`.

These are not the only possible failures. The function `sin(1/x)` near `0`
oscillates without approaching one height, but it is not a removable, jump, or
infinite discontinuity. Classification is useful because it names the cause;
it should not force every example into a short list.

| Function near the point | Point | Continuity verdict | Classification |
|---|---:|---|---|
| `(x^2-4)/(x-2)` | `2` | not continuous | removable |
| `1` for `x<0`, `3` for `x>=0` | `0` | not continuous | jump |
| `1/(x-1)^2` | `1` | not continuous | infinite |
| `sin(1/x)` | `0` | not continuous if defined there arbitrarily | oscillatory, not one of the three common types |

> [!example] Classifying a Piecewise Function {#ex:continuity-classify-piecewise}
> **Problem.** Let `p(x)=2x+1` for `x<1`, `p(1)=5`, and `p(x)=4-x` for
> `x>1`. Decide whether `p` is continuous at `1`; if not, classify the
> discontinuity.
>
> **Setup.** A piecewise point requires one-sided limits before a two-sided
> limit can be asserted.
>
> **Steps.**
> 1. Compute the left-hand limit: `lim_{x -> 1^-} p(x)=2(1)+1=3`.
> 2. Compute the right-hand limit: `lim_{x -> 1^+} p(x)=4-1=3`.
> 3. Since the one-sided limits agree, `lim_{x -> 1} p(x)=3`.
> 4. Compare with `p(1)=5`.
>
> **Answer.** The function is not continuous at `1`. The discontinuity is
> removable because the finite limit exists but the assigned point value is
> wrong.
>
> **Check.** A jump would require unequal finite one-sided limits. Here the
> one-sided limits agree, so the only obstruction is the mismatched value.

> [!example] Identifying an Infinite Discontinuity {#ex:continuity-infinite-discontinuity}
> **Problem.** Classify the discontinuity of `q(x)=1/(x+2)^2` at `x=-2`.
>
> **Setup.** The denominator tends to `0` and the square keeps the expression
> nonnegative on both sides.
>
> **Steps.**
> 1. The function is undefined at `-2`, so it is not continuous there.
> 2. As `x` approaches `-2` from either side, `(x+2)^2` approaches `0` through positive values.
> 3. Therefore `1/(x+2)^2` grows beyond every positive bound.
>
> **Answer.** The function has an infinite discontinuity at `-2`.
>
> **Check.** No finite value assigned at `-2` could repair the problem, because
> the nearby outputs are unbounded.

### Intermediate Value Theorem

The first major interval theorem says that a continuous function cannot pass
from one endpoint height to another endpoint height without taking every
height in between. It does not say that the function is monotone, that the
intermediate point is unique, or that a discontinuous function cannot happen
to take the same value.

> [!thm] Intermediate Value Theorem {#thm:calculus-sequence-intermediate-value-theorem}
> Let `f` be continuous on the closed interval `[a,b]`. If `N` lies between
> `f(a)` and `f(b)`, then there is at least one number `c` in `[a,b]` such
> that `f(c)=N`. If `N` is strictly between `f(a)` and `f(b)`, then `c` lies in
> `(a,b)`.
>
> [!proof]
> A full proof belongs to real analysis, where completeness of the real line is
> made explicit. For calculus use, the theorem records the consequence of
> continuity on a closed interval: the graph cannot jump over an intermediate
> horizontal level. The hypotheses are doing the work. Continuity prevents
> gaps, and the closed interval supplies both endpoint values.

> [!example] Using IVT Without Solving the Equation {#ex:continuity-ivt-root}
> **Problem.** Prove that `F(x)=x^3+x-1` has a zero in `(0,1)`.
>
> **Setup.** A polynomial is continuous on every closed interval. The goal is
> existence, not an exact formula for the zero.
>
> **Steps.**
> 1. Evaluate the endpoints: `F(0)=-1` and `F(1)=1`.
> 2. Since `F` is a polynomial, it is continuous on `[0,1]`.
> 3. The number `0` lies between `-1` and `1`.
> 4. Apply the Intermediate Value Theorem.
>
> **Answer.** There exists some `c` in `(0,1)` such that `F(c)=0`.
>
> **Check.** The proof does not claim uniqueness and does not compute `c`.
> It verifies the closed-interval continuity hypothesis and the endpoint sign
> change that places `0` between the endpoint values.

Here is a counterexample showing why the continuity hypothesis cannot be
dropped. Define `s(x)=-1` for `x<0` and `s(x)=1` for `x>=0`. On `[-1,1]`, the
endpoint values are `s(-1)=-1` and `s(1)=1`, so `0` lies between them. But
there is no `c` with `s(c)=0`, because the function jumps from `-1` to `1`.
The missing hypothesis is continuity on the whole closed interval.

Here is a counterexample showing why endpoint signs alone do not locate a
unique root. The polynomial `u(x)=x^2-1/4` is continuous on `[-1,1]`, and `0`
lies between `u(-1)=3/4` and `u(0)=-1/4`; it also lies between `u(0)=-1/4`
and `u(1)=3/4`. The theorem guarantees at least one root in each relevant
interval, and in fact there are two roots, `-1/2` and `1/2`. IVT is an
existence theorem, not a uniqueness theorem.

## Working Method

1. State the point or interval under discussion.
2. For a point, check value, limit, and equality in that order.
3. For an endpoint, use the correct one-sided continuity condition.
4. For a formula family, use continuity laws only after recording the domain.
5. For a discontinuity, identify the failed condition and classify the limit
   behavior.
6. For IVT, verify continuity on a closed interval and show the target value
   lies between the endpoint values.

## Common Failure Modes

- Filling a hole in the simplified expression but forgetting that the original
  function still needs a defined point value.
- Calling every discontinuity a jump without computing both one-sided limits.
- Treating `+infinity` as a real limit and then calling the function
  continuous.
- Applying IVT on an open interval or on a function that has a break inside the
  interval.
- Using IVT to claim that a root is unique when only existence has been proved.

## Practice Directions

1. Build a table with columns `f(a)`, `lim_{x -> a^-} f(x)`,
   `lim_{x -> a^+} f(x)`, `lim_{x -> a} f(x)`, verdict, and classification.
2. For each rational expression, state its domain before simplifying.
3. For each closed interval problem, write the IVT hypotheses before the
   conclusion.
4. When a function is discontinuous, name the failed continuity condition
   before giving the classification.

## Replies

To the first objection: the pencil description is a useful picture, but it is
not a test. The definition detects missing values, wrong values, one-sided
conflict, and infinite behavior even when a sketch is incomplete or visually
misleading.

To the second: IVT does not replace numerical solving. It justifies existence.
Approximation methods are stronger after the existence claim is secure and the
continuity hypothesis has been checked.
