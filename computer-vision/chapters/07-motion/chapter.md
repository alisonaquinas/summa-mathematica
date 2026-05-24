---
title: Motion
status: tested
sources:
  - computer-vision-repo-derived §7
kg_deps:
  def:computer-vision-motion: []
  thm:computer-vision-motion-test:
    - def:computer-vision-motion
exports:
  - def:computer-vision-motion
  - thm:computer-vision-motion-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use motion without treating it as a memorized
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

> [!def] Computer Vision Motion {#def:computer-vision-motion}
> In this chapter, computer vision motion means the structured object or method used to handle Frame-to-frame motion, brightness constancy, optical flow, aperture problem.

> [!thm] Computer Vision Motion Test {#thm:computer-vision-motion-test}
> A solution for motion is complete when it states the object, verifies the required hypotheses, performs the construction, and checks the result against the original problem.
> [!proof]
> The object determines which operations are legal. The hypotheses make those operations applicable. The construction gives a candidate answer, and the final check confirms that the candidate satisfies the defining condition rather than a similar-looking task.

The load-bearing ideas are:

- Frame-to-frame motion
- brightness constancy
- optical flow
- aperture problem
- Lucas-Kanade/Horn-Schunck ideas
- parametric motion
- motion segmentation
- video stabilization

The learner should first identify the object under discussion. Then the
learner should choose a representation, carry out the allowed construction,
and preserve the invariant named by the chapter. The acceptance criterion is
not that the calculation resembles an example; it is that the result satisfies
the original definition, equation, region, model, or theorem hypothesis.

The recommended specification for this chapter is: Frame-to-frame motion; brightness constancy; optical flow; aperture problem; Lucas-Kanade/Horn-Schunck ideas; parametric motion; motion segmentation; video stabilization..
The material standard is: Aligns to Szeliski Ch. 9 and segmentation/tracking/recognition routing; includes at least one flow-field visualization or small numeric flow example; exercises must test brightness-constancy assumptions and failure under occlusion/illumination change; depends on filtering, gradients, and feature matching..

> [!example] Routine construction {#ex:07-motion-routine}
> **Problem.** Build a small example involving Frame-to-frame motion.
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

> [!example] Diagnostic check {#ex:07-motion-diagnostic}
> **Problem.** Explain how a solution can fail when handling brightness constancy.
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
