---
title: Numbers And Expressions
status: tested
sources:
  - algebra-foundations-repo-derived ch.1
kg_deps: []
exports:
  - def:algebra-foundations-numbers-and-expressions
  - def:real-number-class-ladder
  - def:algebraic-expression-foundation
  - def:legal-expression-rewrite
  - def:scientific-notation
  - thm:algebra-foundations-numbers-and-expressions-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner read numbers and expressions before solving equations,
graphing functions, or manipulating polynomials?

## Learning Targets

- Classify a real number as natural, whole, integer, rational, irrational, or real.
- Evaluate and simplify arithmetic and algebraic expressions by order of operations.
- Name the real-number property or exponent rule that justifies a rewrite.
- Interpret exponent notation, negative exponents, radicals, and rational exponents.
- Convert between ordinary decimal notation and scientific notation, and use the exponent to read scale.
- Route later polynomial and rational-expression work to the missing prerequisite.

## Prerequisites

The chapter assumes fluency with whole-number arithmetic, fractions, decimals,
and signed-number arithmetic. It does not assume equation solving. That is
deliberate: an expression has a value after substitution, while an equation asks
for values that make two expressions equal.

## Objections

One objection says that the real-number hierarchy is vocabulary, not algebra.
Another says that order of operations, exponent rules, and radicals are separate
procedures, so they do not belong in one opening chapter.

## On The Contrary

Later algebra fails for predictable reasons when the learner cannot tell which
number system is being used, which operation is binding first, or which rewrite
preserves the value of an expression.

## Main Answer

