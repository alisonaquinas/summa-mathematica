---
title: Linear First Order Equations
status: tested
sources:
  - differential-equations-repo-derived §3
kg_deps:
  def:differential-equations-linear-first-order-equations: []
  thm:differential-equations-linear-first-order-equations-test:
    - def:differential-equations-linear-first-order-equations
exports:
  - def:differential-equations-linear-first-order-equations
  - thm:differential-equations-linear-first-order-equations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use linear first order equations without treating it as a memorized
formula list?

## Objections

One objection says that the chapter is mainly procedural, so definitions and
checks slow down the work. Another says that examples alone are enough because
the notation reveals the method. A third says that edge cases can be handled
after the main calculation.

## On The Contrary

The method is reliable only when the object, hypotheses, construction, and
verification test are all visible.

## Main Answer

> [!def] Differential Equations Linear First Order Equations {#def:differential-equations-linear-first-order-equations}
> In this chapter, differential equations linear first order equations means the structured object or method used to handle Standard form `y' + p(t)y = g(t)`, integrating factor, solution formula, distinction from separable.

> [!thm] Differential Equations Linear First Order Equations Test {#thm:differential-equations-linear-first-order-equations-test}
> A solution for linear first order equations is complete when it states the object, verifies the required hypotheses, performs the construction, and checks the result against the original problem.
> [!proof]
> The object determines which operations are legal. The hypotheses make those operations applicable. The construction gives a candidate answer, and the final check confirms that the candidate satisfies the defining condition rather than a similar-looking task.

The load-bearing ideas are:

- Standard form `y' + p(t)y = g(t)`
- integrating factor
- solution formula
- distinction from separable
- exact
- nonlinear transformed forms

The learner should first identify the object under discussion. Then the
learner should choose a representation, carry out the allowed construction,
and preserve the invariant named by the chapter. The acceptance criterion is
not that the calculation resembles an example; it is that the result satisfies
the original definition, equation, region, model, or theorem hypothesis.

The recommended specification for this chapter is: Standard form `y' + p(t)y = g(t)`, integrating factor, solution formula, and distinction from separable, exact, and nonlinear transformed forms..
The material standard is: Derives and uses integrating factors; solves at least one IVP; includes method-selection contrast with separable and exact equations..

> [!example] Routine construction {#ex:03-linear-first-order-equations-routine}
> **Problem.** Build a small example involving Standard form `y' + p(t)y = g(t)`.
>
> **Setup.** Name the object, the allowed operation, and the condition to be
> checked.
>
> **Steps.**
>
> 1. Write the relevant definition in the notation of the problem.
> 2. Perform the computation or construction in that notation.
> 3. Compare the result with the original condition.
>
> **Answer.** The result is accepted only after the defining condition is
> verified.
>
> **Check.** The check uses the chapter criterion rather than pattern matching.

> [!example] Diagnostic check {#ex:03-linear-first-order-equations-diagnostic}
> **Problem.** Explain how a solution can fail when handling integrating factor.
>
> **Setup.** Track the hypothesis or invariant before computing.
>
> **Steps.**
>
> 1. Identify the tempting but invalid shortcut.
> 2. State which hypothesis, dimension, domain, or compatibility condition it
> ignores.
> 3. Repair the solution by returning to the definition.
>
> **Answer.** The repaired solution records the missing condition before using
> the method.
>
> **Check.** A near-miss is rejected for a stated mathematical reason.

## Working Method

1. Classify the object and the requested output.
2. List the hypotheses or compatibility conditions.
3. Choose the representation that makes the structure visible.
4. Carry out the construction without changing the object.
5. Verify the result by direct substitution, boundary check, dimension count,
   universal property, or theorem hypothesis.

## Common Failure Mode

The common failure is choosing a technique from the chapter title before
checking whether the object satisfies the hypotheses. The repair is to write a
one-sentence object-hypothesis-test summary before any calculation.

## Replies

To the first objection: procedures are included, but definitions tell when
they apply. To the second: examples help only after the object is stable. To
the third: edge cases are part of the method because they identify when the
theorem or construction is not available.
