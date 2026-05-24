---
title: Rational Expressions
status: tested
sources:
  - algebra-foundations-repo-derived section 8
kg_deps:
  def:rational-expression-domain:
    - def:algebra-foundations-rational-expressions
  def:least-common-denominator:
    - def:rational-expression-domain
  def:complex-rational-expression:
    - def:algebra-foundations-rational-expressions
  thm:rational-expression-equivalence-test:
    - def:rational-expression-domain
  thm:algebra-foundations-rational-expressions-test:
    - thm:rational-expression-equivalence-test
  thm:rational-equation-check:
    - def:rational-expression-domain
exports:
  - def:algebra-foundations-rational-expressions
  - def:rational-expression-domain
  - def:least-common-denominator
  - def:complex-rational-expression
  - thm:rational-expression-equivalence-test
  - thm:algebra-foundations-rational-expressions-test
  - thm:rational-equation-check
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner simplify, combine, and solve with rational expressions without losing the restrictions that make the work true?

## Learning Targets

- Identify a rational expression as a quotient of polynomials and record the values excluded by every original denominator.
- Factor before cancellation, and cancel common factors rather than common-looking terms.
- Multiply, divide, add, and subtract rational expressions while preserving the valid domain.
- Build a least common denominator from factored denominators.
- Simplify complex rational expressions by clearing smaller denominators in a controlled way.
- Solve rational equations by clearing denominators and checking every candidate in the original equation.
- Diagnose illegal cancellation and extraneous solutions.

## Prerequisites

This chapter uses polynomial factoring, the zero-product property, equation checking, and function-domain language from earlier algebra foundations. The chapter treats rational expressions both as symbolic quotients to rewrite and as expressions whose values exist only where their denominators are nonzero.

## Objections

One objection says that domain restrictions are bookkeeping. If the simplified expression is correct, the excluded values can be recovered later.

Another objection says that rational equations are just ordinary equations after multiplying by the denominator, so checking candidates is optional.

## On The Contrary

A rational expression is not only a formula. It is a formula together with the condition that no denominator used in the original problem may be zero.

## Main Answer

