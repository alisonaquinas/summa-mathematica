---
title: Q Learning And SARSA
status: planned
sources:
  - reinforcement-learning-source-notes section-q-learning-and-sarsa
kg_deps: []
exports:
  - def:reinforcement-learning-q-learning-and-sarsa
  - thm:reinforcement-learning-q-learning-and-sarsa
---

<!-- markdownlint-disable MD028 -->

## Question

What a first-pass reader must know about q learning and sarsa before using it as part of Reinforcement Learning.

## Learning Targets

- Explain off-policy control in the chapter's notation.
- Explain on-policy control in the chapter's notation.
- Explain convergence conditions in the chapter's notation.
- Route a problem involving q learning and sarsa to the right prerequisite and continuation material.

## Prerequisites

This planned chapter assumes the prerequisites listed in `book.json` and only uses source-index evidence recorded in `docs/reinforcement-learning-source-notes.md` and `sources/reinforcement-learning/`.

## Stub Teaching Spine

> [!def] Q Learning And SARSA Core Object {#def:reinforcement-learning-q-learning-and-sarsa}
> The core object for this chapter is the reusable structure that organizes off-policy control, on-policy control, convergence conditions. The full chapter should define it, give canonical examples, and separate coordinate, algebraic, analytic, and computational viewpoints when those viewpoints differ.

> [!thm] Q Learning And SARSA Working Test {#thm:reinforcement-learning-q-learning-and-sarsa}
> A problem belongs in this chapter when its hypotheses force the learner to use off-policy control, on-policy control, convergence conditions. The finished chapter should turn that test into a checklist with examples, nonexamples, and source-backed boundary cases.

> [!ex] First Routing Example {#ex:reinforcement-learning-q-learning-and-sarsa}
> Problem: Decide whether a sample task is really about q learning and sarsa.
> Setup: Compare the task against the targets off-policy control, on-policy control, convergence conditions.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. If a target is missing, route to the prerequisite or continuation chapter instead.
> Answer: The task belongs here exactly when the chapter targets are load-bearing, not merely decorative.
> Check: This is a planning example; a replacement-quality chapter must replace it with domain-specific computations and proofs.

## Planned Worked Examples

1. A concrete computation that uses off-policy control.
2. A proof example that uses on-policy control.
3. A boundary example showing when q learning and sarsa should hand off to another book.

## Planned Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.

## Source Notes

- Primary index: `docs/reinforcement-learning-source-notes.md`.
- Source cache family: `sources/reinforcement-learning/`.
- Stub status: planned scaffold; not a replacement-quality chapter.
