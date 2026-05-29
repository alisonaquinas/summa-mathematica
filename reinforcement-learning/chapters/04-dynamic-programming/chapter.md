---
title: Dynamic Programming
status: planned
sources:
  - reinforcement-learning-source-notes section-dynamic-programming
kg_deps: []
exports:
  - def:reinforcement-learning-dynamic-programming
  - thm:reinforcement-learning-dynamic-programming
---

<!-- markdownlint-disable MD028 -->

## Question

What a first-pass reader must know about dynamic programming before using it as part of Reinforcement Learning.

## Learning Targets

- Explain policy evaluation in the chapter's notation.
- Explain value iteration in the chapter's notation.
- Explain policy iteration in the chapter's notation.
- Route a problem involving dynamic programming to the right prerequisite and continuation material.

## Prerequisites

This planned chapter assumes the prerequisites listed in `book.json` and only uses source-index evidence recorded in `docs/reinforcement-learning-source-notes.md` and `sources/reinforcement-learning/`.

## Stub Teaching Spine

> [!def] Dynamic Programming Core Object {#def:reinforcement-learning-dynamic-programming}
> The core object for this chapter is the reusable structure that organizes policy evaluation, value iteration, policy iteration. The full chapter should define it, give canonical examples, and separate coordinate, algebraic, analytic, and computational viewpoints when those viewpoints differ.

> [!thm] Dynamic Programming Working Test {#thm:reinforcement-learning-dynamic-programming}
> A problem belongs in this chapter when its hypotheses force the learner to use policy evaluation, value iteration, policy iteration. The finished chapter should turn that test into a checklist with examples, nonexamples, and source-backed boundary cases.

> [!ex] First Routing Example {#ex:reinforcement-learning-dynamic-programming}
> Problem: Decide whether a sample task is really about dynamic programming.
> Setup: Compare the task against the targets policy evaluation, value iteration, policy iteration.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. If a target is missing, route to the prerequisite or continuation chapter instead.
> Answer: The task belongs here exactly when the chapter targets are load-bearing, not merely decorative.
> Check: This is a planning example; a replacement-quality chapter must replace it with domain-specific computations and proofs.

## Planned Worked Examples

1. A concrete computation that uses policy evaluation.
2. A proof example that uses value iteration.
3. A boundary example showing when dynamic programming should hand off to another book.

## Planned Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.

## Source Notes

- Primary index: `docs/reinforcement-learning-source-notes.md`.
- Source cache family: `sources/reinforcement-learning/`.
- Stub status: planned scaffold; not a replacement-quality chapter.
