---
title: Systems Of Equations
status: tested
sources:
  - algebra-foundations-repo-derived section 12
kg_deps:
  def:system-of-equations:
    - def:algebra-foundations-systems-of-equations
  def:system-solution:
    - def:system-of-equations
  def:system-solution-types:
    - def:system-solution
  def:augmented-matrix:
    - def:system-of-equations
  thm:substitution-elimination-equivalence:
    - def:system-solution
  thm:systems-verification-test:
    - def:system-solution
  thm:algebra-foundations-systems-of-equations-test:
    - thm:systems-verification-test
exports:
  - def:algebra-foundations-systems-of-equations
  - def:system-of-equations
  - def:system-solution
  - def:system-solution-types
  - def:augmented-matrix
  - thm:substitution-elimination-equivalence
  - thm:systems-verification-test
  - thm:algebra-foundations-systems-of-equations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner solve a system of equations without mistaking it for several unrelated single-equation problems?

## Learning Targets

- Interpret a system solution as an ordered pair or tuple that satisfies every equation at once.
- Connect graphing with intersection points.
- Solve linear systems by substitution and elimination.
- Classify one-solution, no-solution, and infinitely-many-solution systems.
- Set up and solve an application system from two constraints.
- Read a small augmented matrix as a compact elimination record.
- Verify every proposed solution in every original equation.

## Prerequisites

This chapter uses graphing, linear equations, slope-intercept form, equivalent equation moves, and ordered pairs. The key shift is simultaneous truth: a solution to one equation is not enough unless it also satisfies the rest of the system.

## Objections

One objection says that a system is just two ordinary equations, so solving either one carefully should be enough.

Another objection says that substitution, elimination, graphing, and matrices are separate tricks rather than views of the same object.

## On The Contrary

A system asks for the common solutions of all equations. The methods differ in appearance, but each method preserves that common solution set.

## Main Answer

