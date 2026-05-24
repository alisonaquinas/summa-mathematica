---
title: Radicals And Exponents
status: tested
sources:
  - algebra-foundations-repo-derived section 9
kg_deps:
  def:exponent-law-domain:
    - def:algebra-foundations-radicals-and-exponents
  def:principal-root:
    - def:algebra-foundations-radicals-and-exponents
  def:rational-exponent:
    - def:principal-root
  def:like-radicals:
    - def:principal-root
  thm:exponent-law-completeness-test:
    - def:exponent-law-domain
  thm:radical-equation-check:
    - def:principal-root
  thm:algebra-foundations-radicals-and-exponents-test:
    - thm:exponent-law-completeness-test
    - thm:radical-equation-check
exports:
  - def:algebra-foundations-radicals-and-exponents
  - def:exponent-law-domain
  - def:principal-root
  - def:rational-exponent
  - def:like-radicals
  - thm:exponent-law-completeness-test
  - thm:radical-equation-check
  - thm:algebra-foundations-radicals-and-exponents-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner rewrite powers and radicals without confusing expression simplification with equation solving?

## Learning Targets

- Apply exponent laws only when the bases and nonzero restrictions make the law legal.
- Rewrite between radical notation and rational-exponent notation.
- Use the principal-root convention for even roots.
- Simplify radicals by extracting perfect powers and combining like radicals.
- Rationalize simple denominators without changing value.
- Solve radical equations by isolating the radical, raising both sides to a power, and checking the original equation.
- Identify extraneous roots introduced by squaring or by ignoring domain restrictions.

## Prerequisites

This chapter uses integer arithmetic, factoring, polynomial expressions, rational-expression restrictions, and equation checking. It treats exponents and radicals as notation for operations with conditions, not as symbols that may be rearranged by visual pattern alone.

## Objections

One objection says that exponent laws are already familiar enough to use as memorized shortcuts.

Another objection says that a radical equation can be solved by squaring both sides, with no need for a separate check.

## On The Contrary

Exponent laws and radical rewrites preserve value only under their hypotheses. Equation solving may introduce new candidates, so the original equation remains the final judge.

## Main Answer

