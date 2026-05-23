---
title: Change And Limits
status: tested
sources:
  - calculus-sequence-repo-derived section 1
kg_deps:
  def:calculus-sequence-average-rate-of-change: []
  def:calculus-sequence-limit:
    - def:calculus-sequence-average-rate-of-change
  def:calculus-sequence-one-sided-limit:
    - def:calculus-sequence-limit
  def:calculus-sequence-infinite-limit:
    - def:calculus-sequence-limit
  def:calculus-sequence-removable-hole:
    - def:calculus-sequence-limit
  thm:calculus-sequence-one-sided-test:
    - def:calculus-sequence-one-sided-limit
    - def:calculus-sequence-limit
  thm:calculus-sequence-change-and-limits-test:
    - def:calculus-sequence-average-rate-of-change
    - def:calculus-sequence-limit
    - thm:calculus-sequence-one-sided-test
exports:
  - def:calculus-sequence-average-rate-of-change
  - def:calculus-sequence-limit
  - def:calculus-sequence-one-sided-limit
  - def:calculus-sequence-infinite-limit
  - def:calculus-sequence-removable-hole
  - thm:calculus-sequence-one-sided-test
  - thm:calculus-sequence-change-and-limits-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should change and limits turn rough evidence from a graph, table, or
formula into a dependable calculus claim?

## Learning Targets

- Compute and interpret average rate of change on an interval.
- Read a limit from numerical, graphical, and algebraic evidence.
- Distinguish the value of a function from the value approached by nearby
  function values.
- Use one-sided limits to decide whether a two-sided limit exists.
- Recognize removable holes, jumps, oscillation, and infinite behavior as
  different failure modes.
- Explain why a limit claim needs a neighborhood test, not only substitution.

## Prerequisites

This chapter assumes function notation, intervals on the real line, graph
reading, basic algebraic simplification, and the ability to evaluate a function
at chosen input values. The source spine is the repository-owned Calculus
Sequence scope note. The source map records alignment with OpenStax Calculus
Volume 1 Chapter 2 sections on secants, limits, one-sided limits, infinite
limits, and removable discontinuities.

## Objections

One objection says that limits are just a way to plug in a number after doing
some algebra, so tables and graphs are decoration.

Another objection says that the phrase "approaches" is too vague to support
proof, so students should wait for derivatives before taking limits seriously.

## On The Contrary

A derivative is defined from a limiting process: secant slopes over smaller
intervals approach the tangent slope. Thus calculus needs limits before it can
explain instantaneous change.

## Main Answer

Calculus begins by comparing change over an interval with change at a point.
The interval question is direct: measure the input change, measure the output
change, and divide. The point question is indirect: look at what happens to
nearby inputs while the input itself is not allowed to settle the matter by
simple substitution.