> [!def] Numbers And Expressions Anchor {#def:algebra-foundations-numbers-and-expressions}
> In Algebra Foundations, numbers are the objects being classified, compared,
> and substituted; expressions are finite combinations of numbers, variables,
> and operations that become numbers when the variables are assigned allowed
> values.

This chapter treats OpenStax College Algebra Chapter 1 prerequisite material as
a readiness spine: real numbers and algebra essentials, exponents and scientific
notation, radicals and rational exponents, and the hand-off into polynomials and
rational expressions. The point is not to memorize a list. The point is to know
which object is present and which rewrite is legal.

> [!def] Real-number class ladder {#def:real-number-class-ladder}
> The basic real-number classes form a containment ladder:
> natural numbers sit inside whole numbers, whole numbers sit inside integers,
> integers sit inside rational numbers, and rational numbers sit inside real
> numbers. Irrational numbers are real numbers that are not rational.

Use the smallest correct class when classifying. For example, \(7\) is natural,
whole, integer, rational, and real, but "natural" is the sharpest common school
classification. The number \(-4\) is an integer, rational, and real, but not
whole. The number \(0.125\) is rational because it equals \(1/8\). The number
\(-\sqrt{5}\) is irrational because \(\sqrt{5}\) is not a ratio of integers.

| Number | Sharp classification | Reason |
| --- | --- | --- |
| \(9\) | natural | counting number |
| \(0\) | whole | whole but usually not natural in this convention |
| \(-11\) | integer | negative of a whole number |
| \(3/14\) | rational | ratio of integers with nonzero denominator |
| \(\sqrt{2}\) | irrational | real but not rational |

> [!def] Algebraic expression foundation {#def:algebraic-expression-foundation}
> An algebraic expression is a combination of constants, variables, and
> operations. It can be evaluated after substitution or simplified by legal
> rewrites, but it is not solved unless it is placed in an equation or
> inequality.

Order of operations fixes how an expression is read: grouping symbols first,
then exponents and radicals, then multiplication and division from left to
right, then addition and subtraction from left to right. The convention prevents
ambiguous readings. For \(3+2(5^2-7)\), the grouped expression gives \(18\),
the multiplication gives \(36\), and the final addition gives \(39\).

> [!def] Legal expression rewrite {#def:legal-expression-rewrite}
> A legal expression rewrite changes the form of an expression without changing
> its value for every allowed substitution.

The common legal moves in this chapter are the commutative, associative,
identity, inverse, and distributive properties; exponent rules for matching
bases; and radical rules with their domain restrictions. The restrictions are
part of the rule. The negative exponent rule \(a^{-n}=1/a^n\) requires
\(a\neq0\). The principal square root \(\sqrt{a}\) is nonnegative when
\(a\ge0\). A rational exponent such as \(x^{1/2}\) is a root notation bridge,
not permission to ignore the domain of an even root.

> [!def] Scientific notation {#def:scientific-notation}
> Scientific notation writes a positive number as \(a\times 10^n\), where
> \(1\le a<10\) and \(n\) is an integer. The exponent \(n\) records how many
> decimal-place moves separate the compact form from ordinary decimal notation.

Scientific notation is a scale-reading tool. Moving the decimal point left
from a large number gives a positive power of \(10\); moving it right from a
small positive number gives a negative power of \(10\). For example,
\(43,200=4.32\times 10^4\), while \(0.0061=6.1\times 10^{-3}\). The
coefficient must stay at least \(1\) and less than \(10\), so
\(43.2\times 10^3\) describes the same value but is not normalized scientific
notation.

### Working Method

1. Name the object: number, expression, equation, polynomial, rational
   expression, exponent form, or radical form.
2. State the allowed operation: classify, evaluate, simplify, rewrite, or
   route forward.
3. Apply the rule while keeping restrictions visible.
4. Verify by substitution, by comparing values, or by checking the prerequisite
   needed by the next chapter.

> [!example] Classify and evaluate {#ex:numbers-and-expressions-check}
> **Problem.** Classify \(-\sqrt{5}\), then evaluate \(4+3(2^3-5)\).
> **Setup.** The first task is a real-number classification; the second is an
> order-of-operations evaluation.
> **Steps.**
> 1. Since \(5\) is not a perfect square, \(\sqrt{5}\) is irrational, and so \(-\sqrt{5}\) is irrational and real.
> 2. Evaluate the exponent first: \(2^3=8\).
> 3. Evaluate inside parentheses: \(8-5=3\).
> 4. Multiply before adding: \(3(3)=9\), then \(4+9=13\).
> **Answer.** \(-\sqrt{5}\) is irrational; the expression has value \(13\).
> **Check.** The classification uses the rational/irrational split inside the
> real numbers, and the computation follows grouping, exponents,
> multiplication, then addition.

> [!example] Exponent and radical rewrite {#ex:exponent-radical-rewrite}
> **Problem.** Simplify \(x^{-3}x^5\) for \(x\neq0\), and rewrite \(y^{3/2}\)
> in radical form for \(y\ge0\).
> **Setup.** The first expression uses matching-base exponent rules; the second
> uses the rational-exponent bridge to radicals.
> **Steps.**
> 1. Combine matching bases: \(x^{-3}x^5=x^{2}\).
> 2. Keep the original nonzero restriction because negative exponents occurred.
> 3. Read \(y^{3/2}\) as \((\sqrt{y})^3\), equivalently \(\sqrt{y^3}\) for \(y\ge0\).
> **Answer.** The simplified exponential expression is \(x^2\) with \(x\neq0\);
> the radical form is \((\sqrt{y})^3\).
> **Check.** The exponent rule uses a common base, and the radical rewrite
> keeps the even-root domain visible.

> [!example] Scientific notation conversion {#ex:scientific-notation-conversion}
> **Problem.** Write \(0.000742\) in scientific notation and write
> \(3.08\times 10^5\) in ordinary decimal notation.
> **Setup.** Normalize the coefficient between \(1\) and \(10\), then record
> the decimal-place movement with a power of \(10\).
> **Steps.**
> 1. Move the decimal in \(0.000742\) four places right to get \(7.42\).
> 2. A right move from a small number uses a negative exponent, so
>    \(0.000742=7.42\times 10^{-4}\).
> 3. For \(3.08\times 10^5\), move the decimal five places right.
> 4. The ordinary decimal form is \(308,000\).
> **Answer.** \(0.000742=7.42\times 10^{-4}\) and
> \(3.08\times 10^5=308,000\).
> **Check.** Multiplying \(7.42\) by \(10^{-4}\) divides by \(10,000\), giving
> the original small number.

### Prerequisite Routing

If a task asks for polynomial operations, first check term recognition, degree,
standard form, and the distributive property. If a task asks for factoring,
check GCF and multiplication-pattern recognition before hunting for formulas.
If a task asks for rational expressions, check factoring and denominator
restrictions before cancellation. Cancellation is legal for factors, not for
terms: \((x+2)/(x+3)\) does not simplify to \(2/3\).

> [!thm] Numbers And Expressions Test {#thm:algebra-foundations-numbers-and-expressions-test}
> A response to a numbers-and-expressions task is complete when it identifies
> the object, applies a named legal rewrite or classification rule, records any
> restriction, and verifies the result in the original expression or routing
> context.
> [!proof]
> Identifying the object prevents solving an expression or simplifying an
> equation as if they were the same task. Naming the rule distinguishes legal
> value-preserving rewrites from pattern copying. Recording restrictions keeps
> exponent, radical, and denominator operations from changing the allowed
> inputs. The final verification checks the answer against the original object,
> so a visually plausible but illegal simplification is rejected.

## Common Failure Modes

- Treating every decimal as irrational. A terminating or repeating decimal is
  rational.
- Reading \(\sqrt{25}\) as \(\pm5\). The radical symbol denotes the principal
  square root; \(\sqrt{25}=5\).
- Cancelling terms instead of factors in rational expressions.
- Applying exponent rules to unlike bases, as in \(2^3 3^3\), without first
  recognizing a product structure.
- Dropping restrictions after rewriting a negative exponent or denominator.
- Writing scientific notation with a coefficient outside the interval
  \(1\le a<10\), or using a positive exponent for a small number below \(1\).

## Practice Directions

- Classify numbers using the sharpest correct class and give the containment
  chain that justifies the answer.
- Evaluate expressions by writing one line per operation level.
- Simplify exponent and radical expressions while naming the rule and domain
  restriction.
- Convert ordinary decimals to scientific notation by normalizing the
  coefficient first, then checking the exponent by reversing the decimal move.
- For a polynomial or rational-expression task, identify the missing
  prerequisite before beginning the later procedure.

## Replies

To the first objection: classification is algebraic infrastructure because it
controls which operations and comparisons are available. To the second:
operation order, exponents, radicals, polynomials, and rational expressions are
separate workflows, but the opening chapter must teach the shared test for a
legal expression rewrite.
