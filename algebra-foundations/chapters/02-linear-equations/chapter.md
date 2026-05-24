---
title: Linear Equations
status: tested
sources:
  - algebra-foundations-repo-derived section 2
  - docs/openstax-basic-algebra-source-notes.md Chapter 2.2 section map
  - docs/openstax-basic-algebra-cross-index.md row linear equation in one variable
  - docs/openstax-basic-algebra-glossary.md linear equation
kg_deps:
  def:linear-equation-one-variable:
    - def:algebraic-expression-foundation
  def:equivalent-equation-move:
    - def:linear-equation-one-variable
  def:linear-solution-classification:
    - def:linear-equation-one-variable
  thm:linear-equation-completeness-test:
    - def:linear-equation-one-variable
    - def:equivalent-equation-move
    - def:linear-solution-classification
exports:
  - def:algebra-foundations-linear-equations
  - def:linear-equation-one-variable
  - def:equivalent-equation-move
  - def:linear-solution-classification
  - thm:algebra-foundations-linear-equations-test
  - thm:linear-equation-completeness-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner solve a linear equation in one variable while preserving
the original condition and detecting whether the equation has one solution, no
solution, or all real numbers as solutions?

## Learning Targets

- Recognize a one-variable linear equation after simplification.
- Use addition, subtraction, multiplication, division, distribution, and
  combination of like terms as solution-set-preserving moves.
- Clear fractions and decimals without changing the equation's solutions.
- Classify the result as conditional, identity, or contradiction.
- Verify a proposed solution by substituting into the original equation.
- Translate a short verbal condition into a linear equation and solve it.

## Prerequisites

This chapter assumes Chapter 1 vocabulary: expressions, evaluation,
value-preserving rewrites, the distributive property, fractions, decimals, and
the difference between an expression and an equation. A learner does not need
graphs, functions, or systems of equations yet. Those chapters use linear
equations, so this chapter builds the solving test they depend on.

## Objections

One objection says that solving linear equations is merely "move the numbers to
the other side," so a definition-first treatment is unnecessary. Another says
that checking is optional because solving steps already produce the answer.

## On The Contrary

An equation is a condition on possible values. A solution method is reliable
only when each move preserves that condition and the final value is tested in
the original equation.

## Main Answer

