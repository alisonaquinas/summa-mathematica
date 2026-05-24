---
title: Polynomials
status: tested
sources:
  - algebra-foundations-repo-derived section 7
kg_deps:
  def:polynomial-standard-form:
    - def:algebra-foundations-polynomials
  def:degree-leading-term-and-coefficient:
    - def:polynomial-standard-form
  def:polynomial-zeros-and-multiplicity:
    - def:polynomial-standard-form
  def:polynomial-division:
    - def:polynomial-standard-form
  thm:polynomial-operation-closure:
    - def:polynomial-standard-form
  thm:polynomial-division-identity:
    - def:polynomial-division
  thm:remainder-and-factor-theorems:
    - def:polynomial-division
    - def:polynomial-zeros-and-multiplicity
  thm:polynomial-graph-behavior-test:
    - def:degree-leading-term-and-coefficient
    - def:polynomial-zeros-and-multiplicity
exports:
  - def:algebra-foundations-polynomials
  - def:polynomial-standard-form
  - def:degree-leading-term-and-coefficient
  - def:polynomial-zeros-and-multiplicity
  - def:polynomial-division
  - thm:polynomial-operation-closure
  - thm:polynomial-division-identity
  - thm:remainder-and-factor-theorems
  - thm:polynomial-graph-behavior-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use polynomials without treating them as a bag of
unrelated tricks?

## Learning Targets

- Write polynomials in standard form and identify degree, leading term, leading
  coefficient, and constant term.
- Add, subtract, and multiply polynomials while preserving equality.
- Interpret factored form through zeros and multiplicities.
- Divide polynomials using missing-term placeholders and verify the division
  identity.
- Use the remainder and factor theorems to test candidate linear factors.
- Read basic graph behavior from degree, leading coefficient, zeros,
  multiplicity, and vertical intercept.

## Prerequisites

This chapter uses expression simplification, function notation, exponents with
nonnegative whole-number powers, linear equations, factoring habits from earlier
algebra, and the zero-product property. The chapter treats polynomials both as
expressions to rewrite and as functions whose graphs and zeros carry
information.

## Objections

One objection says that polynomial work is only arithmetic with many terms:
expand, collect, factor, and move on.

Another objection says that graph behavior belongs to a graphing chapter, not a
chapter on algebraic manipulation.

## On The Contrary

Different polynomial forms expose different information. Standard form exposes
degree and end behavior; factored form exposes zeros; division exposes quotient,
remainder, and factor tests. A learner needs all of these views to know what a
calculation has preserved.

## Main Answer

