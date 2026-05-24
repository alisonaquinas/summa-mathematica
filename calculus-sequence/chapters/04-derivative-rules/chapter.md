---
title: Derivative Rules
status: tested
sources:
  - calculus-sequence-repo-derived section 4
kg_deps:
  def:calculus-sequence-derivative-rule:
    - def:calculus-sequence-derivative-function
  def:calculus-sequence-linearity-rules:
    - def:calculus-sequence-derivative-rule
  def:calculus-sequence-power-rule:
    - def:calculus-sequence-derivative-rule
  def:calculus-sequence-product-rule:
    - def:calculus-sequence-derivative-rule
  def:calculus-sequence-quotient-rule:
    - def:calculus-sequence-product-rule
  def:calculus-sequence-chain-rule:
    - def:calculus-sequence-derivative-rule
  def:calculus-sequence-standard-function-rules:
    - def:calculus-sequence-derivative-rule
  def:calculus-sequence-implicit-differentiation:
    - def:calculus-sequence-chain-rule
  thm:calculus-sequence-derivative-rules-test:
    - def:calculus-sequence-linearity-rules
    - def:calculus-sequence-power-rule
    - def:calculus-sequence-product-rule
    - def:calculus-sequence-quotient-rule
    - def:calculus-sequence-chain-rule
    - def:calculus-sequence-standard-function-rules
    - def:calculus-sequence-implicit-differentiation
exports:
  - def:calculus-sequence-derivative-rule
  - def:calculus-sequence-linearity-rules
  - def:calculus-sequence-power-rule
  - def:calculus-sequence-product-rule
  - def:calculus-sequence-quotient-rule
  - def:calculus-sequence-chain-rule
  - def:calculus-sequence-standard-function-rules
  - def:calculus-sequence-implicit-differentiation
  - thm:calculus-sequence-derivative-rules-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should derivative rules turn the limit definition into efficient
calculation without hiding the function being differentiated?

## Learning Targets

- Use constant, sum, difference, constant-multiple, and power rules with
  correct scope.
- Choose between product, quotient, and chain rules by decomposing the
  expression before differentiating.
- Differentiate the basic trigonometric, inverse trigonometric, exponential,
  and logarithmic functions used in first-year calculus.
- Use implicit differentiation when an equation defines variables together
  instead of solving explicitly for one variable.
- Give proof intuition for the power, product, quotient, and chain rules from
  the derivative definition or from earlier accepted rules.
- Check a derivative by units, local behavior, a simple input, or an equivalent
  rewrite.

## Prerequisites

This chapter uses the derivative at a point, the derivative function, limit
laws, continuity laws, algebraic simplification, trigonometric identities,
exponential and logarithmic notation, and the distinction between a point
value and a function rule. The source spine is the repository-owned Calculus
Sequence scope note. External calculus texts were used only as boundary checks
for standard topic scope and terminology; no external prose or example sequence
was used for drafting.

## Objections

One objection says that derivative rules are just formulas to memorize, so the
fastest path is to list them and drill.

Another objection says that because every rule comes from the limit definition,
a learner should avoid the rules and compute each derivative from first
principles.

## On The Contrary

A derivative rule is useful only because it preserves the same local rate that
the limit definition measures. The rule is neither a memory trick nor a
replacement for meaning; it is a controlled shortcut.

## Main Answer

Derivative rules work by matching the structure of a function to a justified
operation on derivatives. Before differentiating, name the outer structure:
sum, scalar multiple, power, product, quotient, composition, standard
function, or implicit equation. After differentiating, check that the result
still reports the local rate of the original function.