> [!def] Rational Expression {#def:algebra-foundations-rational-expressions}
> A rational expression is a quotient \(P(x)/Q(x)\) of polynomial expressions, with the standing restriction \(Q(x) \ne 0\). In several variables, every denominator polynomial must be nonzero.

> [!def] Rational Expression Domain {#def:rational-expression-domain}
> The domain of a rational expression is the set of input values for which every original denominator is nonzero. Simplifying the expression may hide a denominator factor, but it does not erase the restriction that came from the original expression.

The practical order is: state restrictions, factor, rewrite, then check against the original expression or equation. For rational expressions, the domain is part of the object. Dropping it changes the claim.

| Task | First check | Allowed move | Final check |
|------|-------------|--------------|-------------|
| Simplify | Which denominator factors cannot be zero? | Cancel only common factors. | Equivalent on the original domain. |
| Multiply or divide | Which denominators and divisor numerators cannot be zero? | Factor, multiply across, invert the divisor. | Restrictions include all original denominators and the divisor. |
| Add or subtract | What denominator factors are present? | Rewrite with a common denominator. | Numerator is combined after denominators match. |
| Solve an equation | Which values make any original denominator zero? | Multiply by a common denominator to form a polynomial equation. | Substitute candidates into the original equation. |

### Factoring Before Cancellation

Cancellation is division by a common nonzero factor. It is not deletion of matching terms. This distinction is the center of the chapter.

> [!thm] Rational Expression Equivalence Test {#thm:rational-expression-equivalence-test}
> Two rational-expression forms obtained by canceling common factors are equivalent only on the domain where the original denominators and canceled factors are nonzero.
> [!proof]
> Canceling a factor means dividing numerator and denominator by the same nonzero quantity. If that quantity is zero, the division is not legal. Therefore the rewritten expression has the same values as the original expression only after the original denominator restrictions have been kept.

> [!example] Factor cancellation with domain {#ex:factor-cancel-domain}
> **Problem.** Simplify \((x^2-9)/(x^2-3x)\) and state the restrictions.
> **Setup.** The original denominator is \(x^2-3x=x(x-3)\), so \(x \ne 0\) and \(x \ne 3\).
> **Steps.**
> 1. Factor the numerator and denominator: \((x^2-9)/(x^2-3x)=((x-3)(x+3))/(x(x-3))\).
> 2. Cancel the common factor \(x-3\) only after recording \(x \ne 3\).
> 3. The simplified expression is \((x+3)/x\).
> **Answer.** \((x+3)/x\), with \(x \ne 0\) and \(x \ne 3\).
> **Check.** The simplified formula alone would allow \(x=3\), but the original expression does not, so the restriction remains.

> [!example] Illegal term cancellation {#ex:illegal-term-cancellation}
> **Problem.** Explain why \((x+5)/(x+2)\) cannot simplify to \(5/2\).
> **Setup.** The numerator and denominator are sums, not products with a shared factor.
> **Steps.**
> 1. A legal cancellation must divide every term in the numerator and denominator by a common factor.
> 2. The visible \(x\) symbols are terms inside sums, not a common factor of the whole numerator and denominator.
> 3. Testing \(x=1\) gives \(6/3=2\), while \(5/2\) is \(2.5\).
> **Answer.** The cancellation is illegal; no simplification to \(5/2\) is valid.
> **Check.** A single allowed value such as \(x=1\) disproves the proposed identity.

### Operations With Rational Expressions

Multiplication and division are factor operations. Addition and subtraction require matching denominators before numerators can be combined.

> [!def] Least Common Denominator {#def:least-common-denominator}
> A least common denominator for rational expressions is a product containing each irreducible denominator factor to the greatest power needed by any denominator in the problem.

For addition, factor first. If the denominators are \(x(x-1)\) and \((x-1)^2\), the LCD is \(x(x-1)^2\), not the unfactored product \(x(x-1)^3\). The factored form prevents unnecessary growth and makes restrictions visible.

> [!example] LCD addition {#ex:lcd-addition}
> **Problem.** Add \(2/(x-1)+3/(x+1)\).
> **Setup.** The restrictions are \(x \ne 1\) and \(x \ne -1\). The LCD is \((x-1)(x+1)\).
> **Steps.**
> 1. Rewrite \(2/(x-1)\) as \(2(x+1)/((x-1)(x+1))\).
> 2. Rewrite \(3/(x+1)\) as \(3(x-1)/((x-1)(x+1))\).
> 3. Combine numerators: \(2(x+1)+3(x-1)=5x-1\).
> **Answer.** \((5x-1)/((x-1)(x+1))\), with \(x \ne 1\) and \(x \ne -1\).
> **Check.** The denominators match before the numerators are added.

### Complex Rational Expressions

> [!def] Complex Rational Expression {#def:complex-rational-expression}
> A complex rational expression is a rational expression whose numerator, denominator, or both contain rational expressions.

A reliable method is to find the LCD of the small denominators inside the large numerator and denominator, then multiply the large numerator and large denominator by that LCD. This is multiplying by \(1\), so it preserves value where all involved denominators are nonzero.

> [!example] Complex rational expression {#ex:complex-rational-expression}
> **Problem.** Simplify \((1+1/x)/(1-1/x)\).
> **Setup.** The small denominator is \(x\), so \(x \ne 0\). The large denominator \(1-1/x\) must also be nonzero, so \(x \ne 1\).
> **Steps.**
> 1. Multiply the large numerator and large denominator by \(x\).
> 2. The numerator becomes \(x+1\).
> 3. The denominator becomes \(x-1\).
> **Answer.** \((x+1)/(x-1)\), with \(x \ne 0\) and \(x \ne 1\).
> **Check.** The final expression still records \(x \ne 0\), even though \(x\) no longer appears as a denominator.

### Rational Equations

> [!thm] Rational Equation Check {#thm:rational-equation-check}
> A solution of a rational equation is valid only if it solves the polynomial equation obtained after clearing denominators and also satisfies every denominator restriction in the original equation.
> [!proof]
> Multiplying both sides by a common denominator is reversible only for values where that denominator is nonzero. A candidate that makes an original denominator zero was never in the domain of the equation, even if it solves the cleared polynomial equation.

> [!example] Rational equation check {#ex:rational-equation-check}
> **Problem.** Solve \(1/(x-2)+3/x=5/(x(x-2))\).
> **Setup.** The restrictions are \(x \ne 0\) and \(x \ne 2\). The LCD is \(x(x-2)\).
> **Steps.**
> 1. Multiply both sides by \(x(x-2)\) on the restricted domain.
> 2. The equation becomes \(x+3(x-2)=5\).
> 3. Solve \(4x-6=5\), so \(x=11/4\).
> 4. Check \(11/4\) against the original restrictions and original equation.
> **Answer.** \(x=11/4\).
> **Check.** The candidate is not \(0\) or \(2\), and substitution in the original equation confirms it.

> [!thm] Rational Expressions Test {#thm:algebra-foundations-rational-expressions-test}
> Work with rational expressions is complete when it states the original denominator restrictions, performs only factor-based rewrites or reversible equation moves on that domain, and checks the final expression or solution against the original problem.
> [!proof]
> The restrictions identify the object. Factor-based rewrites preserve value where their factors are nonzero. Reversible equation moves preserve the solution set only on the valid domain. The final check catches hidden lost restrictions, illegal cancellation, and extraneous candidates.

## Common Failure Modes

- Canceling terms instead of common factors.
- Forgetting restrictions removed by simplification.
- Adding rational expressions before denominators match.
- Dividing by a rational expression without excluding values that make the divisor zero.
- Accepting a root of the cleared equation without checking the original denominators.

## Practice Directions

- For every simplification, write restrictions before canceling.
- For every addition or subtraction problem, factor denominators before choosing the LCD.
- For every rational equation, check candidates in the original equation.
- For every claimed identity, test at one allowed value if the algebraic move is doubtful.

## Replies

To the first objection: restrictions are not bookkeeping after the fact. They are part of the original rational expression and must be kept even when a simplified form no longer displays the canceled denominator factor.

To the second objection: clearing denominators is powerful but conditional. It is legal only away from denominator zeros, so candidate checking is part of the method rather than an optional extra.
