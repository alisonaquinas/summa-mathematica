---
title: Applications Of Derivatives
status: tested
sources:
  - calculus-sequence-repo-derived section 5
kg_deps:
  def:calculus-sequence-critical-number:
    - def:calculus-sequence-derivative-function
  thm:calculus-sequence-extreme-value-method:
    - def:calculus-sequence-critical-number
    - thm:calculus-sequence-continuity-test
  thm:calculus-sequence-monotonicity-concavity-test:
    - def:calculus-sequence-derivative-function
  def:calculus-sequence-optimization-model:
    - thm:calculus-sequence-extreme-value-method
  def:calculus-sequence-linearization:
    - def:calculus-sequence-derivative-at-a-point
  def:calculus-sequence-related-rates-model:
    - def:calculus-sequence-implicit-differentiation
  thm:calculus-sequence-applications-of-derivatives-test:
    - thm:calculus-sequence-extreme-value-method
    - thm:calculus-sequence-monotonicity-concavity-test
    - def:calculus-sequence-optimization-model
    - def:calculus-sequence-linearization
    - def:calculus-sequence-related-rates-model
exports:
  - def:calculus-sequence-applications-of-derivatives
  - def:calculus-sequence-critical-number
  - thm:calculus-sequence-extreme-value-method
  - thm:calculus-sequence-monotonicity-concavity-test
  - def:calculus-sequence-optimization-model
  - def:calculus-sequence-linearization
  - def:calculus-sequence-related-rates-model
  - thm:calculus-sequence-applications-of-derivatives-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should derivatives be used to decide shape, estimate values, and solve
modeling problems without turning every word problem into a memorized pattern?

## Learning Targets

- Find absolute and local extrema using domain, endpoint, and critical-number
  evidence.
- Use first- and second-derivative signs to decide monotonicity, concavity,
  and curve shape.
- Build optimization models from variables, constraints, units, and feasible
  intervals.
- Use linearization and differentials for controlled local estimates.
- Set up related-rates equations before differentiating with respect to time.
- Recognize when asymptotes, Newton's method, and L'Hopital's rule are
  legitimate derivative applications.
- Check every applied answer against the original domain, units, and question.

## Prerequisites

This chapter uses continuity, derivative meaning, derivative notation,
derivative rules, implicit differentiation, tangent-line approximation, and
basic algebraic modeling. The source spine is the repository-owned Calculus
Sequence scope note. External calculus texts were used only as boundary checks
for standard topic coverage; no external prose, example order, or numeric
problem sequence was used for drafting.

## Objections

One objection says derivative applications are a bag of tricks: maximize here,
draw a sign chart there, plug into a linear approximation when asked.

Another objection says that a derivative only describes a tiny local change,
so it cannot justify global conclusions such as an absolute maximum or a best
design.

## On The Contrary

A derivative is local evidence, but calculus turns local evidence into reliable
decisions when the domain, hypotheses, and endpoint checks are made explicit.

## Main Answer

Derivative applications ask one governing question: how does local rate
evidence constrain a function or a model? The answer depends on the task. To
find an extreme value, combine derivative evidence with endpoints and
undefined-derivative points. To sketch shape, read signs of `f'` and `f''`.
To optimize, build one objective function on one feasible interval before
differentiating. To estimate, replace the function locally by its tangent
line. To solve related rates, differentiate a relation among variables with
respect to time.