> [!def] Radicals And Exponents {#def:algebra-foundations-radicals-and-exponents}
> This chapter studies expressions and equations built from powers, roots, and rational exponents. The central habit is to name the rule, state its restrictions, and check whether the final form still answers the original task.

> [!def] Exponent Law Domain {#def:exponent-law-domain}
> The domain of an exponent-law rewrite is the set of values for which each expression in the rewrite is defined and each division by a power has a nonzero base.

The basic exponent laws are compact, but they are not permission to combine any nearby exponents.

| Law | Form | Restriction note |
|-----|------|------------------|
| Product | \(a^m a^n=a^{m+n}\) | Same base. |
| Quotient | \(a^m/a^n=a^{m-n}\) | Same nonzero base. |
| Power of a power | \((a^m)^n=a^{mn}\) | Use care with even roots and real domains. |
| Power of a product | \((ab)^n=a^n b^n\) | Integer \(n\) is the safe algebra-foundations case. |
| Zero exponent | \(a^0=1\) | \(a \ne 0\). |
| Negative exponent | \(a^{-n}=1/a^n\) | \(a \ne 0\). |

> [!example] Exponent law rewrite {#ex:exponent-law-rewrite}
> **Problem.** Simplify \((2x^3y^{-1})^2/(4x^2)\) using positive exponents.
> **Setup.** The negative exponent and quotient require \(x \ne 0\) and \(y \ne 0\).
> **Steps.**
> 1. Square the product: \((2x^3y^{-1})^2=4x^6y^{-2}\).
> 2. Divide by \(4x^2\): \(4x^6y^{-2}/(4x^2)=x^4y^{-2}\).
> 3. Rewrite the negative exponent: \(x^4y^{-2}=x^4/y^2\).
> **Answer.** \(x^4/y^2\), with \(x \ne 0\) and \(y \ne 0\).
> **Check.** Each exponent rule used matching bases or a stated nonzero base.

> [!thm] Exponent Law Completeness Test {#thm:exponent-law-completeness-test}
> An exponent-law simplification is complete when it names the structural law being used, keeps matching bases visible, and records every nonzero-base restriction required by quotients, zero exponents, or negative exponents.
> [!proof]
> Exponent laws are identities on their domains. Matching-base laws fail when different bases are combined. Quotient, zero-exponent, and negative-exponent laws use reciprocals, so the relevant base cannot be zero. Recording these restrictions keeps the rewrite equivalent to the original expression.

### Principal Roots And Rational Exponents

> [!def] Principal Root {#def:principal-root}
> For \(a \ge 0\), the principal square root \(\sqrt{a}\) is the nonnegative number whose square is \(a\). More generally, an even principal root is nonnegative, while an odd root may be negative.

The principal-root convention is why \(\sqrt{x^2}=|x|\), not always \(x\). Simplifying an expression asks for an equivalent expression on the original domain. Solving an equation asks for all values that satisfy the original equation.

> [!def] Rational Exponent {#def:rational-exponent}
> In the real-valued algebra-foundations convention, \(a^{m/n}\) means \((\sqrt[n]{a})^m\) when the indicated root is defined. If \(n\) is even, this requires \(a \ge 0\) for the principal real root.

> [!example] Principal root absolute value {#ex:principal-root-absolute-value}
> **Problem.** Simplify \(\sqrt{(x-4)^2}\).
> **Setup.** The square root symbol asks for the principal nonnegative root.
> **Steps.**
> 1. The quantity \((x-4)^2\) is always nonnegative.
> 2. The number whose square is \((x-4)^2\) and is nonnegative is \(|x-4|\).
> **Answer.** \(|x-4|\).
> **Check.** If \(x=2\), then \(\sqrt{(x-4)^2}=\sqrt{4}=2\), while \(x-4=-2\), so the absolute value is necessary.

### Simplifying Radicals

> [!def] Like Radicals {#def:like-radicals}
> Like radicals have the same index and the same radicand after simplification. Only like radicals can be combined by adding or subtracting coefficients.

To simplify a square root, factor the radicand into a perfect-square part and a leftover part. To simplify an \(n\)th root, extract perfect \(n\)th powers. Rationalizing a denominator multiplies by a form of \(1\) that removes a radical from the denominator.

> [!example] Radical simplification and like radicals {#ex:radical-simplification-like}
> **Problem.** Simplify \(3\sqrt{50}-2\sqrt{8}+\sqrt{18}\).
> **Setup.** Extract square factors before combining.
> **Steps.**
> 1. \(\sqrt{50}=\sqrt{25\cdot 2}=5\sqrt{2}\).
> 2. \(\sqrt{8}=\sqrt{4\cdot 2}=2\sqrt{2}\).
> 3. \(\sqrt{18}=\sqrt{9\cdot 2}=3\sqrt{2}\).
> 4. Combine coefficients: \(3(5\sqrt{2})-2(2\sqrt{2})+3\sqrt{2}=14\sqrt{2}\).
> **Answer.** \(14\sqrt{2}\).
> **Check.** All terms became like radicals before their coefficients were combined.

> [!example] Rationalizing a denominator {#ex:rationalize-denominator}
> **Problem.** Rewrite \(5/\sqrt{3}\) without a radical in the denominator.
> **Setup.** Multiply numerator and denominator by \(\sqrt{3}\), which is multiplying by \(1\).
> **Steps.**
> 1. \(5/\sqrt{3}=5\sqrt{3}/(\sqrt{3}\sqrt{3})\).
> 2. The denominator becomes \(3\).
> **Answer.** \(5\sqrt{3}/3\).
> **Check.** The value is unchanged because the multiplier was \(\sqrt{3}/\sqrt{3}\).

### Radical Equations

> [!thm] Radical Equation Check {#thm:radical-equation-check}
> A solution of a radical equation must satisfy both the equation obtained after raising powers and the original radical equation.
> [!proof]
> Raising both sides to an even power can make unequal numbers equal, as with \(u=-v\). Therefore squaring can introduce candidates that do not satisfy the original equation. Substitution into the original equation removes those extraneous candidates.

> [!example] Radical equation check {#ex:radical-equation-check}
> **Problem.** Solve \(\sqrt{x+5}=x-1\).
> **Setup.** The radicand requires \(x+5 \ge 0\), and the right side must be nonnegative, so \(x \ge 1\).
> **Steps.**
> 1. Square both sides: \(x+5=(x-1)^2\).
> 2. Expand and collect: \(x+5=x^2-2x+1\), so \(x^2-3x-4=0\).
> 3. Factor: \((x-4)(x+1)=0\), giving candidates \(x=4\) and \(x=-1\).
> 4. Check the candidates in the original equation.
> **Answer.** \(x=4\).
> **Check.** \(x=4\) gives \(\sqrt{9}=3\), and \(4-1=3\). The candidate \(x=-1\) gives \(\sqrt{4}=2\), but \(-1-1=-2\), so it is extraneous.

> [!thm] Radicals And Exponents Test {#thm:algebra-foundations-radicals-and-exponents-test}
> Work with radicals and exponents is complete when it states the rule, states the domain or sign restriction, distinguishes simplification from solving, and checks any equation candidate in the original equation.
> [!proof]
> Rule statements prevent mismatched-base exponent errors. Domain and sign restrictions preserve the meaning of roots and reciprocals. The distinction between simplification and solving prevents replacing a principal root by an arbitrary sign. Original-equation checking catches candidates introduced by squaring.

## Common Failure Modes

- Combining exponents with different bases.
- Using \(a^0=1\) or \(a^{-n}=1/a^n\) while allowing \(a=0\).
- Replacing \(\sqrt{x^2}\) by \(x\) instead of \(|x|\).
- Combining radicals before simplifying them to like radicals.
- Squaring a radical equation and accepting every root of the squared equation.

## Practice Directions

- Name the exponent law before using it.
- For even roots, record radicand and principal-root restrictions.
- When simplifying radicals, extract perfect powers before combining terms.
- When solving radical equations, isolate the radical when possible and always check candidates in the original equation.

## Replies

To the first objection: exponent laws are useful precisely because they are structured rules, not visual shortcuts. Naming the rule prevents mismatched-base and zero-base errors.

To the second objection: squaring is a conditional solving move. It may create extraneous candidates, so checking the original radical equation is part of the solution.