> [!def] Linear Equations Anchor {#def:algebra-foundations-linear-equations}
> A linear equation chapter studies equality statements whose variable terms
> can be reduced to first degree, and it solves them by replacing the original
> equation with equivalent equations until the solution set is visible.

The word "linear" does not mean that every printed equation already looks like
\(ax+b=0\). Parentheses may need distribution, like terms may appear on both
sides, and fractions or decimals may hide the simple form. The task is to
preserve the set of values that make the original equality true.

> [!def] Linear equation in one variable {#def:linear-equation-one-variable}
> A one-variable linear equation is an equality between two expressions in one
> variable that can be rewritten as \(ax+b=0\), where \(a\) and \(b\) are real
> numbers. If \(a\neq 0\), there is one candidate solution; if \(a=0\), the
> equation must be classified from the remaining constant statement.

For example, \(3(x-4)+2=2x+9\) is linear because distribution and combination
of like terms reduce it to \(x-19=0\). The equation
\((x+1)/(x-2)=5\) is not a basic linear equation even though it contains
linear expressions, because the variable occurs in a denominator and requires
domain restrictions before any clearing step. This chapter solves linear
equations and the simplest rational equations only when clearing denominators
is explicitly controlled.

> [!def] Equivalent equation move {#def:equivalent-equation-move}
> An equivalent equation move replaces an equation by another equation with the
> same solution set. Adding or subtracting the same expression on both sides,
> multiplying or dividing both sides by the same nonzero number, distributing,
> and combining like terms are equivalent moves when their restrictions are
> obeyed.

The phrase "do the same thing to both sides" is useful but incomplete. It must
include the restriction "without dividing by zero and without changing the
domain." Subtracting \(2x\) from both sides is allowed. Dividing by \(x\) is
not automatically allowed, because \(x\) might be zero. Multiplying every term
by a common denominator is allowed when the denominator is a nonzero number; if
the denominator contains the variable, excluded values must be recorded.

### The Working Method

1. Record the original equation and any domain restrictions.
2. Simplify each side: distribute and combine like terms.
3. Clear fractions or decimals if doing so reduces arithmetic errors.
4. Move variable terms to one side and constant terms to the other.
5. Divide by the nonzero coefficient of the variable, if one remains.
6. Classify the result and substitute any candidate into the original equation.

The order is not sacred. The invariant is sacred: each line must have the same
solution set as the previous line, except when a candidate is being checked
against the original condition.

> [!example] Solve by isolating the variable {#ex:linear-equation-isolate}
> **Problem.** Solve \(4x-7=2x+11\), then check the answer.
> **Setup.** This is a one-variable linear equation with variable terms on both
> sides.
> **Steps.**
> 1. Subtract \(2x\) from both sides: \(2x-7=11\).
> 2. Add \(7\) to both sides: \(2x=18\).
> 3. Divide by \(2\): \(x=9\).
> 4. Substitute into the original equation.
> **Answer.** The solution is \(x=9\).
> **Check.** Original left side: \(4(9)-7=29\). Original right side:
> \(2(9)+11=29\). Since both sides match, \(9\) satisfies the original
> equation.

### Distribution And Combining Like Terms

Parentheses should be removed before variable terms are collected unless the
parentheses display an easier cancellation. Distribution is not a cosmetic
step; it rewrites the expression so the coefficient of the variable can be
seen.

> [!example] Distribute before collecting terms {#ex:linear-equation-distribute}
> **Problem.** Solve \(5-2(3x-4)=3(x+1)-7\).
> **Setup.** Both sides contain parentheses, so first rewrite each side as a
> simpler linear expression.
> **Steps.**
> 1. Distribute: \(5-6x+8=3x+3-7\).
> 2. Combine like terms: \(13-6x=3x-4\).
> 3. Subtract \(3x\): \(13-9x=-4\).
> 4. Subtract \(13\): \(-9x=-17\).
> 5. Divide by \(-9\): \(x=17/9\).
> **Answer.** The solution is \(x=17/9\).
> **Check.** Substitution gives
> \(5-2(3(17/9)-4)=5-2(5/3)=5/3\), while
> \(3(17/9+1)-7=3(26/9)-7=26/3-21/3=5/3\).

### Clearing Fractions And Decimals

Fractions are not harder equations; they are harder arithmetic. Multiplying
both sides by a common nonzero denominator produces an equivalent equation
with integer coefficients.

> [!example] Clear fractions {#ex:linear-equation-clear-fractions}
> **Problem.** Solve \((x-3)/4+(2x+1)/6=5/3\).
> **Setup.** The least common denominator of \(4\), \(6\), and \(3\) is \(12\).
> **Steps.**
> 1. Multiply every term on both sides by \(12\): \(3(x-3)+2(2x+1)=20\).
> 2. Distribute: \(3x-9+4x+2=20\).
> 3. Combine like terms: \(7x-7=20\).
> 4. Add \(7\): \(7x=27\).
> 5. Divide by \(7\): \(x=27/7\).
> **Answer.** The solution is \(x=27/7\).
> **Check.** In the original equation,
> \((27/7-3)/4=3/14\) and \((2(27/7)+1)/6=61/42\). Their sum is
> \(9/42+61/42=70/42=5/3\).

Decimals can be cleared by multiplying by a power of \(10\). This is the same
equivalent-equation principle, not a separate trick. For \(0.3x-1.2=4.5\),
multiplying by \(10\) gives \(3x-12=45\), so \(x=19\). The check must still be
made in \(0.3x-1.2=4.5\): \(0.3(19)-1.2=5.7-1.2=4.5\).

### Classifying Solution Sets

> [!def] Linear solution classification {#def:linear-solution-classification}
> A simplified linear equation is conditional when it has exactly one solution,
> an identity when every allowed value satisfies it, and a contradiction when
> no allowed value satisfies it.

The classification appears after variable terms are collected.

| Reduced form | Classification | Solution set |
| --- | --- | --- |
| \(ax=b\), \(a\neq0\) | conditional | one value, \(x=b/a\) |
| \(0=0\) or another true constant statement | identity | all allowed real numbers |
| \(0=c\), \(c\neq0\) | contradiction | no solution |

> [!example] Classify identity and contradiction cases {#ex:linear-equation-classify}
> **Problem.** Classify and solve each equation:
> \(3(x+2)=3x+6\) and \(2(x-5)+8=2x+1\).
> **Setup.** Both equations are linear; collect terms and inspect the constant
> statement left behind.
> **Steps.**
> 1. For \(3(x+2)=3x+6\), distribution gives \(3x+6=3x+6\).
> 2. Subtract \(3x\): \(6=6\), a true statement.
> 3. For \(2(x-5)+8=2x+1\), distribution gives \(2x-10+8=2x+1\).
> 4. Combine and subtract \(2x\): \(-2=1\), a false statement.
> **Answer.** The first equation is an identity with all real numbers as
> solutions. The second is a contradiction with no solution.
> **Check.** The identity check is structural: every \(x\) makes both sides
> \(3x+6\). The contradiction check is structural: no \(x\) can make the
> constant statement \(-2=1\) true.

### Word Conditions

In a verbal problem, the main skill is not guessing the equation. It is naming
the unknown and translating one equality condition.

> [!example] Translate and solve a word condition {#ex:linear-equation-word}
> **Problem.** A notebook and three pens cost \(13.55\). The notebook costs
> \(2.15\) more than one pen. Find the cost of one pen.
> **Setup.** Let \(p\) be the cost in dollars of one pen. Then the notebook
> costs \(p+2.15\).
> **Steps.**
> 1. Write the total-cost equation: \((p+2.15)+3p=13.55\).
> 2. Combine like terms: \(4p+2.15=13.55\).
> 3. Subtract \(2.15\): \(4p=11.40\).
> 4. Divide by \(4\): \(p=2.85\).
> 5. Interpret the result in dollars.
> **Answer.** One pen costs \(2.85\) dollars, and the notebook costs \(5.00\)
> dollars.
> **Check.** In the original condition, \(5.00+3(2.85)=5.00+8.55=13.55\).

> [!thm] Linear Equations Test {#thm:algebra-foundations-linear-equations-test}
> A response to a linear-equation task is complete when it identifies the
> original condition, uses only equivalent equation moves, classifies the final
> reduced statement, and verifies each candidate solution in the original
> equation.
> [!proof]
> The original condition determines the solution set. Equivalent moves preserve
> that set, so each transformed equation remains faithful to the problem.
> Classification of the final reduced statement distinguishes one-solution,
> all-solution, and no-solution cases. Substitution in the original equation
> catches arithmetic slips and any illegal move made during simplification.

> [!thm] Linear equation completeness criterion {#thm:linear-equation-completeness-test}
> For an equation reducible to \(ax+b=0\), the solving process is decisive:
> if \(a\neq0\), the unique solution is \(x=-b/a\); if \(a=0\) and \(b=0\),
> every allowed value is a solution; if \(a=0\) and \(b\neq0\), no allowed
> value is a solution.
> [!proof]
> Equivalent moves reduce the equation to \(ax=-b\). When \(a\neq0\), division
> by \(a\) is legal and gives the single candidate \(x=-b/a\). Substitution
> verifies that candidate because each previous move preserved the solution
> set. When \(a=0\), the variable term disappears and the equation becomes a
> constant statement. A true constant statement is satisfied by every allowed
> value; a false constant statement is satisfied by none.

## Common Failure Modes

- Changing only one side of an equation.
- Distributing a negative sign incorrectly, as in \(-2(3x-4)=-6x-8\).
- Clearing fractions by multiplying some terms but not every term.
- Dividing by a variable expression without checking whether it could be zero.
- Stopping at \(6=6\) and writing \(x=6\) instead of "all real numbers."
- Checking a solution in the simplified line but not in the original equation.

## Practice Set

1. Solve \(7x-9=3x+15\) and verify in the original equation.
2. Solve \(4(2-y)-3=5-y\).
3. Solve \((3x+2)/5-(x-4)/3=2\) by clearing fractions.
4. Solve \(0.08m+1.6=0.2m-2\) by clearing decimals.
5. Classify \(5(2t-1)=10t-5\) as conditional, identity, or contradiction.
6. A learner solves \(2(x+3)=2x+9\), reaches \(6=9\), and writes
   \(x=3\). Diagnose the error and give the correct solution set.
7. The sum of three consecutive integers is \(84\). Write a linear equation
   and find the integers.
8. Explain why multiplying an equation by \(12\) can be legal while dividing
   an equation by \(x\) may be illegal.

## Solutions

1. Subtract \(3x\): \(4x-9=15\). Add \(9\): \(4x=24\). Thus \(x=6\).
   Check: \(7(6)-9=33\) and \(3(6)+15=33\).
2. Distribute: \(8-4y-3=5-y\), so \(5-4y=5-y\). Subtract \(5\):
   \(-4y=-y\). Add \(4y\): \(0=3y\), so \(y=0\). Check:
   \(4(2)-3=5\) and \(5-0=5\).
3. Multiply every term by \(15\): \(3(3x+2)-5(x-4)=30\). Then
   \(9x+6-5x+20=30\), so \(4x+26=30\), hence \(x=1\). Check:
   \(5/5-(-3)/3=1+1=2\).
4. Multiply by \(100\): \(8m+160=20m-200\). Then \(360=12m\), so
   \(m=30\). Check: \(0.08(30)+1.6=4.0\) and \(0.2(30)-2=4.0\).
5. Distribution gives \(10t-5=10t-5\). Subtracting \(10t\) gives
   \(-5=-5\), so the equation is an identity; all real \(t\) work.
6. The line \(6=9\) is a false constant statement. The correct conclusion is
   contradiction, so the solution set is empty. The learner treated a
   contradiction as if it named a value of \(x\).
7. Let \(n,n+1,n+2\) be the integers. Then
   \(n+(n+1)+(n+2)=84\), so \(3n+3=84\), \(3n=81\), and \(n=27\).
   The integers are \(27,28,29\).
8. Multiplying by \(12\) is legal because \(12\) is known to be nonzero and
   every term on both sides is multiplied by the same number. Dividing by
   \(x\) is not automatically legal because \(x\) might be zero; if \(x=0\)
   is possible, division by \(x\) can erase a valid case or create a false
   equivalence.

## Replies

To the first objection: "move the numbers" is a memory phrase for a small part
of the method. The mathematics is preservation of a solution set under named
equivalent moves. To the second: checking is not decoration. It is the final
test that the computed value satisfies the condition that was asked, not merely
a later line that may contain an arithmetic or equivalence error.
