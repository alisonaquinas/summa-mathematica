---
title: Tangent Spaces
status: drafted
sources:
  - differential-geometry-source-notes section-tangent-spaces
kg_deps: []
exports:
  - def:differential-geometry-tangent-spaces
  - thm:differential-geometry-tangent-spaces
---

<!-- markdownlint-disable MD028 -->

## Question

How to recognize the part of Differential Geometry where tangent spaces is the
right organizing language, and how to move from definitions to a usable proof or
calculation route.

## Learning Targets

- Use derivations as a load-bearing idea, not just as vocabulary.
- Use curves as a load-bearing idea, not just as vocabulary.
- Use differentials as a load-bearing idea, not just as vocabulary.
- Build a worked example around derivations.
- Explain when a problem involving tangent spaces should instead route to a prerequisite or continuation chapter.

## Prerequisites

This chapter assumes the prerequisites listed in `book.json`. The draft uses the
source index in `docs/differential-geometry-source-notes.md` and the local source family
under `sources/differential-geometry/` as the boundary map. It avoids copying restricted
source prose.

## Motivation

The point of this chapter is to stop treating tangent spaces as a list
of names. A learner should be able to decide which objects are being studied,
which invariants or tests control them, and which computations are legitimate in
the local setting. The central thread is derivations, curves, and differentials.

The chapter should be read in three passes. First, identify the objects and
their allowed maps. Second, translate the problem into the language of derivations.
Third, use curves and differentials to check whether the proposed argument is valid.

## Core Definitions

> [!def] Tangent Spaces Core Object {#def:differential-geometry-tangent-spaces}
> The core object of this chapter is the structure that packages derivations, curves, and differentials
> into a reusable mathematical setting. In a finished proof or computation, this
> object is not decoration: changing it changes the allowed hypotheses,
> examples, and verification tests.

> [!thm] Tangent Spaces Working Test {#thm:differential-geometry-tangent-spaces}
> A problem belongs in this chapter when its solution genuinely depends on
> derivations, curves, and differentials. If the solution can be completed without those ideas, then the
> problem is probably a prerequisite exercise or a later continuation problem.

## Standard Workflow

1. Name the objects and maps.
2. Record the hypotheses in the chapter's notation.
3. Decide which of derivations, curves, and differentials is load-bearing.
4. Apply the relevant definition, theorem, algorithm, or diagnostic.
5. Check the result against a nonexample or boundary case.

This workflow keeps the learner from using a theorem as a slogan. The theorem
only applies after the objects, hypotheses, and target concept are all visible.

## Worked Example

> [!ex] First Routing Example {#ex:differential-geometry-tangent-spaces}
> Problem: Decide whether a sample task belongs to tangent spaces.
> Setup: Compare the task against the targets derivations, curves, and differentials.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. Try the simplest example where derivations is visible.
> 4. Try one boundary case where curves fails or must be strengthened.
> Answer: The task belongs here exactly when derivations, curves, and differentials control the route.
> Check: If the same solution works after deleting the chapter-specific terms,
> the task is not really testing this chapter.

## Proof And Computation Pattern

The proof pattern is deliberately simple. Start with the object, unfold the
definition tied to derivations, and then use curves as the first test. If the test
passes, continue to differentials. If it fails, write the failure explicitly instead
of forcing a theorem to apply.

For a computational chapter, the same pattern becomes an algorithmic checklist:
initialize the object, compute the invariant attached to derivations, verify the
condition attached to curves, and report the conclusion with the assumptions
still attached.

## Common Failure Modes

- Treating derivations as a label without checking its hypotheses.
- Using curves in a setting where the required structure has not been built.
- Forgetting that differentials may be a continuation topic rather than a first-step tool.
- Hiding the boundary between this chapter and its prerequisites.

## Worked Example Queue

1. A minimal concrete example where derivations is visible by direct inspection.
2. A proof or derivation where curves supplies the decisive step.
3. A boundary example where differentials forces a handoff or stronger hypothesis.

## Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.
4. Build a two-column table separating examples from nonexamples.
5. Write a one-paragraph source-map note explaining which indexed source lane supports the chapter.

## Source Notes

- Primary index: `docs/differential-geometry-source-notes.md`.
- Source cache family: `sources/differential-geometry/`.
- Draft status: first-pass generated chapter. It is suitable as a table-of-contents and teaching-route draft, but still needs source-specific worked mathematics before replacement-quality release.
