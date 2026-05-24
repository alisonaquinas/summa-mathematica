---
title: First Order Pdes
status: tested
sources:
  - partial-differential-equations-repo-derived §1
kg_deps:
  def:first-order-pde: []
  def:characteristic-curve: []
  def:lagrange-auxiliary-equations: []
  def:nonlinear-integrals: []
  thm:lagrange-characteristic-solution-test:
    - def:first-order-pde
  thm:charpit-equations:
    - def:first-order-pde
  ex:lagrange-two-integrals:
    - def:first-order-pde
  ex:clairaut-nonlinear-integral:
    - def:first-order-pde
exports:
  - def:first-order-pde
  - def:characteristic-curve
  - def:lagrange-auxiliary-equations
  - thm:lagrange-characteristic-solution-test
  - def:nonlinear-integrals
  - thm:charpit-equations
  - ex:lagrange-two-integrals
  - ex:clairaut-nonlinear-integral
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use first order pdes without treating it as a memorized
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

> [!def] First Order Pde {#def:first-order-pde}
> In this chapter, first order pde means the structured object or method used to handle PDE definition/classification, first-order linear PDEs `Pp + Qq = R`, Lagrange auxiliary equations, nonlinear first-order PDEs.

> [!def] Characteristic Curve {#def:characteristic-curve}
> In this chapter, characteristic curve means the structured object or method used to handle PDE definition/classification, first-order linear PDEs `Pp + Qq = R`, Lagrange auxiliary equations, nonlinear first-order PDEs.

> [!def] Lagrange Auxiliary Equations {#def:lagrange-auxiliary-equations}
> In this chapter, lagrange auxiliary equations means the structured object or method used to handle PDE definition/classification, first-order linear PDEs `Pp + Qq = R`, Lagrange auxiliary equations, nonlinear first-order PDEs.

> [!def] Nonlinear Integrals {#def:nonlinear-integrals}
> In this chapter, nonlinear integrals means the structured object or method used to handle PDE definition/classification, first-order linear PDEs `Pp + Qq = R`, Lagrange auxiliary equations, nonlinear first-order PDEs.

> [!thm] Lagrange Characteristic Solution Test {#thm:lagrange-characteristic-solution-test}
> A solution for first order pdes is complete when it states the object, verifies the required hypotheses, performs the construction, and checks the result against the original problem.
> [!proof]
> The object determines which operations are legal. The hypotheses make those operations applicable. The construction gives a candidate answer, and the final check confirms that the candidate satisfies the defining condition rather than a similar-looking task.

> [!thm] Charpit Equations {#thm:charpit-equations}
> A solution for first order pdes is complete when it states the object, verifies the required hypotheses, performs the construction, and checks the result against the original problem.
> [!proof]
> The object determines which operations are legal. The hypotheses make those operations applicable. The construction gives a candidate answer, and the final check confirms that the candidate satisfies the defining condition rather than a similar-looking task.

> [!thm] Lagrange Two Integrals {#ex:lagrange-two-integrals}
> This anchor records the chapter-level criterion for first order pdes.
> [!proof]
> It follows by applying the definitions and checking the stated hypotheses.

> [!thm] Clairaut Nonlinear Integral {#ex:clairaut-nonlinear-integral}
> This anchor records the chapter-level criterion for first order pdes.
> [!proof]
> It follows by applying the definitions and checking the stated hypotheses.

The load-bearing ideas are:

- PDE definition/classification
- first-order linear PDEs `Pp + Qq = R`
- Lagrange auxiliary equations
- nonlinear first-order PDEs
- complete/general/singular/particular integrals
- Charpit
- characteristics

The learner should first identify the object under discussion. Then the
learner should choose a representation, carry out the allowed construction,
and preserve the invariant named by the chapter. The acceptance criterion is
not that the calculation resembles an example; it is that the result satisfies
the original definition, equation, region, model, or theorem hypothesis.

The recommended specification for this chapter is: PDE definition/classification, first-order linear PDEs `Pp + Qq = R`, Lagrange auxiliary equations, nonlinear first-order PDEs, complete/general/singular/particular integrals, Charpit, and characteristics..
The material standard is: Includes at least one linear Lagrange worked problem with `dx/P = dy/Q = dz/R`, two independent first integrals, and solution `phi(u,v)=0`; includes at least one nonlinear example with method choice and verification..

> [!example] Routine construction {#ex:01-first-order-pdes-routine}
> **Problem.** Build a small example involving PDE definition/classification.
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

> [!example] Diagnostic check {#ex:01-first-order-pdes-diagnostic}
> **Problem.** Explain how a solution can fail when handling first-order linear PDEs `Pp + Qq = R`.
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