> [!def] Derivative Rule {#def:calculus-sequence-derivative-rule}
> A derivative rule is a theorem that computes the derivative of a structured
> function from simpler derivative information while preserving the derivative
> meaning as a limiting local rate.

The phrase "structured function" is the guardrail. The expression
`(x^2+1)sin x` is not a sum, even though it contains a plus sign inside one
factor. Its top-level operation is multiplication, so the product rule applies
first. The expression `sin(x^2+1)` is not a product; it is a composition with
outer function `sin u` and inner function `u=x^2+1`, so the chain rule applies.

### Linearity And Constants

The simplest rules come from limit laws.

> [!def] Linearity Rules {#def:calculus-sequence-linearity-rules}
> If `f` and `g` are differentiable at `x`, and `c` is a constant, then
> `(f+g)' = f' + g'`, `(f-g)' = f' - g'`, and `(cf)' = c f'`. Also, the
> derivative of a constant function is `0`.

Proof intuition: the difference quotient of a sum splits into the sum of two
difference quotients, and the difference quotient of `cf` pulls out the
constant `c`. A constant function has numerator `c-c=0`, so every allowed
difference quotient is `0`.

For `F(x)=7x^3-5x+11`, the derivative is

`F'(x)=7(x^3)'-5(x)'+(11)'`.

The constant term disappears, while the scalar coefficients stay attached to
the derivatives of the variable terms.

### Power Rule

> [!def] Power Rule {#def:calculus-sequence-power-rule}
> For a real exponent `n` in the elementary cases where `x^n` is defined on
> the interval under discussion, the derivative is
> `(x^n)' = n x^(n-1)`.

For positive integers, the rule can be seen directly from the difference
quotient:

`((x+h)^n-x^n)/h`.

Expanding `(x+h)^n` gives one linear-in-`h` term, `n x^(n-1) h`, plus terms
with higher powers of `h`. Dividing by `h` leaves `n x^(n-1)` plus terms that
contain a remaining factor of `h`, and those extra terms vanish as `h -> 0`.

For fractional and negative powers, the same formula is used on intervals
where the function is defined and differentiable. Domain still matters:
`d/dx sqrt(x)=1/(2sqrt(x))` applies for `x>0`; it does not create a two-sided
derivative at `x=0`.

Using linearity and the power rule,

`d/dx (7x^3-5x+11) = 21x^2-5`.

### Product Rule

> [!def] Product Rule {#def:calculus-sequence-product-rule}
> If `f` and `g` are differentiable at `x`, then
> `(fg)' = f'g + fg'`.

Proof intuition: the change in a product has two first-order contributions.
One factor changes while the other is held near its old value, and then the
other factor changes. Algebraically,

`f(x+h)g(x+h)-f(x)g(x)`

can be rewritten by adding and subtracting `f(x+h)g(x)`. After dividing by
`h`, one term approaches `f'(x)g(x)` and the other approaches `f(x)g'(x)`.

For `y=(x^2+1)sin x`, use `f=x^2+1` and `g=sin x`:

`y' = (2x)sin x + (x^2+1)cos x`.

The tempting answer `2x cos x` treats the expression as if both factors could
be differentiated and multiplied. That is not a derivative rule.

### Quotient Rule

> [!def] Quotient Rule {#def:calculus-sequence-quotient-rule}
> If `f` and `g` are differentiable at `x` and `g(x) != 0`, then
> `(f/g)' = (f'g - fg')/g^2`.

The quotient rule is not a new kind of local change; it follows from the
product rule and the chain rule applied to `f g^(-1)`. The denominator
condition is part of the rule. A quotient derivative cannot be asserted at a
point where the original quotient is undefined.

For

`R(x)=(x^2+3)/(x-4)`,

with `f=x^2+3` and `g=x-4`,

`R'(x)=((2x)(x-4)-(x^2+3)(1))/(x-4)^2`.

This simplifies to

`R'(x)=(x^2-8x-3)/(x-4)^2`, for `x != 4`.

The restriction `x != 4` belongs to the original function and to the derivative
formula.

### Chain Rule

> [!def] Chain Rule {#def:calculus-sequence-chain-rule}
> If `g` is differentiable at `x` and `f` is differentiable at `g(x)`, then
> `(f(g(x)))' = f'(g(x))g'(x)`.

Proof intuition: a small change in `x` first produces a small change in the
inside quantity `u=g(x)`, and the outer function then changes with respect to
`u`. The total local rate multiplies these two rates:

`change in f approx (rate of f with respect to u)(change in u)`,

and

`change in u approx (rate of u with respect to x)(change in x)`.

Therefore the local rate with respect to `x` is the product of the two local
rates.

For `y=(3x^2-1)^5`, the outer function is `u^5` and the inner function is
`u=3x^2-1`. The derivative is

`y' = 5(3x^2-1)^4(6x)`.

For `y=sin(x^2+1)`, the outer function is `sin u` and the inner function is
`u=x^2+1`, so

`y' = cos(x^2+1)(2x)`.

The chain rule is also what makes many product and quotient computations
shorter after rewriting. For example,

`d/dx (x^2+1)^(-1) = -1(x^2+1)^(-2)(2x)`.

### Standard Function Rules

> [!def] Standard Function Rules {#def:calculus-sequence-standard-function-rules}
> The standard first-year derivative rules include
> `(sin x)'=cos x`, `(cos x)'=-sin x`, `(tan x)'=sec^2 x`,
> `(e^x)'=e^x`, `(a^x)'=a^x ln a` for `a>0`, `(ln x)'=1/x` for `x>0`,
> `(log_a x)'=1/(x ln a)` for `a>0`, `a != 1`, and the inverse trigonometric
> derivatives on their domains.

The common inverse trigonometric rules are

| Function | Derivative | Domain note |
|---|---|---|
| `arcsin x` | `1/sqrt(1-x^2)` | `-1 < x < 1` |
| `arccos x` | `-1/sqrt(1-x^2)` | `-1 < x < 1` |
| `arctan x` | `1/(1+x^2)` | all real `x` |

These rules still require expression structure. In

`H(x)=e^(2x) ln(1+x^2)`,

the top-level operation is a product. The first factor also needs the chain
rule, and the second factor needs the logarithm rule plus the chain rule:

`H'(x)=2e^(2x)ln(1+x^2)+e^(2x)(2x/(1+x^2))`.

The logarithm factor requires `1+x^2>0`, which is true for every real `x`;
the derivative formula therefore has no extra real-domain exclusion.

### Implicit Differentiation

> [!def] Implicit Differentiation {#def:calculus-sequence-implicit-differentiation}
> Implicit differentiation differentiates both sides of an equation relating
> `x` and `y`, treating `y` as a differentiable function of `x`, then solves
> for `dy/dx` when possible.

The chain rule is the key. If `y` depends on `x`, then

`d/dx (y^2) = 2y dy/dx`,

not merely `2y`. The missing factor `dy/dx` records the rate at which the
dependent variable changes with respect to `x`.

For the circle

`x^2+y^2=25`,

differentiate both sides:

`2x + 2y dy/dx = 0`.

Solving gives

`dy/dx = -x/y`,

where `y != 0`. The formula says the tangent is horizontal when `x=0` and
vertical behavior occurs where solving for `dy/dx` would require division by
`0`. That matches the geometry of a circle.

### Rule Stacks

Most real computations use more than one rule. A rule stack is an ordered list
of the outer operation and the rules needed inside its pieces.

| Expression | Top-level structure | Rule stack |
|---|---|---|
| `(x^2+1)sin x` | product | product, power, sine |
| `sin(x^2+1)` | composition | chain, sine, sum, power |
| `(x^2+3)/(x-4)` | quotient | quotient, power |
| `e^(2x)ln(1+x^2)` | product | product, chain, exponential, logarithm |
| `x^2+y^2=25` | implicit equation | differentiate both sides, chain, solve |

A learner should write the top-level structure before writing the derivative.
This one line prevents most rule-choice errors.

> [!example] Product Versus Chain {#ex:derivative-product-versus-chain}
> **Problem.** Differentiate `A(x)=(x^2+1)sin x` and
> `B(x)=sin(x^2+1)`.
>
> **Setup.** The two expressions contain the same pieces, but their top-level
> structures differ.
>
> **Steps.**
> 1. For `A`, identify a product: `f=x^2+1`, `g=sin x`.
> 2. Apply the product rule: `A'=f'g+fg'`.
> 3. For `B`, identify a composition: outer `sin u`, inner `u=x^2+1`.
> 4. Apply the chain rule: `B'=cos(u)u'`.
>
> **Answer.** `A'(x)=2x sin x+(x^2+1)cos x`, while
> `B'(x)=2x cos(x^2+1)`.
>
> **Check.** The answers have different forms because multiplication outside
> a sine and addition inside a sine are different structures.

> [!example] Quotient With Domain Check {#ex:derivative-quotient-domain}
> **Problem.** Differentiate `R(x)=(x^2+3)/(x-4)`.
>
> **Setup.** The original function is undefined at `x=4`, so the derivative
> can only be discussed for `x != 4`.
>
> **Steps.**
> 1. Set `f=x^2+3` and `g=x-4`.
> 2. Compute `f'=2x` and `g'=1`.
> 3. Use `(f/g)'=(f'g-fg')/g^2`.
> 4. Simplify the numerator.
>
> **Answer.** `R'(x)=(x^2-8x-3)/(x-4)^2`, for `x != 4`.
>
> **Check.** The denominator restriction remains visible; differentiating did
> not repair the hole in the original quotient.

> [!example] Chain Rule Stack {#ex:derivative-chain-stack}
> **Problem.** Differentiate `P(x)=sqrt(1+tan x)`.
>
> **Setup.** Rewrite the square root as a power:
> `P(x)=(1+tan x)^(1/2)`.
>
> **Steps.**
> 1. Outer function: `u^(1/2)`.
> 2. Inner function: `u=1+tan x`.
> 3. Differentiate the outer function: `(1/2)u^(-1/2)`.
> 4. Differentiate the inner function: `sec^2 x`.
> 5. Multiply by the chain rule.
>
> **Answer.** `P'(x)=sec^2 x/(2sqrt(1+tan x))`, at points where the original
> square root is defined and the tangent is defined.
>
> **Check.** The derivative has a domain condition inherited from both `tan x`
> and `sqrt(1+tan x)`.

> [!example] Implicit Circle Slope {#ex:derivative-implicit-circle}
> **Problem.** For `x^2+y^2=25`, find `dy/dx` at the point `(3,4)`.
>
> **Setup.** Treat `y` as a differentiable function of `x` near the point.
>
> **Steps.**
> 1. Differentiate both sides: `2x+2y dy/dx=0`.
> 2. Solve for `dy/dx`: `dy/dx=-x/y`.
> 3. Substitute `(x,y)=(3,4)`.
>
> **Answer.** The slope is `-3/4`.
>
> **Check.** The point satisfies the original equation, and `y=4` is nonzero,
> so solving for `dy/dx` at that point is legitimate.

> [!thm] Derivative Rules Test {#thm:calculus-sequence-derivative-rules-test}
> A derivative-rules solution is complete when it identifies the top-level
> structure, applies only rules whose hypotheses and domains hold, carries
> required inner derivatives through the chain rule, and checks the resulting
> derivative against the original function rather than against a memorized
> pattern.
>
> [!proof]
> Identifying the top-level structure chooses the theorem that applies to the
> original function. The hypotheses and domain checks prevent rules from being
> asserted where the function or the needed derivative is not defined. Inner
> derivatives preserve the local-rate meaning through composition. The final
> check compares the answer with the original object, so algebraic rewrites and
> rule shortcuts cannot silently change the problem.

## Working Method

1. Mark the top-level structure of the expression or equation.
2. Record any domain restrictions before differentiating.
3. Apply the rule for the top-level structure.
4. Differentiate each simpler piece, using the chain rule for every
   composition.
5. Simplify only after the rule application is structurally correct.
6. Check by a simple input, unit meaning, domain restriction, or equivalent
   rewrite.

## Common Failure Modes

- Multiplying the derivatives of two factors instead of using the product
  rule.
- Dropping the inner derivative in a chain-rule calculation.
- Applying the quotient rule at a point where the denominator is zero.
- Differentiating `y^n` implicitly as `n y^(n-1)` without the factor `dy/dx`.
- Simplifying a function first and forgetting the original domain restriction.
- Treating inverse trigonometric derivative formulas as if their domain
  restrictions were optional.

## Practice Directions

1. For every expression, write the top-level structure before computing.
2. Include at least one problem where rewriting avoids a quotient rule and
   compare the two answers.
3. Include at least one composition with three nested layers.
4. Include one implicit equation and state where solving for `dy/dx` fails.
5. For every logarithmic or inverse trigonometric derivative, record the domain
   on which the formula is being used.

## Replies

To the first objection: memorized formulas are fragile unless the learner can
see the function structure that triggers each formula. The product, quotient,
and chain rules often compete in the same expression, and only the top-level
structure decides which one starts the calculation.

To the second objection: the limit definition remains the meaning and the
source of proof intuition, but recalculating every derivative from first
principles would obscure later calculus. Rules are justified shortcuts whose
work must remain visible through hypotheses, structure, and checks.