> [!def] Polynomials {#def:algebra-foundations-polynomials}
> A polynomial in one variable is an expression built from finitely many terms
> of the form `a_k x^k`, where each exponent `k` is a nonnegative integer and
> each coefficient `a_k` is a number from the coefficient system being used.

The word finitely matters. A polynomial has a last highest-power term. The
exponent condition also matters: `x^2-3x+5` is a polynomial, but `x^(-1)+2`,
`sqrt(x)+1`, and an infinite power series are not polynomials in this setting.

Polynomials appear in several roles.

| Role | Example | Question being asked |
|---|---|---|
| Expression | `3x^2-5x+7` | How can it be rewritten without changing value? |
| Equation | `3x^2-5x+7=0` | Which input values make the statement true? |
| Function | `f(x)=3x^2-5x+7` | How does output change with input? |
| Divisor problem | `(x^3-1)/(x-1)` | What quotient and remainder preserve the dividend? |

Confusing these roles creates false shortcuts. Factoring an expression is not
the same as solving an equation until the expression has been set equal to zero.
Graphing a function is not the same as proving a factor unless a zero has been
verified.

### Standard Form

> [!def] Polynomial Standard Form {#def:polynomial-standard-form}
> Standard form writes a polynomial with like powers combined and powers of the
> variable arranged in descending order:
> `a_n x^n + a_(n-1)x^(n-1) + ... + a_1 x + a_0`, with `a_n != 0`.

The missing powers are allowed to have coefficient zero. Thus
`2x^4-3x^2+5x-6` may be written as
`2x^4+0x^3-3x^2+5x-6` when division needs a placeholder for the cubic term.

> [!def] Degree, Leading Term, And Leading Coefficient {#def:degree-leading-term-and-coefficient}
> For a nonzero polynomial in standard form, the degree is the largest exponent
> with nonzero coefficient, the leading term is the term with that exponent, and
> the leading coefficient is that term's coefficient.

For `-6x^4+3x^2+x+9`, the degree is `4`, the leading term is `-6x^4`, the
leading coefficient is `-6`, and the constant term is `9`. The zero polynomial
has no leading term and no ordinary degree; do not assign it degree `0`.

### Polynomial Operations

Addition and subtraction combine like powers. Multiplication distributes every
term of one polynomial across every term of the other. These operations do not
leave the world of polynomials.

> [!thm] Polynomial Operation Closure {#thm:polynomial-operation-closure}
> The sum, difference, and product of two polynomials are polynomials.
>
> [!proof]
> A sum or difference only combines coefficients of matching nonnegative
> integer powers. A product multiplies terms `a_i x^i` and `b_j x^j`, producing
> `a_i b_j x^(i+j)`. Since `i` and `j` are nonnegative integers, `i+j` is also
> a nonnegative integer. There are finitely many original terms, so there are
> finitely many product terms.

> [!example] Polynomial Operations {#ex:polynomial-operations}
> **Problem.** Simplify
> `((2x^3-5x+4)-(x^3+6x^2-7)+(3x)(x^2-2x+1))`.
> **Setup.** Treat subtraction and multiplication as operations on polynomial
> expressions.
> **Steps.**
> 1. Distribute the subtraction:
>    `2x^3-5x+4-x^3-6x^2+7`.
> 2. Multiply: `(3x)(x^2-2x+1)=3x^3-6x^2+3x`.
> 3. Combine like powers:
>    `(2x^3-x^3+3x^3)-6x^2+(-5x+3x)+(4+7)`.
> **Answer.** The simplified polynomial is `4x^3-6x^2-2x+11`.
> **Check.** Only like powers were combined, and expansion of the final
> expression matches the original distributed expression.

### Factored Form, Zeros, And Multiplicity

> [!def] Polynomial Zeros And Multiplicity {#def:polynomial-zeros-and-multiplicity}
> A zero of a polynomial function `p` is an input `c` such that `p(c)=0`. If
> `(x-c)^m` is a factor of `p(x)` and `(x-c)^(m+1)` is not, then `c` is a zero
> of multiplicity `m`.

Factored form is valuable because the zero-product property makes zeros visible.
For

`g(x)=3(x-2)^2(x+1)(x+4)`,

the zeros are `2`, `-1`, and `-4`. The zero `2` has multiplicity `2`; the other
two zeros have multiplicity `1`.

Multiplicity also guides graph reading. A simple zero usually crosses the
horizontal axis. An even-multiplicity zero usually touches the axis and turns
around there. This is a behavior guide, not a substitute for computing the zero.

### Polynomial Division

> [!def] Polynomial Division {#def:polynomial-division}
> Polynomial division rewrites a dividend `p(x)` by a nonzero divisor `d(x)` as
> `p(x)=d(x)q(x)+r(x)`, where `q(x)` is the quotient and either `r(x)=0` or
> `deg r < deg d`.

The stopping rule is about degree. Once the remainder has degree smaller than
the divisor's degree, division stops.

> [!thm] Polynomial Division Identity {#thm:polynomial-division-identity}
> A polynomial division answer is correct only if it satisfies
> `p(x)=d(x)q(x)+r(x)` and the remainder is zero or has degree smaller than the
> divisor.
>
> [!proof]
> Each long-division step subtracts a multiple of the divisor chosen to cancel
> the current leading term. Therefore the dividend is always equal to the
> divisor times the accumulated quotient plus the current remainder. The
> process stops exactly when the current remainder is too small in degree to
> cancel another leading term with the divisor.

> [!example] Polynomial Long Division {#ex:polynomial-long-division}
> **Problem.** Divide `2x^4-3x^2+5x-6` by `x^2-2`.
> **Setup.** Write the dividend as `2x^4+0x^3-3x^2+5x-6`.
> **Steps.**
> 1. `2x^4/x^2=2x^2`. Subtract `2x^2(x^2-2)=2x^4-4x^2`,
>    leaving `x^2+5x-6`.
> 2. `x^2/x^2=1`. Subtract `x^2-2`, leaving `5x-4`.
> 3. Since `5x-4` has degree `1`, smaller than the divisor degree `2`, stop.
> **Answer.** The quotient is `2x^2+1` and the remainder is `5x-4`.
> **Check.** `(x^2-2)(2x^2+1)+(5x-4)=2x^4-3x^2+5x-6`.

### Remainder And Factor Theorems

> [!thm] Remainder And Factor Theorems {#thm:remainder-and-factor-theorems}
> When a polynomial `p(x)` is divided by `x-c`, the remainder is `p(c)`.
> Therefore `x-c` is a factor of `p(x)` exactly when `p(c)=0`.
>
> [!proof]
> Division by `x-c` gives `p(x)=(x-c)q(x)+r`, where the remainder `r` is a
> constant because its degree is less than `1`. Substituting `x=c` gives
> `p(c)=(c-c)q(c)+r=r`. Thus the remainder is `p(c)`. The divisor is a factor
> exactly when the remainder is `0`, which is exactly when `p(c)=0`.

> [!example] Factor Test {#ex:polynomial-factor-test}
> **Problem.** Decide whether `x-2` is a factor of
> `p(x)=x^3-4x^2+x+6`.
> **Setup.** For divisor `x-c`, use `c=2`.
> **Steps.**
> 1. Evaluate `p(2)`.
> 2. `p(2)=2^3-4(2^2)+2+6=8-16+2+6=0`.
> 3. Since the remainder on division by `x-2` is `p(2)`, the remainder is `0`.
> **Answer.** `x-2` is a factor of `p(x)`.
> **Check.** Dividing gives `p(x)=(x-2)(x^2-2x-3)`, and expansion returns
> `x^3-4x^2+x+6`.

### Graph Behavior

Standard form gives the degree and leading coefficient. Factored form gives the
zeros and multiplicities. Together they give a disciplined first reading of the
graph.

> [!thm] Polynomial Graph Behavior Test {#thm:polynomial-graph-behavior-test}
> A basic graph reading of a polynomial should state degree, leading
> coefficient sign, zeros with multiplicities, vertical intercept, end behavior,
> and the maximum possible number of turning points.
>
> [!proof]
> Degree and leading coefficient determine the dominant term for large positive
> and negative inputs. Factored form identifies zeros and multiplicities.
> Substituting `x=0` gives the vertical intercept. A nonzero degree `n`
> polynomial has at most `n-1` turning points, so any sketch or interpretation
> exceeding that bound cannot match the polynomial.

> [!example] Polynomial Graph Behavior {#ex:polynomial-graph-behavior}
> **Problem.** For `f(x)=-(x+3)^2(x-1)(x-4)`, state the degree, leading
> coefficient sign, zeros with multiplicities, end behavior, vertical
> intercept, and a turning-point bound.
> **Setup.** Use factored form for zeros and leading factors for end behavior.
> **Steps.**
> 1. The degree is `2+1+1=4`.
> 2. The leading coefficient is negative because the leading term is `-x^4`.
> 3. The zeros are `-3` with multiplicity `2`, `1` with multiplicity `1`, and
>    `4` with multiplicity `1`.
> 4. Even degree and negative leading coefficient mean both ends go downward.
> 5. `f(0)=-(3)^2(-1)(-4)=-36`.
> **Answer.** Degree `4`, negative leading coefficient, zeros `-3,1,4` with
> multiplicities `2,1,1`, both ends down, vertical intercept `(0,-36)`, and at
> most `3` turning points.
> **Check.** The graph should touch at `x=-3`, cross at `x=1` and `x=4`, and
> cannot show four turning points.

### Error Diagnosis

> [!example] Factor-Test Error Diagnosis {#ex:polynomial-error-diagnosis}
> **Problem.** A student says `x+2` is a factor of
> `h(x)=x^3+5x^2+3x-10` because `2` looks like a useful test value. Diagnose
> the error.
> **Setup.** For factor `x+2`, the test value is `-2`, not `2`.
> **Steps.**
> 1. Compute `h(-2)=(-8)+5(4)+3(-2)-10`.
> 2. Simplify: `-8+20-6-10=-4`.
> 3. Since `h(-2) != 0`, the remainder on division by `x+2` is `-4`.
> **Answer.** `x+2` is not a factor. The student used the wrong sign and did
> not check the remainder.
> **Check.** The factor theorem requires `h(-2)=0`, but the computed remainder
> is `-4`.

## Working Method

1. Put the polynomial in the form needed for the question.
2. If computing, combine only like powers and preserve equality at every line.
3. If dividing, write missing-power placeholders and verify `p=dq+r`.
4. If testing a factor `x-c`, evaluate at `c`, not at the visible constant's
   unsigned value.
5. If reading a graph, use both standard form and factored form.
6. Check the result by expansion, substitution, or the division identity.

## Common Failure Modes

The first common failure is changing an expression while collecting terms. The
repair is to expand fully and combine only matching powers.

The second common failure is omitting placeholders during division, especially
for a missing cubic or quadratic term. The repair is to write zero-coefficient
terms before beginning long division.

The third common failure is testing `x+c` with `c` instead of `-c`. The repair
is to rewrite the divisor as `x-(-c)`.

The fourth common failure is using a graph feature as proof of a factor. The
repair is to verify the zero by substitution or by polynomial division.

## Practice Directions

- Simplify a sum, difference, and product of polynomials, then identify degree
  and leading coefficient.
- Convert a polynomial to standard form and explain why the zero polynomial is a
  boundary case.
- Divide by a quadratic divisor and check the division identity.
- Use the remainder theorem to test two candidate linear factors.
- Read zeros, multiplicities, end behavior, vertical intercept, and a turning
  point bound from a factored polynomial.
- Diagnose an error involving missing placeholders or the wrong factor-test
  sign.

## Replies

To the first objection: arithmetic is included, but each arithmetic step is
governed by a form and an invariant. Expanding preserves equality, collecting
preserves like-power coefficients, and division preserves `p=dq+r`.

To the second objection: graph behavior is algebraic information in another
form. Degree, leading coefficient, zeros, and multiplicities are all algebraic
features, and the graph is a way to check whether those features have been read
coherently.
