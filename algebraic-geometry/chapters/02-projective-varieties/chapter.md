---
title: Projective Varieties
status: drafted
sources:
  - algebraic-geometry-source-notes section-projective-varieties
kg_deps: []
exports:
  - def:algebraic-geometry-projective-varieties
  - thm:algebraic-geometry-projective-varieties
---

<!-- markdownlint-disable MD028 -->

## Question

How to recognize the part of Algebraic Geometry where projective varieties is the
right organizing language, and how to move from definitions to a usable proof or
calculation route.

## Learning Targets

- Use homogeneous coordinates as a load-bearing idea, not just as vocabulary.
- Use projective closure as a load-bearing idea, not just as vocabulary.
- Use Bezout orientation as a load-bearing idea, not just as vocabulary.
- Build a worked example around homogeneous coordinates.
- Explain when a problem involving projective varieties should instead route to a prerequisite or continuation chapter.

## Prerequisites

This chapter assumes the prerequisites listed in `book.json`. The draft uses the
source index in `docs/algebraic-geometry-source-notes.md` and the local source family
under `sources/algebraic-geometry/` as the boundary map. It avoids copying restricted
source prose.

## Motivation

The point of this chapter is to stop treating projective varieties as a list
of names. A learner should be able to decide which objects are being studied,
which invariants or tests control them, and which computations are legitimate in
the local setting. The central thread is homogeneous coordinates, projective closure, and Bezout orientation.

The chapter should be read in three passes. First, identify the objects and
their allowed maps. Second, translate the problem into the language of homogeneous coordinates.
Third, use projective closure and Bezout orientation to check whether the proposed argument is valid.

## Core Definitions

> [!def] Projective Varieties Core Object {#def:algebraic-geometry-projective-varieties}
> The core object of this chapter is the structure that packages homogeneous coordinates, projective closure, and Bezout orientation
> into a reusable mathematical setting. In a finished proof or computation, this
> object is not decoration: changing it changes the allowed hypotheses,
> examples, and verification tests.

> [!thm] Projective Varieties Working Test {#thm:algebraic-geometry-projective-varieties}
> A problem belongs in this chapter when its solution genuinely depends on
> homogeneous coordinates, projective closure, and Bezout orientation. If the solution can be completed without those ideas, then the
> problem is probably a prerequisite exercise or a later continuation problem.

## Standard Workflow

1. Name the objects and maps.
2. Record the hypotheses in the chapter's notation.
3. Decide which of homogeneous coordinates, projective closure, and Bezout orientation is load-bearing.
4. Apply the relevant definition, theorem, algorithm, or diagnostic.
5. Check the result against a nonexample or boundary case.

This workflow keeps the learner from using a theorem as a slogan. The theorem
only applies after the objects, hypotheses, and target concept are all visible.

## Worked Example

> [!ex] First Routing Example {#ex:algebraic-geometry-projective-varieties}
> Problem: Decide whether a sample task belongs to projective varieties.
> Setup: Compare the task against the targets homogeneous coordinates, projective closure, and Bezout orientation.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. Try the simplest example where homogeneous coordinates is visible.
> 4. Try one boundary case where projective closure fails or must be strengthened.
> Answer: The task belongs here exactly when homogeneous coordinates, projective closure, and Bezout orientation control the route.
> Check: If the same solution works after deleting the chapter-specific terms,
> the task is not really testing this chapter.

## Proof And Computation Pattern

The proof pattern is deliberately simple. Start with the object, unfold the
definition tied to homogeneous coordinates, and then use projective closure as the first test. If the test
passes, continue to Bezout orientation. If it fails, write the failure explicitly instead
of forcing a theorem to apply.

For a computational chapter, the same pattern becomes an algorithmic checklist:
initialize the object, compute the invariant attached to homogeneous coordinates, verify the
condition attached to projective closure, and report the conclusion with the assumptions
still attached.

## Common Failure Modes

- Treating homogeneous coordinates as a label without checking its hypotheses.
- Using projective closure in a setting where the required structure has not been built.
- Forgetting that Bezout orientation may be a continuation topic rather than a first-step tool.
- Hiding the boundary between this chapter and its prerequisites.

## Worked Example Queue

1. A minimal concrete example where homogeneous coordinates is visible by direct inspection.
2. A proof or derivation where projective closure supplies the decisive step.
3. A boundary example where Bezout orientation forces a handoff or stronger hypothesis.

## Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.
4. Build a two-column table separating examples from nonexamples.
5. Write a one-paragraph source-map note explaining which indexed source lane supports the chapter.

## Source Notes

- Primary index: `docs/algebraic-geometry-source-notes.md`.
- Source cache family: `sources/algebraic-geometry/`.
- Draft status: first-pass generated chapter. It is suitable as a table-of-contents and teaching-route draft, but still needs source-specific worked mathematics before replacement-quality release.
