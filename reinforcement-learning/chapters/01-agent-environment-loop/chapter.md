---
title: Agent Environment Loop
status: planned
sources:
  - reinforcement-learning-source-notes section-agent-environment-loop
kg_deps: []
exports:
  - def:reinforcement-learning-agent-environment-loop
  - thm:reinforcement-learning-agent-environment-loop
---

<!-- markdownlint-disable MD028 -->

## Question

What a first-pass reader must know about agent environment loop before using it as part of Reinforcement Learning.

## Learning Targets

- Explain states in the chapter's notation.
- Explain actions in the chapter's notation.
- Explain returns in the chapter's notation.
- Route a problem involving agent environment loop to the right prerequisite and continuation material.

## Prerequisites

This planned chapter assumes the prerequisites listed in `book.json` and only uses source-index evidence recorded in `docs/reinforcement-learning-source-notes.md` and `sources/reinforcement-learning/`.

## Stub Teaching Spine

> [!def] Agent Environment Loop Core Object {#def:reinforcement-learning-agent-environment-loop}
> The core object for this chapter is the reusable structure that organizes states, actions, returns. The full chapter should define it, give canonical examples, and separate coordinate, algebraic, analytic, and computational viewpoints when those viewpoints differ.

> [!thm] Agent Environment Loop Working Test {#thm:reinforcement-learning-agent-environment-loop}
> A problem belongs in this chapter when its hypotheses force the learner to use states, actions, returns. The finished chapter should turn that test into a checklist with examples, nonexamples, and source-backed boundary cases.

> [!ex] First Routing Example {#ex:reinforcement-learning-agent-environment-loop}
> Problem: Decide whether a sample task is really about agent environment loop.
> Setup: Compare the task against the targets states, actions, returns.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. If a target is missing, route to the prerequisite or continuation chapter instead.
> Answer: The task belongs here exactly when the chapter targets are load-bearing, not merely decorative.
> Check: This is a planning example; a replacement-quality chapter must replace it with domain-specific computations and proofs.

## Planned Worked Examples

1. A concrete computation that uses states.
2. A proof example that uses actions.
3. A boundary example showing when agent environment loop should hand off to another book.

## Planned Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.

## Source Notes

- Primary index: `docs/reinforcement-learning-source-notes.md`.
- Source cache family: `sources/reinforcement-learning/`.
- Stub status: planned scaffold; not a replacement-quality chapter.
