---
title: Advanced Emission Tomography
status: tested
sources:
  - computational-imaging-ii-repo-derived ch.7
kg_deps: []
exports:
  - def:computational-imaging-ii-advanced-emission-tomography
  - thm:computational-imaging-ii-advanced-emission-tomography-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does advanced emission tomography close a documented source-coverage gap in Computational Imaging II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing artifacts, hardware, task quality, and deep reconstruction gaps.

The chapter uses the clean-room source spine `computational-imaging-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Advanced Emission Tomography Working Object {#def:computational-imaging-ii-advanced-emission-tomography}
> The working object for this chapter is emission activity, detector response, attenuation/scatter/randoms model, Poisson likelihood, and correction or update rule. The chapter method is to
> write the corrected emission likelihood, account for detector physics and backgrounds, perform or inspect an EM/penalized update, and evaluate task quality. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Advanced Emission Tomography Coverage Test {#thm:computational-imaging-ii-advanced-emission-tomography-test}
> A valid advanced emission tomography solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A PET bin mean can include activity response plus scatter and random backgrounds. The update certificate states which corrections enter the likelihood before interpreting hot-spot recovery.

Use the example in three visible passes:

1. Name activity, detector response, attenuation/scatter/randoms, and likelihood.
2. Compute or inspect the corrected update and its task effect.
3. Compare with the near-miss: using a plain y=Ax+eta Gaussian model for count-limited emission data.

## Failure Modes

- Treating `advanced-emission-tomography` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: using a plain y=Ax+eta Gaussian model for count-limited emission data.
- Claiming source coverage without a chapter-level example, exercise, and
  source-map entry.

## Practice

1. Rework the model example with one numerical or structural detail changed.
2. Build a nonexample by violating exactly one condition from the definition.
3. Write a short proof or calculation that uses the chapter method explicitly.
4. Add a source-map sentence explaining why this chapter closes the audit gap.

## Source Boundary

This chapter is clean-room remediation. The source index determines scope, but
the teaching prose, examples, and exercises are repo-authored. Restricted or
unavailable sources remain boundary references only.