> [!def] Applications Of Derivatives {#def:calculus-sequence-applications-of-derivatives}
> An application of derivatives uses derivative information about local rate,
> slope, or curvature to answer a question about behavior, estimation, or a
> model, while keeping the original domain, units, and hypotheses visible.

The method is not "take a derivative and set it equal to zero." That step is
often useful, but it is only one part of a larger test. Endpoints, domain
restrictions, units, and the original question decide whether a derivative
calculation answers the problem.

### Extrema And Critical Numbers

An absolute maximum or minimum compares all allowed points. A local maximum or
minimum compares nearby allowed points.

> [!def] Critical Number {#def:calculus-sequence-critical-number}
> Let `f` be defined at `c`. The number `c` is a critical number of `f` when
> `f'(c)=0` or when `f'(c)` does not exist.

Critical numbers are candidates, not conclusions. Endpoints of a closed
interval are also candidates for absolute extrema.

> [!thm] Extreme Value Method {#thm:calculus-sequence-extreme-value-method}
> If `f` is continuous on `[a,b]`, then an absolute maximum and an absolute
> minimum occur on `[a,b]`. To find them, evaluate `f` at endpoints and at
> critical numbers in `(a,b)`, then compare the resulting values.
>
> [!proof]
> Continuity on a closed interval guarantees existence of absolute extrema by
> the extreme-value principle from continuity. If an absolute extreme occurs in
> the interior and `f'` exists there, the tangent slope must be `0`; otherwise
> the derivative does not exist. Hence every interior absolute extreme is among
> the critical numbers. Endpoints must be checked separately because one-sided
> endpoint behavior need not make `f'=0`.

For `f(x)=x^3-3x^2+1` on `[-1,4]`, compute

`f'(x)=3x^2-6x=3x(x-2)`.

The interior critical numbers are `0` and `2`. Compare:

| Candidate | `f(x)` |
|---:|---:|
| `-1` | `-3` |
| `0` | `1` |
| `2` | `-3` |
| `4` | `17` |

The absolute minimum value is `-3`, attained at `x=-1` and `x=2`. The
absolute maximum value is `17`, attained at `x=4`. The endpoint `4` wins even
though it is not a critical number.

### Monotonicity, Concavity, And Shape

> [!thm] Monotonicity And Concavity Test {#thm:calculus-sequence-monotonicity-concavity-test}
> On an interval where `f` is differentiable, `f'>0` implies that `f` is
> increasing and `f'<0` implies that `f` is decreasing. On an interval where
> `f''` exists, `f''>0` means the graph is concave up and `f''<0` means the
> graph is concave down. A concavity change at a point of the graph gives an
> inflection point.
>
> [!proof]
> The Mean Value Theorem says that for two inputs in a differentiable interval,
> the average rate between them equals `f'(c)` for some interior `c`. If all
> such derivative values are positive, later outputs are larger; if all are
> negative, later outputs are smaller. The same reasoning applied to `f'`
> shows whether slopes are increasing or decreasing, which is concavity.

For `g(x)=x^4-4x^2`, the first two derivatives are

`g'(x)=4x(x^2-2)` and `g''(x)=12x^2-8`.

The first derivative changes sign at `-sqrt(2)`, `0`, and `sqrt(2)`:

| Interval | Sign of `g'` | Behavior |
|---|---:|---|
| `(-infty,-sqrt(2))` | negative | decreasing |
| `(-sqrt(2),0)` | positive | increasing |
| `(0,sqrt(2))` | negative | decreasing |
| `(sqrt(2),infty)` | positive | increasing |

Thus `x=-sqrt(2)` and `x=sqrt(2)` are local minima, while `x=0` is a local
maximum. Concavity changes where `12x^2-8=0`, so at
`x=+-sqrt(2/3)`. The graph is concave up outside those points and concave down
between them.

Asymptotes add long-range shape information. Vertical asymptotes come from
infinite behavior near excluded inputs. Horizontal or slant asymptotes come
from end behavior as `x -> +-infty`. Derivatives do not replace limit checks,
but `f'` and `f''` say how the graph approaches those limiting shapes.

### Optimization Models

> [!def] Optimization Model {#def:calculus-sequence-optimization-model}
> An optimization model is a one-variable objective function together with a
> feasible domain, obtained from the quantities and constraints in an applied
> problem before derivative tests are used.

The order matters.

1. Name the quantity to optimize.
2. Introduce variables and units.
3. Use constraints to write the objective as one function of one variable.
4. State the feasible interval.
5. Use critical numbers and endpoints.
6. Answer in the original units.

Example: A rectangular field borders a straight river. Only the other three
sides need fencing, and `120` meters of fence are available. Let `x` be each
side perpendicular to the river and `y` be the side parallel to it. The fence
constraint is

`2x+y=120`, so `y=120-2x`.

Area is

`A(x)=xy=x(120-2x)=120x-2x^2`,

with feasible interval `0 <= x <= 60`. Then

`A'(x)=120-4x`, so the only interior critical number is `x=30`.

Compare endpoints and the critical number:

`A(0)=0`, `A(30)=1800`, `A(60)=0`.

The largest area is `1800` square meters, using `x=30` meters and `y=60`
meters. The units and interval check matter: a negative side length or a fourth
fence side would be a different problem.

### Linearization And Differentials

> [!def] Linearization {#def:calculus-sequence-linearization}
> If `f` is differentiable at `a`, the linearization of `f` at `a` is
> `L(x)=f(a)+f'(a)(x-a)`. The differential form is
> `dy approx f'(a) dx` for a small input change `dx`.

Linearization is a local estimate, not a global identity. For
`f(x)=sqrt(x)` near `a=25`,

`f(25)=5` and `f'(x)=1/(2sqrt(x))`, so `f'(25)=1/10`.

Thus

`sqrt(25.6) approx 5 + (1/10)(0.6) = 5.06`.

This estimate is plausible because `25.6` is close to `25`. It would be poor
evidence for `sqrt(80)`.

Differentials use the same idea for propagated error. If a measured square has
side length `s=10` centimeters with possible error `ds=0.03` centimeters, then
area `A=s^2` has

`dA approx 2s ds = 2(10)(0.03)=0.6`

square centimeters of possible area error.

### Related Rates

> [!def] Related Rates Model {#def:calculus-sequence-related-rates-model}
> A related-rates model uses an equation connecting time-dependent quantities,
> differentiates that equation with respect to time, and substitutes known
> values only after differentiating.

The warning "after differentiating" prevents a common error. If `x` changes
with time, then `d(x^2)/dt=2x dx/dt`, not `2x`.

Example: A ladder `13` meters long slides down a wall. Let `x` be the distance
from the wall and `y` the height on the wall. Then

`x^2+y^2=169`.

Differentiate with respect to time:

`2x dx/dt + 2y dy/dt = 0`.

Suppose the foot moves away at `dx/dt=0.8` meters per second when `x=5`.
Then `y=12`, and

`2(5)(0.8)+2(12)dy/dt=0`.

So

`dy/dt=-8/24=-1/3`.

The top of the ladder is moving downward at `1/3` meter per second. The
negative sign belongs to the chosen positive direction for `y`.

### Newton's Method And L'Hopital's Rule

Newton's method uses tangent lines to approximate roots. If `f(x)=0` and
`f'(x_n) != 0`, the next tangent-line estimate is

`x_(n+1)=x_n - f(x_n)/f'(x_n)`.

For `f(x)=x^2-10` and starting value `x_0=3`, the next estimate is

`x_1=3 - (-1)/6 = 19/6`.

The method is local. A poor starting value, a small derivative, or a nearby
turning point can make it fail.

L'Hopital's rule is also derivative-based, but only for indeterminate limit
forms such as `0/0` or `infty/infty`, with the needed differentiability
conditions. For example,

`lim_{x -> 0} (sin x)/x`

has the `0/0` form, and differentiating numerator and denominator gives

`lim_{x -> 0} cos x / 1 = 1`.

The rule does not apply merely because a quotient contains difficult
functions. The indeterminate form and hypotheses come first.

> [!example] Curve Sketching From Derivative Evidence {#ex:applications-curve-sketch}
> **Problem.** Describe the increasing, decreasing, and concavity behavior of
> `g(x)=x^4-4x^2`.
>
> **Setup.** Use `g'` for monotonicity and `g''` for concavity.
>
> **Steps.**
> 1. Compute `g'(x)=4x(x^2-2)`.
> 2. Make a sign chart on intervals cut by `-sqrt(2)`, `0`, and `sqrt(2)`.
> 3. Compute `g''(x)=12x^2-8`.
> 4. Make a second sign chart on intervals cut by `+-sqrt(2/3)`.
>
> **Answer.** The function decreases on `(-infty,-sqrt(2))`, increases on
> `(-sqrt(2),0)`, decreases on `(0,sqrt(2))`, and increases on
> `(sqrt(2),infty)`. It is concave up outside `+-sqrt(2/3)` and concave down
> between those points.
>
> **Check.** The conclusion uses signs on intervals, not isolated derivative
> values.

> [!example] Closed-Interval Extreme Values {#ex:applications-closed-interval}
> **Problem.** Find the absolute extrema of `f(x)=x^3-3x^2+1` on `[-1,4]`.
>
> **Setup.** Since `f` is continuous on a closed interval, endpoints and
> interior critical numbers are enough.
>
> **Steps.**
> 1. Compute `f'(x)=3x(x-2)`.
> 2. List candidates: `-1`, `0`, `2`, `4`.
> 3. Evaluate: `f(-1)=-3`, `f(0)=1`, `f(2)=-3`, `f(4)=17`.
>
> **Answer.** Absolute minimum value `-3` occurs at `x=-1` and `x=2`.
> Absolute maximum value `17` occurs at `x=4`.
>
> **Check.** The endpoint maximum would be missed by solving only `f'=0`.

> [!example] Fence Optimization {#ex:applications-fence-optimization}
> **Problem.** With `120` meters of fence and one side along a river, maximize
> rectangular area.
>
> **Setup.** If `x` is each perpendicular side and `y` is the side parallel to
> the river, then `2x+y=120`.
>
> **Steps.**
> 1. Write `A=xy`.
> 2. Substitute `y=120-2x` to get `A(x)=120x-2x^2`.
> 3. Use `0 <= x <= 60`.
> 4. Solve `A'(x)=120-4x=0`, so `x=30`.
> 5. Compare with endpoints.
>
> **Answer.** Use `x=30` meters and `y=60` meters, giving maximum area
> `1800` square meters.
>
> **Check.** The feasible interval and units match the original fence problem.

> [!example] Linear Estimate With Units {#ex:applications-linearization}
> **Problem.** Estimate `sqrt(25.6)` using a nearby exact square.
>
> **Setup.** Use `f(x)=sqrt(x)` at `a=25`.
>
> **Steps.**
> 1. Compute `f(25)=5`.
> 2. Compute `f'(25)=1/10`.
> 3. Use `L(x)=5+(1/10)(x-25)`.
>
> **Answer.** `sqrt(25.6) approx 5.06`.
>
> **Check.** The input change is `0.6`, small compared with `25`, so a local
> line is reasonable.

> [!example] Ladder Related Rate {#ex:applications-related-rates}
> **Problem.** A `13` meter ladder slides with its foot moving away from the
> wall at `0.8` meters per second. How fast is the top moving when the foot is
> `5` meters from the wall?
>
> **Setup.** Let `x` be foot distance and `y` be wall height.
>
> **Steps.**
> 1. Write `x^2+y^2=169`.
> 2. Differentiate: `2x dx/dt + 2y dy/dt=0`.
> 3. At `x=5`, compute `y=12`.
> 4. Substitute `dx/dt=0.8`.
>
> **Answer.** `dy/dt=-1/3` meter per second. The top moves downward at
> `1/3` meter per second.
>
> **Check.** Values were substituted after differentiating, and the sign
> matches the direction of motion.

> [!example] Newton Step And Limit Check {#ex:applications-newton-lhopital}
> **Problem.** Take one Newton step for `x^2-10=0` from `x_0=3`, and state why
> L'Hopital's rule applies to `lim_(x -> 0) sin x / x`.
>
> **Setup.** Newton's method uses tangent lines. L'Hopital's rule requires an
> indeterminate quotient form and differentiability.
>
> **Steps.**
> 1. For `f(x)=x^2-10`, compute `f(3)=-1` and `f'(3)=6`.
> 2. Use `x_1=x_0-f(x_0)/f'(x_0)`.
> 3. For the limit, check the form: numerator and denominator both approach
> zero.
> 4. Differentiate numerator and denominator.
>
> **Answer.** `x_1=19/6`. The limit is `1` because the differentiated quotient
> tends to `cos 0 / 1 = 1`.
>
> **Check.** Both derivative uses state their hypotheses before calculating.

> [!thm] Applications Of Derivatives Test {#thm:calculus-sequence-applications-of-derivatives-test}
> A derivative-application solution is complete when it identifies the
> quantity being studied, states the domain and hypotheses, chooses the
> derivative evidence needed for the task, checks endpoints or exceptional
> points when relevant, and reports the result in the language and units of
> the original problem.
>
> [!proof]
> The studied quantity fixes the function or relation. Domain and hypotheses
> decide whether derivative tests, closed-interval comparisons, related-rate
> differentiation, Newton steps, or L'Hopital's rule are legitimate. Endpoint
> and exceptional-point checks prevent local evidence from being mistaken for
> a global answer. Returning to the original language verifies that the
> derivative calculation answered the actual question.

## Working Method

1. Name the target: extreme value, shape, estimate, rate relation, root, or
   limit.
2. Write the function or equation before differentiating.
3. Record domain, units, and hypotheses.
4. Use the derivative evidence that matches the target.
5. Check endpoints, critical numbers, asymptotes, or exceptional cases as the
   target requires.
6. Translate the result back into the original question.

## Common Failure Modes

- Setting `f'=0` and forgetting endpoints or undefined-derivative points.
- Calling a critical number a maximum without a sign chart, second-derivative
  test, or closed-interval comparison.
- Optimizing before reducing the model to one objective function on a feasible
  interval.
- Substituting numerical values into a related-rates equation before
  differentiating.
- Treating a linearization as exact far from the base point.
- Using L'Hopital's rule without first checking an indeterminate form.
- Dropping units after a derivative calculation in an applied setting.

## Practice Directions

1. For each extrema problem, list endpoints and critical numbers before
   comparing values.
2. For each curve-sketching problem, make separate sign charts for `f'` and
   `f''`.
3. For each optimization problem, state variables, constraints, objective,
   feasible interval, and units.
4. For each related-rates problem, differentiate the symbolic relation before
   substituting measured values.
5. For each estimate or numerical method, state why the base point or starting
   value is local enough to be useful.

## Replies

To the first objection: there are recognizable problem types, but the method
is not pattern matching. The same derivative calculation can serve different
purposes depending on the target, domain, and verification test.

To the second objection: local derivative evidence becomes global only when
paired with hypotheses such as continuity on a closed interval, the Mean Value
Theorem, sign charts over a whole interval, or a feasible-domain comparison.
