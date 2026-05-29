---
title: Proximal And Splitting Methods
status: planned
sources:
  - convex-optimization-source-notes section-proximal-and-splitting-methods
kg_deps: []
exports:
  - def:convex-optimization-proximal-and-splitting-methods
  - thm:convex-optimization-proximal-and-splitting-methods
---

<!-- markdownlint-disable MD028 -->

## Question

What a first-pass reader must know about proximal and splitting methods before using it as part of Convex Optimization.

## Learning Targets

- Explain prox operators in the chapter's notation.
- Explain projected gradient in the chapter's notation.
- Explain ADMM preview in the chapter's notation.
- Route a problem involving proximal and splitting methods to the right prerequisite and continuation material.

## Prerequisites

This planned chapter assumes the prerequisites listed in `book.json` and only uses source-index evidence recorded in `docs/convex-optimization-source-notes.md` and `sources/convex-optimization/`.

## Stub Teaching Spine

> [!def] Proximal And Splitting Methods Core Object {#def:convex-optimization-proximal-and-splitting-methods}
> The core object for this chapter is the reusable structure that organizes prox operators, projected gradient, ADMM preview. The full chapter should define it, give canonical examples, and separate coordinate, algebraic, analytic, and computational viewpoints when those viewpoints differ.

> [!thm] Proximal And Splitting Methods Working Test {#thm:convex-optimization-proximal-and-splitting-methods}
> A problem belongs in this chapter when its hypotheses force the learner to use prox operators, projected gradient, ADMM preview. The finished chapter should turn that test into a checklist with examples, nonexamples, and source-backed boundary cases.

> [!ex] First Routing Example {#ex:convex-optimization-proximal-and-splitting-methods}
> Problem: Decide whether a sample task is really about proximal and splitting methods.
> Setup: Compare the task against the targets prox operators, projected gradient, ADMM preview.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. If a target is missing, route to the prerequisite or continuation chapter instead.
> Answer: The task belongs here exactly when the chapter targets are load-bearing, not merely decorative.
> Check: This is a planning example; a replacement-quality chapter must replace it with domain-specific computations and proofs.

## Planned Worked Examples

1. A concrete computation that uses prox operators.
2. A proof example that uses projected gradient.
3. A boundary example showing when proximal and splitting methods should hand off to another book.

## Planned Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.

## Source Notes

- Primary index: `docs/convex-optimization-source-notes.md`.
- Source cache family: `sources/convex-optimization/`.
- Stub status: planned scaffold; not a replacement-quality chapter.
