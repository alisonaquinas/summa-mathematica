---
title: Duality
status: planned
sources:
  - convex-optimization-source-notes section-duality
kg_deps: []
exports:
  - def:convex-optimization-duality
  - thm:convex-optimization-duality
---

<!-- markdownlint-disable MD028 -->

## Question

What a first-pass reader must know about duality before using it as part of Convex Optimization.

## Learning Targets

- Explain Lagrangian in the chapter's notation.
- Explain weak duality in the chapter's notation.
- Explain strong duality in the chapter's notation.
- Route a problem involving duality to the right prerequisite and continuation material.

## Prerequisites

This planned chapter assumes the prerequisites listed in `book.json` and only uses source-index evidence recorded in `docs/convex-optimization-source-notes.md` and `sources/convex-optimization/`.

## Stub Teaching Spine

> [!def] Duality Core Object {#def:convex-optimization-duality}
> The core object for this chapter is the reusable structure that organizes Lagrangian, weak duality, strong duality. The full chapter should define it, give canonical examples, and separate coordinate, algebraic, analytic, and computational viewpoints when those viewpoints differ.

> [!thm] Duality Working Test {#thm:convex-optimization-duality}
> A problem belongs in this chapter when its hypotheses force the learner to use Lagrangian, weak duality, strong duality. The finished chapter should turn that test into a checklist with examples, nonexamples, and source-backed boundary cases.

> [!ex] First Routing Example {#ex:convex-optimization-duality}
> Problem: Decide whether a sample task is really about duality.
> Setup: Compare the task against the targets Lagrangian, weak duality, strong duality.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. If a target is missing, route to the prerequisite or continuation chapter instead.
> Answer: The task belongs here exactly when the chapter targets are load-bearing, not merely decorative.
> Check: This is a planning example; a replacement-quality chapter must replace it with domain-specific computations and proofs.

## Planned Worked Examples

1. A concrete computation that uses Lagrangian.
2. A proof example that uses weak duality.
3. A boundary example showing when duality should hand off to another book.

## Planned Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.

## Source Notes

- Primary index: `docs/convex-optimization-source-notes.md`.
- Source cache family: `sources/convex-optimization/`.
- Stub status: planned scaffold; not a replacement-quality chapter.