> [!def] Systems Of Equations {#def:algebra-foundations-systems-of-equations}
> This chapter studies collections of equations considered together. The goal is to find all variable values that make every equation in the collection true at the same time.

> [!def] System Of Equations {#def:system-of-equations}
> A system of equations is a set of equations with shared variables, treated as one problem whose solution must satisfy all listed equations.

> [!def] System Solution {#def:system-solution}
> A solution of a two-variable system is an ordered pair \((x,y)\) that makes every equation in the system true. For more variables, a solution is an ordered tuple with one coordinate for each variable.

Graphically, each equation describes a set of points. Solving a system means finding their intersection. Algebraically, substitution and elimination rewrite the system while preserving the same common solution set.

| Method | Best when | Invariant |
|--------|-----------|-----------|
| Graphing | Approximate location or visual classification is needed. | Intersection points are common solutions. |
| Substitution | One equation already isolates a variable. | Replacing a variable by an equal expression preserves solutions. |
| Elimination | Coefficients can be made opposites or equal. | Adding/subtracting equivalent equations preserves common solutions. |
| Augmented matrix | Several linear equations need compact bookkeeping. | Row operations preserve the represented linear system. |

### Graphing And Solution Types

> [!def] System Solution Types {#def:system-solution-types}
> A two-line linear system has one solution when the lines intersect once, no solution when the lines are parallel and distinct, and infinitely many solutions when the equations describe the same line.

> [!example] Graph interpretation without a graph {#ex:graph-interpretation-system}
> **Problem.** Classify the system \(y=2x+1\) and \(y=-x+7\).
> **Setup.** A solution is an intersection point, so set the two right sides equal.
> **Steps.**
> 1. Solve \(2x+1=-x+7\).
> 2. Then \(3x=6\), so \(x=2\).
> 3. Substitute into \(y=2x+1\) to get \(y=5\).
> **Answer.** One solution: \((2,5)\).
> **Check.** The pair satisfies both equations: \(5=2(2)+1\) and \(5=-2+7\).

> [!example] Solution type classification {#ex:solution-type-classification}
> **Problem.** Classify \(2x+y=4\) with \(4x+2y=10\), and classify \(2x+y=4\) with \(4x+2y=8\).
> **Setup.** Compare multiples of the first equation.
> **Steps.**
> 1. Multiplying \(2x+y=4\) by \(2\) gives \(4x+2y=8\).
> 2. The equation \(4x+2y=10\) has the same left side but a different right side, so it is parallel and inconsistent.
> 3. The equation \(4x+2y=8\) is exactly the same line as the doubled first equation.
> **Answer.** The first system has no solution; the second has infinitely many solutions.
> **Check.** A common solution cannot make \(4x+2y\) equal both \(8\) and \(10\).

### Substitution And Elimination

> [!thm] Substitution Elimination Equivalence {#thm:substitution-elimination-equivalence}
> Substitution and elimination preserve a system's solution set when each move replaces an expression by an equal expression or combines equations by reversible equality operations.
> [!proof]
> If an ordered pair satisfies the original equations, then replacing one side by an equal expression remains true for that pair. Adding or subtracting equal quantities from equal quantities also preserves truth. Conversely, the recorded reversible moves allow any solution of the rewritten system to satisfy the original system.

> [!example] Substitution system {#ex:substitution-system}
> **Problem.** Solve \(y=2x+1\) and \(3x-y=5\).
> **Setup.** The first equation already isolates \(y\).
> **Steps.**
> 1. Substitute \(2x+1\) for \(y\) in \(3x-y=5\).
> 2. Solve \(3x-(2x+1)=5\), so \(x-1=5\), hence \(x=6\).
> 3. Substitute into \(y=2x+1\) to get \(y=13\).
> **Answer.** \((6,13)\).
> **Check.** \(13=2(6)+1\), and \(3(6)-13=5\).

> [!example] Elimination system {#ex:elimination-system}
> **Problem.** Solve \(2x+3y=7\) and \(4x-3y=5\).
> **Setup.** The \(y\)-coefficients are opposites.
> **Steps.**
> 1. Add the equations to eliminate \(y\): \(6x=12\).
> 2. Solve \(x=2\).
> 3. Substitute into \(2x+3y=7\): \(4+3y=7\), so \(y=1\).
> **Answer.** \((2,1)\).
> **Check.** \(2(2)+3(1)=7\), and \(4(2)-3(1)=5\).

### Applications And Matrix Bridge

An application system begins with variables and two independent constraints. The equations should represent different information, such as a count and a total value.

> [!example] Application setup {#ex:application-system-setup}
> **Problem.** A theater sells 30 tickets. Adult tickets cost 12 dollars and student tickets cost 7 dollars. The total is 270 dollars. How many of each ticket were sold?
> **Setup.** Let \(a\) be adult tickets and \(s\) be student tickets.
> **Steps.**
> 1. Count constraint: \(a+s=30\).
> 2. Revenue constraint: \(12a+7s=270\).
> 3. Substitute \(s=30-a\) into the revenue equation.
> 4. Solve \(12a+7(30-a)=270\), so \(5a=60\), hence \(a=12\) and \(s=18\).
> **Answer.** 12 adult tickets and 18 student tickets.
> **Check.** \(12+18=30\), and \(12(12)+7(18)=270\).

> [!def] Augmented Matrix {#def:augmented-matrix}
> An augmented matrix records the coefficients and constants of a linear system. For example, \(2x+3y=7\) and \(4x-3y=5\) can be recorded as \(\begin{bmatrix}2&3&|&7\\4&-3&|&5\end{bmatrix}\).

The matrix is not a new kind of solution. It is compact bookkeeping for elimination. Row operations correspond to replacing equations by equivalent equation combinations.

> [!thm] Systems Verification Test {#thm:systems-verification-test}
> A system solution is complete only when the proposed ordered pair or tuple is checked in every original equation, and the work explains whether the system has one solution, no solution, or infinitely many solutions when that classification is relevant.
> [!proof]
> Each method may produce candidates or transformed equations. The definition of system solution requires simultaneous truth in the original system. Substitution into every original equation verifies this truth and prevents solving only one equation by mistake.

> [!thm] Systems Of Equations Test {#thm:algebra-foundations-systems-of-equations-test}
> Work with systems of equations is complete when it identifies the common-solution object, selects a method suited to the form, preserves the common solution set through legal moves, classifies the solution type when needed, and verifies results in every original equation.
> [!proof]
> Identifying the object prevents single-equation solving from replacing system solving. Method choice controls the algebra. Legal moves preserve the common solution set. Classification records what kind of answer the system has. Verification in all equations confirms the result.

## Common Failure Modes

- Solving one equation and forgetting the other.
- Reporting \(x\) without the matching \(y\).
- Treating parallel distinct lines as if they intersect.
- Eliminating a variable by adding equations whose coefficients were not made opposites.
- Writing an application equation before defining variables.

## Practice Directions

- State what the ordered pair means before solving.
- Choose graphing for interpretation, substitution for isolated variables, and elimination for matching coefficients.
- In applications, write variables and units before equations.
- Always substitute the final pair into every original equation.

## Replies

To the first objection: a system is not solved by satisfying one equation. The answer must satisfy all equations simultaneously.

To the second objection: the methods are different representations of the same invariant, the common solution set. The chapter uses whichever representation exposes the next legal move most clearly.
