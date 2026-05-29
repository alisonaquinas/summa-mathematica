---
title: Number Theoretic Assumptions
status: drafted
sources:
  - cryptography-source-notes section-number-theoretic-assumptions
kg_deps: []
exports:
  - def:cryptography-number-theoretic-assumptions
  - thm:cryptography-number-theoretic-assumptions
---

<!-- markdownlint-disable MD028 -->

## Question

How to recognize the part of Cryptography where number theoretic assumptions is the
right organizing language, and how to move from definitions to a usable proof or
calculation route.

## Learning Targets

- Use RSA as a load-bearing idea, not just as vocabulary.
- Use discrete logarithm as a load-bearing idea, not just as vocabulary.
- Use elliptic curves as a load-bearing idea, not just as vocabulary.
- Build a worked example around RSA.
- Explain when a problem involving number theoretic assumptions should instead route to a prerequisite or continuation chapter.

## Prerequisites

This chapter assumes the prerequisites listed in `book.json`. The draft uses the
source index in `docs/cryptography-source-notes.md` and the local source family
under `sources/cryptography/` as the boundary map. It avoids copying restricted
source prose.

## Motivation

The point of this chapter is to stop treating number theoretic assumptions as a list
of names. A learner should be able to decide which objects are being studied,
which invariants or tests control them, and which computations are legitimate in
the local setting. The central thread is RSA, discrete logarithm, and elliptic curves.

The chapter should be read in three passes. First, identify the objects and
their allowed maps. Second, translate the problem into the language of RSA.
Third, use discrete logarithm and elliptic curves to check whether the proposed argument is valid.

## Core Definitions

> [!def] Number Theoretic Assumptions Core Object {#def:cryptography-number-theoretic-assumptions}
> The core object of this chapter is the structure that packages RSA, discrete logarithm, and elliptic curves
> into a reusable mathematical setting. In a finished proof or computation, this
> object is not decoration: changing it changes the allowed hypotheses,
> examples, and verification tests.

> [!thm] Number Theoretic Assumptions Working Test {#thm:cryptography-number-theoretic-assumptions}
> A problem belongs in this chapter when its solution genuinely depends on
> RSA, discrete logarithm, and elliptic curves. If the solution can be completed without those ideas, then the
> problem is probably a prerequisite exercise or a later continuation problem.

## Standard Workflow

1. Name the objects and maps.
2. Record the hypotheses in the chapter's notation.
3. Decide which of RSA, discrete logarithm, and elliptic curves is load-bearing.
4. Apply the relevant definition, theorem, algorithm, or diagnostic.
5. Check the result against a nonexample or boundary case.

This workflow keeps the learner from using a theorem as a slogan. The theorem
only applies after the objects, hypotheses, and target concept are all visible.

## Worked Example

> [!ex] First Routing Example {#ex:cryptography-number-theoretic-assumptions}
> Problem: Decide whether a sample task belongs to number theoretic assumptions.
> Setup: Compare the task against the targets RSA, discrete logarithm, and elliptic curves.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. Try the simplest example where RSA is visible.
> 4. Try one boundary case where discrete logarithm fails or must be strengthened.
> Answer: The task belongs here exactly when RSA, discrete logarithm, and elliptic curves control the route.
> Check: If the same solution works after deleting the chapter-specific terms,
> the task is not really testing this chapter.

## Proof And Computation Pattern

The proof pattern is deliberately simple. Start with the object, unfold the
definition tied to RSA, and then use discrete logarithm as the first test. If the test
passes, continue to elliptic curves. If it fails, write the failure explicitly instead
of forcing a theorem to apply.

For a computational chapter, the same pattern becomes an algorithmic checklist:
initialize the object, compute the invariant attached to RSA, verify the
condition attached to discrete logarithm, and report the conclusion with the assumptions
still attached.

## Common Failure Modes

- Treating RSA as a label without checking its hypotheses.
- Using discrete logarithm in a setting where the required structure has not been built.
- Forgetting that elliptic curves may be a continuation topic rather than a first-step tool.
- Hiding the boundary between this chapter and its prerequisites.

## Worked Example Queue

1. A minimal concrete example where RSA is visible by direct inspection.
2. A proof or derivation where discrete logarithm supplies the decisive step.
3. A boundary example where elliptic curves forces a handoff or stronger hypothesis.

## Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.
4. Build a two-column table separating examples from nonexamples.
5. Write a one-paragraph source-map note explaining which indexed source lane supports the chapter.

## Source Notes

- Primary index: `docs/cryptography-source-notes.md`.
- Source cache family: `sources/cryptography/`.
- Draft status: first-pass generated chapter. It is suitable as a table-of-contents and teaching-route draft, but still needs source-specific worked mathematics before replacement-quality release.
