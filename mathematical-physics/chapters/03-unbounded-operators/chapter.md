---
title: Unbounded Operators
status: drafted
sources:
  - mathematical-physics-source-notes section-unbounded-operators
kg_deps: []
exports:
  - def:mathematical-physics-unbounded-operators
  - thm:mathematical-physics-unbounded-operators
---

<!-- markdownlint-disable MD028 -->

## Question

How to recognize the part of Mathematical Physics where unbounded operators is the
right organizing language, and how to move from definitions to a usable proof or
calculation route.

## Learning Targets

- Use domains as a load-bearing idea, not just as vocabulary.
- Use adjoints as a load-bearing idea, not just as vocabulary.
- Use self-adjointness as a load-bearing idea, not just as vocabulary.
- Build a worked example around domains.
- Explain when a problem involving unbounded operators should instead route to a prerequisite or continuation chapter.

## Prerequisites

This chapter assumes the prerequisites listed in `book.json`. The draft uses the
source index in `docs/mathematical-physics-source-notes.md` and the local source family
under `sources/mathematical-physics/` as the boundary map. It avoids copying restricted
source prose.

## Motivation

The point of this chapter is to stop treating unbounded operators as a list
of names. A learner should be able to decide which objects are being studied,
which invariants or tests control them, and which computations are legitimate in
the local setting. The central thread is domains, adjoints, and self-adjointness.

The chapter should be read in three passes. First, identify the objects and
their allowed maps. Second, translate the problem into the language of domains.
Third, use adjoints and self-adjointness to check whether the proposed argument is valid.

## Core Definitions

> [!def] Unbounded Operators Core Object {#def:mathematical-physics-unbounded-operators}
> The core object of this chapter is the structure that packages domains, adjoints, and self-adjointness
> into a reusable mathematical setting. In a finished proof or computation, this
> object is not decoration: changing it changes the allowed hypotheses,
> examples, and verification tests.

> [!thm] Unbounded Operators Working Test {#thm:mathematical-physics-unbounded-operators}
> A problem belongs in this chapter when its solution genuinely depends on
> domains, adjoints, and self-adjointness. If the solution can be completed without those ideas, then the
> problem is probably a prerequisite exercise or a later continuation problem.

## Standard Workflow

1. Name the objects and maps.
2. Record the hypotheses in the chapter's notation.
3. Decide which of domains, adjoints, and self-adjointness is load-bearing.
4. Apply the relevant definition, theorem, algorithm, or diagnostic.
5. Check the result against a nonexample or boundary case.

This workflow keeps the learner from using a theorem as a slogan. The theorem
only applies after the objects, hypotheses, and target concept are all visible.

## Worked Example

> [!ex] First Routing Example {#ex:mathematical-physics-unbounded-operators}
> Problem: Decide whether a sample task belongs to unbounded operators.
> Setup: Compare the task against the targets domains, adjoints, and self-adjointness.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. Try the simplest example where domains is visible.
> 4. Try one boundary case where adjoints fails or must be strengthened.
> Answer: The task belongs here exactly when domains, adjoints, and self-adjointness control the route.
> Check: If the same solution works after deleting the chapter-specific terms,
> the task is not really testing this chapter.

## Proof And Computation Pattern

The proof pattern is deliberately simple. Start with the object, unfold the
definition tied to domains, and then use adjoints as the first test. If the test
passes, continue to self-adjointness. If it fails, write the failure explicitly instead
of forcing a theorem to apply.

For a computational chapter, the same pattern becomes an algorithmic checklist:
initialize the object, compute the invariant attached to domains, verify the
condition attached to adjoints, and report the conclusion with the assumptions
still attached.

## Common Failure Modes

- Treating domains as a label without checking its hypotheses.
- Using adjoints in a setting where the required structure has not been built.
- Forgetting that self-adjointness may be a continuation topic rather than a first-step tool.
- Hiding the boundary between this chapter and its prerequisites.

## Worked Example Queue

1. A minimal concrete example where domains is visible by direct inspection.
2. A proof or derivation where adjoints supplies the decisive step.
3. A boundary example where self-adjointness forces a handoff or stronger hypothesis.

## Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.
4. Build a two-column table separating examples from nonexamples.
5. Write a one-paragraph source-map note explaining which indexed source lane supports the chapter.

## Source Notes

- Primary index: `docs/mathematical-physics-source-notes.md`.
- Source cache family: `sources/mathematical-physics/`.
- Draft status: first-pass generated chapter. It is suitable as a table-of-contents and teaching-route draft, but still needs source-specific worked mathematics before replacement-quality release.
