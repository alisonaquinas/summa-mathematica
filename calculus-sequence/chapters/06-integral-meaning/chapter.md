---
title: Integral Meaning
status: tested
sources:
  - calculus-sequence-repo-derived section 6
kg_deps:
  def:calculus-sequence-riemann-sum:
    - def:calculus-sequence-continuity-on-interval
  def:calculus-sequence-definite-integral:
    - def:calculus-sequence-riemann-sum
  def:calculus-sequence-signed-area:
    - def:calculus-sequence-definite-integral
  def:calculus-sequence-accumulation-function:
    - def:calculus-sequence-definite-integral
  thm:calculus-sequence-integral-properties:
    - def:calculus-sequence-definite-integral
  def:calculus-sequence-average-value:
    - def:calculus-sequence-definite-integral
  thm:calculus-sequence-ftc-setup:
    - def:calculus-sequence-accumulation-function
    - def:calculus-sequence-derivative-at-a-point
  thm:calculus-sequence-integral-meaning-test:
    - def:calculus-sequence-riemann-sum
    - def:calculus-sequence-definite-integral
    - def:calculus-sequence-signed-area
    - def:calculus-sequence-accumulation-function
    - def:calculus-sequence-average-value
    - thm:calculus-sequence-ftc-setup
exports:
  - def:calculus-sequence-integral-meaning
  - def:calculus-sequence-riemann-sum
  - def:calculus-sequence-definite-integral
  - def:calculus-sequence-signed-area
  - def:calculus-sequence-accumulation-function
  - thm:calculus-sequence-integral-properties
  - def:calculus-sequence-average-value
  - thm:calculus-sequence-ftc-setup
  - thm:calculus-sequence-integral-meaning-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner understand a definite integral before using integration
techniques?

## Learning Targets

- Build left, right, midpoint, and general Riemann sums from a partition.
- Interpret `int_a^b f(x) dx` as signed accumulation, not merely positive
  geometric area.
- Use definite-integral notation with correct variable, interval, orientation,
  and units.
- Apply basic integral properties: interval addition, reversal, constant
  multiples, sums, order comparisons, and area bounds.
- Define an accumulation function and predict its direction of change from the
  integrand.
- Compute the average value of a continuous function on an interval.
- State the Fundamental Theorem setup: continuous rates generate accumulation
  functions whose derivatives recover the rate.

## Prerequisites

This chapter uses limits, continuity on intervals, function notation, units,
area of rectangles and triangles, and derivative meaning. It does not require
antiderivative techniques. The source spine is the repository-owned Calculus
Sequence scope note. External calculus texts were not used for prose, example
order, or numeric problem design.

## Objections

One objection says that integrals are just areas, so the learner can draw the
region and count square units.

Another objection says that integrals are antiderivatives, so the meaning can
wait until a rule for finding `F(b)-F(a)` is available.

## On The Contrary

An integral begins as a limit of accumulated small pieces. Area pictures and
antiderivative formulas are reliable only after that accumulation meaning is
fixed.

## Main Answer

Integration answers an accumulation question. A changing quantity is sampled on
small subintervals, each sample is multiplied by a small width, and the products
are added. The definite integral is the number approached by those sums as the
subintervals are made finer.

