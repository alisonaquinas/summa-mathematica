---
title: Applications
status: planned
sources:
  - convex-optimization-source-notes section-applications
kg_deps: []
exports:
  - def:convex-optimization-applications
  - thm:convex-optimization-applications
---

<!-- markdownlint-disable MD028 -->

## Question

What a first-pass reader must know about applications before using it as part of Convex Optimization.

## Learning Targets

- Explain least squares in the chapter's notation.
- Explain statistical estimation in the chapter's notation.
- Explain geometric programs in the chapter's notation.
- Route a problem involving applications to the right prerequisite and continuation material.

## Prerequisites

This planned chapter assumes the prerequisites listed in `book.json` and only uses source-index evidence recorded in `docs/convex-optimization-source-notes.md` and `sources/convex-optimization/`.

## Stub Teaching Spine

> [!def] Applications Core Object {#def:convex-optimization-applications}
> The core object for this chapter is the reusable structure that organizes least squares, statistical estimation, geometric programs. The full chapter should define it, give canonical examples, and separate coordinate, algebraic, analytic, and computational viewpoints when those viewpoints differ.

> [!thm] Applications Working Test {#thm:convex-optimization-applications}
> A problem belongs in this chapter when its hypotheses force the learner to use least squares, statistical estimation, geometric programs. The finished chapter should turn that test into a checklist with examples, nonexamples, and source-backed boundary cases.

> [!ex] First Routing Example {#ex:convex-optimization-applications}
> Problem: Decide whether a sample task is really about applications.
> Setup: Compare the task against the targets least squares, statistical estimation, geometric programs.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. If a target is missing, route to the prerequisite or continuation chapter instead.
> Answer: The task belongs here exactly when the chapter targets are load-bearing, not merely decorative.
> Check: This is a planning example; a replacement-quality chapter must replace it with domain-specific computations and proofs.

## Planned Worked Examples

1. A concrete computation that uses least squares.
2. A proof example that uses statistical estimation.
3. A boundary example showing when applications should hand off to another book.

## Planned Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.

## Source Notes

- Primary index: `docs/convex-optimization-source-notes.md`.
- Source cache family: `sources/convex-optimization/`.
- Stub status: planned scaffold; not a replacement-quality chapter.
