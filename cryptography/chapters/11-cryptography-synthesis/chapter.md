---
title: Cryptography Synthesis
status: drafted
sources:
  - cryptography-source-notes section-cryptography-synthesis
kg_deps: []
exports:
  - def:cryptography-cryptography-synthesis
  - thm:cryptography-cryptography-synthesis
---

<!-- markdownlint-disable MD028 -->

## Question

How to recognize the part of Cryptography where cryptography synthesis is the
right organizing language, and how to move from definitions to a usable proof or
calculation route.

## Learning Targets

- Use primitive selection as a load-bearing idea, not just as vocabulary.
- Use proof-vs-engineering routing as a load-bearing idea, not just as vocabulary.
- Use continuation map as a load-bearing idea, not just as vocabulary.
- Build a worked example around primitive selection.
- Explain when a problem involving cryptography synthesis should instead route to a prerequisite or continuation chapter.

## Prerequisites

This chapter assumes the prerequisites listed in `book.json`. The draft uses the
source index in `docs/cryptography-source-notes.md` and the local source family
under `sources/cryptography/` as the boundary map. It avoids copying restricted
source prose.

## Motivation

The point of this chapter is to stop treating cryptography synthesis as a list
of names. A learner should be able to decide which objects are being studied,
which invariants or tests control them, and which computations are legitimate in
the local setting. The central thread is primitive selection, proof-vs-engineering routing, and continuation map.

The chapter should be read in three passes. First, identify the objects and
their allowed maps. Second, translate the problem into the language of primitive selection.
Third, use proof-vs-engineering routing and continuation map to check whether the proposed argument is valid.

## Core Definitions

> [!def] Cryptography Synthesis Core Object {#def:cryptography-cryptography-synthesis}
> The core object of this chapter is the structure that packages primitive selection, proof-vs-engineering routing, and continuation map
> into a reusable mathematical setting. In a finished proof or computation, this
> object is not decoration: changing it changes the allowed hypotheses,
> examples, and verification tests.

> [!thm] Cryptography Synthesis Working Test {#thm:cryptography-cryptography-synthesis}
> A problem belongs in this chapter when its solution genuinely depends on
> primitive selection, proof-vs-engineering routing, and continuation map. If the solution can be completed without those ideas, then the
> problem is probably a prerequisite exercise or a later continuation problem.

## Standard Workflow

1. Name the objects and maps.
2. Record the hypotheses in the chapter's notation.
3. Decide which of primitive selection, proof-vs-engineering routing, and continuation map is load-bearing.
4. Apply the relevant definition, theorem, algorithm, or diagnostic.
5. Check the result against a nonexample or boundary case.

This workflow keeps the learner from using a theorem as a slogan. The theorem
only applies after the objects, hypotheses, and target concept are all visible.

## Worked Example

> [!ex] First Routing Example {#ex:cryptography-cryptography-synthesis}
> Problem: Decide whether a sample task belongs to cryptography synthesis.
> Setup: Compare the task against the targets primitive selection, proof-vs-engineering routing, and continuation map.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. Try the simplest example where primitive selection is visible.
> 4. Try one boundary case where proof-vs-engineering routing fails or must be strengthened.
> Answer: The task belongs here exactly when primitive selection, proof-vs-engineering routing, and continuation map control the route.
> Check: If the same solution works after deleting the chapter-specific terms,
> the task is not really testing this chapter.

## Proof And Computation Pattern

The proof pattern is deliberately simple. Start with the object, unfold the
definition tied to primitive selection, and then use proof-vs-engineering routing as the first test. If the test
passes, continue to continuation map. If it fails, write the failure explicitly instead
of forcing a theorem to apply.

For a computational chapter, the same pattern becomes an algorithmic checklist:
initialize the object, compute the invariant attached to primitive selection, verify the
condition attached to proof-vs-engineering routing, and report the conclusion with the assumptions
still attached.

## Common Failure Modes

- Treating primitive selection as a label without checking its hypotheses.
- Using proof-vs-engineering routing in a setting where the required structure has not been built.
- Forgetting that continuation map may be a continuation topic rather than a first-step tool.
- Hiding the boundary between this chapter and its prerequisites.

## Worked Example Queue

1. A minimal concrete example where primitive selection is visible by direct inspection.
2. A proof or derivation where proof-vs-engineering routing supplies the decisive step.
3. A boundary example where continuation map forces a handoff or stronger hypothesis.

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