> [!def] Integral Meaning {#def:calculus-sequence-integral-meaning}
> Integral meaning is the interpretation of a definite integral as the limiting
> accumulation of signed products `height * input-width`, with units inherited
> from the integrand times the input variable.

This definition deliberately mentions signs and units. If `v(t)` is velocity in
meters per second, then `int_0^5 v(t) dt` has units of meters and measures net
displacement. It is not a time, not a velocity, and not necessarily total
distance. If `r(t)` is a water inflow rate in liters per minute, then
`int_2^8 r(t) dt` has units of liters and measures accumulated volume over the
time interval.

### Riemann Sums

Let `[a,b]` be cut into subintervals by a partition

`a=x_0 < x_1 < ... < x_n=b`.

The `i`th width is `Delta x_i=x_i-x_(i-1)`. Choose a sample point
`x_i^*` in `[x_(i-1),x_i]`. A sum of the products

`f(x_i^*) Delta x_i`

approximates the accumulated signed amount.

> [!def] Riemann Sum {#def:calculus-sequence-riemann-sum}
> A Riemann sum for `f` on `[a,b]` is
> `sum_(i=1)^n f(x_i^*) Delta x_i`, where
> `a=x_0 < x_1 < ... < x_n=b`, `Delta x_i=x_i-x_(i-1)`, and
> `x_i^*` is chosen from the `i`th subinterval.

For equal-width partitions, `Delta x=(b-a)/n`. Left sums choose
`x_i^*=x_(i-1)`, right sums choose `x_i^*=x_i`, and midpoint sums choose
`x_i^*=(x_(i-1)+x_i)/2`.

| Sum type | Sample point on `[x_(i-1),x_i]` | Typical use |
|---|---|---|
| Left | `x_(i-1)` | Uses beginning-of-subinterval data |
| Right | `x_i` | Uses ending-of-subinterval data |
| Midpoint | `(x_(i-1)+x_i)/2` | Often balances monotone over- and under-estimates |
| General | any `x_i^*` in the subinterval | Records the limit definition |

When `f` is positive, the products look like rectangle areas above the axis.
When `f` is negative, the products are negative signed areas. A Riemann sum is
therefore an area model only after signs are interpreted correctly.

> [!example] A Table Riemann Sum {#ex:integral-riemann-table}
> **Problem.** Estimate the accumulated output from a machine whose rate
> `q(t)` is sampled every two minutes.
> **Setup.** On `[0,6]`, use the left-endpoint values
> `q(0)=5`, `q(2)=9`, and `q(4)=8`, measured in parts per minute.
> **Steps.**
> 1. Divide `[0,6]` into `[0,2]`, `[2,4]`, and `[4,6]`.
> 2. Use width `Delta t=2` minutes on each subinterval.
> 3. Add `5*2 + 9*2 + 8*2`.
> **Answer.** The left Riemann sum is `44` parts.
> **Check.** The unit is `(parts/minute)(minutes)=parts`, so the answer is an
> accumulated amount, not a rate.

### Definite Integral Notation

If the Riemann sums approach the same number as the partition widths shrink to
zero, that number is the definite integral.

> [!def] Definite Integral {#def:calculus-sequence-definite-integral}
> The definite integral `int_a^b f(x) dx` is the common limiting value of
> Riemann sums `sum f(x_i^*) Delta x_i` on `[a,b]`, when that limit exists.

The notation carries several pieces of information.

| Symbol | Meaning |
|---|---|
| `a` | lower endpoint of the input interval |
| `b` | upper endpoint of the input interval |
| `f(x)` | integrand, the quantity being accumulated per unit `x` |
| `dx` | input-width indicator and variable of accumulation |
| `int_a^b` | instruction to accumulate from `a` to `b` |

The letter inside the integral is bound. Thus `int_0^3 f(x) dx` and
`int_0^3 f(t) dt` name the same number if they use the same function and
endpoints. In contrast, `int_0^3 f(x) dt` is not well-formed in this setting:
the integrand and width variable must match the intended input.

> [!example] Exact Integral From A Linear Rate {#ex:integral-linear-rate}
> **Problem.** Evaluate `int_1^4 (2x+1) dx` by interpreting it as signed area.
> **Setup.** The graph is positive on `[1,4]`, so the integral is the area of a
> trapezoid with heights `3` and `9` and base `3`.
> **Steps.**
> 1. Compute the endpoint heights: `2(1)+1=3` and `2(4)+1=9`.
> 2. Use trapezoid area `(1/2)(3+9)(3)`.
> 3. Keep the sign positive because the graph lies above the axis.
> **Answer.** `int_1^4 (2x+1) dx = 18`.
> **Check.** A midpoint rectangle gives height `6` and width `3`, also `18`;
> this agrees because a linear function's average height is its midpoint height.

### Signed Area, Net Change, And Total Area

The definite integral counts area above the input axis positively and area below
the input axis negatively.

> [!def] Signed Area {#def:calculus-sequence-signed-area}
> Signed area on `[a,b]` is area above the input axis minus area below the input
> axis. For an integrable function, `int_a^b f(x) dx` equals signed area when
> the graph is read with this sign convention.

Signed area is also called net area. In rate problems it is net change. Total
geometric area uses absolute value instead: it counts both above-axis and
below-axis regions positively. For velocity, net change is displacement, while
total accumulated distance is `int_a^b |v(t)| dt`.

> [!example] Signed Versus Total Area {#ex:integral-signed-total-area}
> **Problem.** A velocity graph forms a triangle above the time axis from
> `t=0` to `t=2`, with height `6`, and a triangle below the time axis from
> `t=2` to `t=5`, with depth `4`. Find displacement and distance.
> **Setup.** Above-axis area contributes positively. Below-axis area contributes
> negatively to displacement but positively to distance.
> **Steps.**
> 1. Compute positive area `(1/2)(2)(6)=6`.
> 2. Compute below-axis geometric area `(1/2)(3)(4)=6`.
> 3. Subtract for displacement: `6-6`.
> 4. Add absolute areas for distance: `6+6`.
> **Answer.** The displacement is `0` units. The total distance is `12` units.
> **Check.** A zero integral does not mean nothing happened; it means positive
> and negative signed contributions canceled.

### Basic Properties

Integral properties are bookkeeping rules for signed accumulation.

> [!thm] Integral Properties {#thm:calculus-sequence-integral-properties}
> For integrable functions on the relevant intervals:
>
> 1. `int_a^a f(x) dx = 0`.
> 2. `int_a^b f(x) dx = -int_b^a f(x) dx`.
> 3. `int_a^b f(x) dx + int_b^c f(x) dx = int_a^c f(x) dx`.
> 4. `int_a^b (f(x)+g(x)) dx = int_a^b f(x) dx + int_a^b g(x) dx`.
> 5. `int_a^b k f(x) dx = k int_a^b f(x) dx` for constant `k`.
> 6. If `f(x) <= g(x)` on `[a,b]`, then
>    `int_a^b f(x) dx <= int_a^b g(x) dx`.
> 7. If `m <= f(x) <= M` on `[a,b]`, then
>    `m(b-a) <= int_a^b f(x) dx <= M(b-a)`.
>
> [!proof]
> Each rule follows from the same rule for finite Riemann sums, then passing to
> the limiting accumulated value. Reversing orientation changes each width's
> sign. Splitting intervals splits the list of rectangles. Sums and constant
> multiples distribute across rectangle heights. Order and bounds are preserved
> because each width is nonnegative when `a < b`.

These rules are not antiderivative shortcuts. They say how accumulated signed
amounts combine.

> [!example] Use Integral Properties Before Computing {#ex:integral-properties}
> **Problem.** Suppose `int_0^3 f(x) dx=7` and `int_3^8 f(x) dx=-2`. Find
> `int_8^0 f(x) dx` and `int_0^8 (4f(x)-1) dx`.
> **Setup.** Use interval addition, orientation reversal, and linearity.
> **Steps.**
> 1. Add intervals: `int_0^8 f(x) dx = 7 + (-2) = 5`.
> 2. Reverse orientation: `int_8^0 f(x) dx = -5`.
> 3. Use linearity:
>    `int_0^8 (4f(x)-1) dx = 4 int_0^8 f(x) dx - int_0^8 1 dx`.
> 4. Compute the constant integral: `int_0^8 1 dx = 8`.
> **Answer.** `int_8^0 f(x) dx=-5` and
> `int_0^8 (4f(x)-1) dx=12`.
> **Check.** The constant `-1` accumulates over width `8`, so it contributes
> `-8`, not `-1`.

### Accumulation Functions

A definite integral with a variable upper endpoint defines a new function.

> [!def] Accumulation Function {#def:calculus-sequence-accumulation-function}
> If `f` is integrable on intervals beginning at `a`, the accumulation function
> generated by `f` from `a` is `A(x)=int_a^x f(t) dt`.

The input `x` is the stopping point. The dummy variable `t` marks the widths
inside the integral. If `f(t)` is positive, increasing `x` adds positive signed
amount, so `A` increases. If `f(t)` is negative, increasing `x` adds negative
signed amount, so `A` decreases. If `f` changes sign, the accumulation function
records the net effect.

> [!example] Read An Accumulation Function {#ex:integral-accumulation-function}
> **Problem.** Let `A(x)=int_0^x r(t) dt`, where
> `r(t)=3` on `[0,2]`, `r(t)=-1` on `[2,5]`, and `r(t)=4` on `[5,6]`.
> Find `A(6)` and describe where `A` increases or decreases.
> **Setup.** The function `A` accumulates signed rectangular areas from `0` to
> the stopping point.
> **Steps.**
> 1. Accumulate on `[0,2]`: `3*2=6`.
> 2. Accumulate on `[2,5]`: `(-1)*3=-3`.
> 3. Accumulate on `[5,6]`: `4*1=4`.
> 4. Add signed contributions: `6-3+4`.
> **Answer.** `A(6)=7`. The function `A` increases on `[0,2]`, decreases on
> `[2,5]`, and increases on `[5,6]`.
> **Check.** The description follows the sign of the integrand, not the sign of
> the accumulated value.

### Average Value

The average value of a function on `[a,b]` is the constant height that would
produce the same signed accumulation over the same interval.

> [!def] Average Value {#def:calculus-sequence-average-value}
> If `f` is integrable on `[a,b]` and `a < b`, the average value of `f` on
> `[a,b]` is
> `f_avg = (1/(b-a)) int_a^b f(x) dx`.

The formula divides accumulated units by input units. If `f` has units of
liters per minute, then the integral has liters and the average value returns
to liters per minute.

> [!example] Average Value From Accumulation {#ex:integral-average-value}
> **Problem.** A pump rate is `p(t)=10+2t` liters per minute on `[0,5]`.
> Find its average rate.
> **Setup.** Average value is total accumulation divided by interval length.
> **Steps.**
> 1. Interpret `int_0^5 (10+2t) dt` as a trapezoid with heights `10` and `20`.
> 2. Compute total volume `(1/2)(10+20)(5)=75` liters.
> 3. Divide by the interval length `5` minutes.
> **Answer.** The average rate is `15` liters per minute.
> **Check.** Because the rate is linear, the average equals the midpoint value
> `p(2.5)=15`.

### Fundamental Theorem Setup

The central bridge between derivatives and integrals is not a trick for
calculation. It says that continuous local rate and accumulated change are
inverse descriptions.

> [!thm] Fundamental Theorem Setup {#thm:calculus-sequence-ftc-setup}
> If `f` is continuous on an interval containing `a` and `x`, and
> `A(x)=int_a^x f(t) dt`, then the derivative of the accumulation function is
> the integrand: `A'(x)=f(x)`.
>
> [!proof]
> The difference quotient
> `(A(x+h)-A(x))/h` equals `(1/h) int_x^(x+h) f(t) dt`. This is the average
> value of `f` on the short interval from `x` to `x+h`. Continuity makes those
> short-interval averages approach `f(x)` as `h` approaches zero.

This theorem sets up the later computational rule. If `F'(x)=f(x)`, then
`int_a^b f(x) dx=F(b)-F(a)`. That antiderivative formula belongs to later
technique work; in this chapter its role is to confirm the meaning: the net
accumulation of a rate equals the change in a quantity whose derivative is that
rate.

## Working Method

1. Identify the integrand and its units.
2. Identify the input variable, interval, and orientation.
3. Decide whether the question asks for net signed accumulation, total area, or
   average value.
4. Approximate with Riemann sums or compute from simple geometry when possible.
5. Use properties only when the interval, sign, and constant factors are clear.
6. Check units and ask whether cancellation is mathematically possible.

> [!thm] Integral Meaning Test {#thm:calculus-sequence-integral-meaning-test}
> A solution using integral meaning is complete when it states the accumulated
> quantity, builds or interprets the Riemann-sum structure, handles signs and
> orientation, preserves units, and distinguishes net accumulation from total
> amount when the context requires it.
>
> [!proof]
> The accumulated quantity and units identify what the integral can measure.
> The Riemann-sum structure justifies the definite-integral notation. Sign and
> orientation rules determine whether contributions add or cancel. The final
> distinction between net and total amount prevents an area picture or an
> antiderivative formula from answering the wrong question.

## Common Failure Modes

The first common failure is treating every integral as positive area. The
repair is to mark which parts of the graph lie above and below the axis before
adding.

The second common failure is dropping units. The repair is to multiply the
integrand unit by the input unit in every setup.

The third common failure is confusing `int_a^x f(t) dt` with `f(x)`. The repair
is to read the integral as a new accumulation function and then use the
Fundamental Theorem setup to relate its derivative to `f`.

## Practice Directions

- Build a left, right, and midpoint Riemann sum for a table of rate data.
- Draw a signed-area sketch for a graph with one above-axis and one below-axis
  region.
- Rewrite an integral with reversed limits and explain the sign change.
- Define `A(x)=int_a^x f(t) dt` from a sign chart of `f`, then describe where
  `A` increases and decreases.
- Compute an average value from a simple geometric integral.
- Explain why `int_a^b |v(t)| dt` answers a different question from
  `int_a^b v(t) dt`.

## Replies

To the first objection: area is a useful model only after sign has been
specified. The integral measures signed accumulation; ordinary geometric area
requires absolute values or separate positive pieces.

To the second objection: antiderivatives are powerful because the Fundamental
Theorem connects them to accumulation. Without the accumulation meaning, the
formula `F(b)-F(a)` is only a procedure and gives little protection against
wrong units, wrong signs, or the wrong kind of total.