> [!def] Average Rate of Change {#def:calculus-sequence-average-rate-of-change}
> For a function `f`, the average rate of change on `[a,b]`, where `a != b`, is
> `(f(b)-f(a))/(b-a)`. Geometrically, it is the slope of the secant line through
> `(a,f(a))` and `(b,f(b))`.

For `f(t)=t^2+1`, the average rate of change from `t=1` to `t=3` is

`(f(3)-f(1))/(3-1) = (10-2)/2 = 4`.

That number belongs to the whole interval. If the interval is shortened around
`t=1`, the average rate changes:

| Interval | Average rate for `f(t)=t^2+1` |
|---|---:|
| `[1,2]` | `3` |
| `[1,1.5]` | `2.5` |
| `[1,1.1]` | `2.1` |
| `[1,1.01]` | `2.01` |

The table suggests that the local rate at `t=1` should be `2`. The word
"suggests" matters. Numerical evidence can point to a limit, but the limit is
the claim that nearby behavior is forced, not merely that several sampled
values looked friendly.

> [!def] Limit {#def:calculus-sequence-limit}
> The notation `lim_{x -> a} f(x) = L` means that values of `f(x)` can be made
> as close to `L` as desired by taking `x` sufficiently close to `a`, with
> `x != a`. The value `f(a)` may agree with `L`, disagree with `L`, or be
> undefined.

The point `x=a` is deliberately excluded from the test. A limit asks about
nearby behavior. This is why a hole can have a limit and why a defined point
can be misleading.

### Three Kinds Of Evidence

Numerical evidence samples values from both sides of the target input. For

`g(x) = (x^2-1)/(x-1)` when `x != 1`,

the values around `1` are:

| `x` | `0.9` | `0.99` | `0.999` | `1.001` | `1.01` | `1.1` |
|---:|---:|---:|---:|---:|---:|---:|
| `g(x)` | `1.9` | `1.99` | `1.999` | `2.001` | `2.01` | `2.1` |

Graphical evidence says the same thing in a different representation: the graph
is the line `y=x+1` with the point at `x=1` removed. The graph has a hole at
`(1,2)`, but the nearby points still approach height `2`.

Algebraic evidence explains why the table and graph agree:

`(x^2-1)/(x-1) = ((x-1)(x+1))/(x-1) = x+1`, for `x != 1`.

The cancellation is allowed only away from `x=1`; it does not fill in the
missing value. It does show that

`lim_{x -> 1} (x^2-1)/(x-1) = 2`.

> [!def] Removable Hole {#def:calculus-sequence-removable-hole}
> A removable hole at `x=a` occurs when the function is undefined at `a`, or is
> defined there with the wrong value, while `lim_{x -> a} f(x)` exists as a
> finite real number.

### One-Sided Limits

Some functions have different behavior on the two sides of a point. Define

`h(x) = -1` for `x < 0`, and `h(x)=2` for `x >= 0`.

From the left, nearby outputs are always `-1`. From the right, nearby outputs
are always `2`. A single two-sided limit cannot report both values.

> [!def] One-Sided Limit {#def:calculus-sequence-one-sided-limit}
> The left-hand limit `lim_{x -> a^-} f(x)=L` tests values with `x<a`. The
> right-hand limit `lim_{x -> a^+} f(x)=L` tests values with `x>a`.

> [!thm] One-Sided Test for a Two-Sided Limit {#thm:calculus-sequence-one-sided-test}
> The two-sided limit `lim_{x -> a} f(x)=L` exists exactly when both one-sided
> limits exist and both equal `L`.

> [!proof]
> If the two-sided limit is `L`, then every sufficiently near input on either
> side has output near `L`; restricting attention to only the left or only the
> right cannot change the approached value. Conversely, if both sides approach
> the same `L`, then any sufficiently near input, whether it lies left or right
> of `a`, has output near `L`. Thus the full punctured neighborhood approaches
> `L`.

The test gives a fast diagnosis for jumps. For the function `h` above,

`lim_{x -> 0^-} h(x) = -1`, but `lim_{x -> 0^+} h(x)=2`.

The two-sided limit does not exist because the two one-sided answers disagree.

### Infinite Behavior

Not every failure is a jump. For `q(x)=1/x^2`, the values near `0` grow without
bound from both sides. They do not approach a real number.

> [!def] Infinite Limit {#def:calculus-sequence-infinite-limit}
> The notation `lim_{x -> a} f(x)=+infinity` means that `f(x)` can be made
> larger than any chosen positive bound by taking `x` sufficiently close to
> `a`, with `x != a`. A negative infinite limit is defined similarly with
> values decreasing below every negative bound.

An infinite limit is not a real-valued limit. It records unbounded behavior and
usually signals a vertical asymptote. For instance,

`lim_{x -> 0} 1/x^2 = +infinity`,

while `lim_{x -> 0} 1/x` does not exist as a two-sided infinite limit, because
the left side decreases without bound and the right side increases without
bound.

### Algebraic Limits

Algebra is most reliable when it explains the neighborhood. Three common moves
are useful.

| Form | Repair | Example |
|---|---|---|
| removable factor | factor and cancel away from the target | `(x^2-4)/(x-2) -> x+2` for `x != 2` |
| rationalized radical | multiply by the conjugate | `(sqrt(x+5)-3)/(x-4)` |
| ordinary substitution | use continuity of the formula near the point | `lim_{x -> 2} (3x^2-x)=10` |

For the radical example,

`(sqrt(x+5)-3)/(x-4) * (sqrt(x+5)+3)/(sqrt(x+5)+3)`

equals

`((x+5)-9)/((x-4)(sqrt(x+5)+3)) = 1/(sqrt(x+5)+3)`,

for `x != 4`. Therefore the limit as `x -> 4` is `1/6`.

### Failure Cases

The phrase "does not exist" has several meanings. A good solution identifies
which failure has occurred.

| Failure mode | Model | Diagnosis |
|---|---|---|
| Removable hole | `(x^2-1)/(x-1)` at `1` | limit exists; value is missing or mismatched |
| Jump | piecewise `-1` left, `2` right | one-sided limits disagree |
| Infinite behavior | `1/(x-3)^2` at `3` | outputs grow without bound |
| Signed blow-up | `1/(x-3)` at `3` | one side goes to `-infinity`, the other to `+infinity` |
| Oscillation | `sin(1/x)` at `0` | nearby outputs keep changing among incompatible values |

These cases should not be blended together. Saying only "DNE" is sometimes
correct, but it hides the mathematical reason. The reason determines the next
calculus move.

> [!example] Numerical, Graphical, and Algebraic Agreement {#ex:limit-hole-three-views}
> **Problem.** Evaluate `lim_{x -> 2} (x^2-4)/(x-2)`.
>
> **Setup.** Use the expression only for `x != 2`; the target input is excluded
> from the limit test.
>
> **Steps.**
> 1. Numerical evidence: at `x=1.9,1.99,2.01,2.1`, the outputs are
> `3.9,3.99,4.01,4.1`.
> 2. Graphical evidence: the graph follows the line `y=x+2` except for a hole
> above `x=2`.
> 3. Algebraic evidence: for `x != 2`,
> `(x^2-4)/(x-2)=((x-2)(x+2))/(x-2)=x+2`.
>
> **Answer.** The limit is `4`. The original function may still be undefined
> at `x=2`; the limit records nearby behavior.
>
> **Check.** The answer reports nearby behavior and does not assign a value to
> the original expression at `x=2`.

> [!example] One-Sided Failure {#ex:one-sided-jump-failure}
> **Problem.** Let `p(x)=x+1` for `x<1`, and `p(x)=4-x` for `x>=1`. Decide
> whether `lim_{x -> 1} p(x)` exists.
>
> **Setup.** The left side and right side use different formulas near `x=1`.
>
> **Steps.**
> 1. Compute the left-hand limit from `p(x)=x+1`.
> 2. Compute the right-hand limit from `p(x)=4-x`.
> 3. Compare the one-sided limits.
>
> **Answer.** The left-hand limit is `2`; the right-hand limit is `3`. Since
> the one-sided limits disagree, the two-sided limit does not exist.
>
> **Check.** A two-sided finite limit requires both one-sided limits to exist
> and equal the same number.

> [!thm] Change And Limits Test {#thm:calculus-sequence-change-and-limits-test}
> A solution about change and limits is complete when it names the measured
> change, states the proposed limiting behavior, gives evidence from the
> relevant representation, and distinguishes finite limits, one-sided failure,
> removable holes, and infinite behavior.

> [!proof]
> Naming the measured change prevents an interval rate from being confused with
> a pointwise limit. Stating the proposed limiting behavior gives the claim to
> be tested. Numerical, graphical, and algebraic evidence each describe nearby
> inputs in a different representation. The classification step prevents
> incompatible failures from being reported by the same vague phrase.

## Practice Directions

1. For `f(x)=x^2-3x`, compute the average rate of change on `[1,4]`, then on
   `[1,1.1]`.
2. Use a table and algebra to evaluate `lim_{x -> 3} (x^2-9)/(x-3)`.
3. Give an example where `f(2)` is defined but `lim_{x -> 2} f(x)` has a
   different value.
4. For a piecewise function, compute both one-sided limits before giving a
   two-sided answer.
5. Classify each failure as removable, jump, infinite, signed blow-up, or
   oscillation.

## Replies

To the first objection: substitution is one tool, but limits are about nearby
behavior. A graph, table, or algebraic transformation can reveal that nearby
behavior even when substitution is impossible or misleading.

To the second: the informal word "approaches" is only the entry point. The
working test is precise enough for calculus: values can be forced into any
chosen tolerance by taking inputs close enough to the target.
