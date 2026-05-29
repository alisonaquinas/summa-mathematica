---
title: Optimization Transfer
status: planned
sources:
  - computational-imaging-source-notes section-optimization-transfer
kg_deps: []
exports:
  - def:computational-imaging-optimization-transfer
  - thm:computational-imaging-optimization-transfer
---

<!-- markdownlint-disable MD028 -->

## Question

What a first-pass reader must know about optimization transfer before using it as part of Computational Imaging.

## Learning Targets

- Explain surrogates in the chapter's notation.
- Explain majorize-minimize in the chapter's notation.
- Explain iterative algorithms in the chapter's notation.
- Route a problem involving optimization transfer to the right prerequisite and continuation material.

## Prerequisites

This planned chapter assumes the prerequisites listed in `book.json` and only uses source-index evidence recorded in `docs/computational-imaging-source-notes.md` and `sources/computational-imaging/`.

## Stub Teaching Spine

> [!def] Optimization Transfer Core Object {#def:computational-imaging-optimization-transfer}
> The core object for this chapter is the reusable structure that organizes surrogates, majorize-minimize, iterative algorithms. The full chapter should define it, give canonical examples, and separate coordinate, algebraic, analytic, and computational viewpoints when those viewpoints differ.

> [!thm] Optimization Transfer Working Test {#thm:computational-imaging-optimization-transfer}
> A problem belongs in this chapter when its hypotheses force the learner to use surrogates, majorize-minimize, iterative algorithms. The finished chapter should turn that test into a checklist with examples, nonexamples, and source-backed boundary cases.

> [!ex] First Routing Example {#ex:computational-imaging-optimization-transfer}
> Problem: Decide whether a sample task is really about optimization transfer.
> Setup: Compare the task against the targets surrogates, majorize-minimize, iterative algorithms.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. If a target is missing, route to the prerequisite or continuation chapter instead.
> Answer: The task belongs here exactly when the chapter targets are load-bearing, not merely decorative.
> Check: This is a planning example; a replacement-quality chapter must replace it with domain-specific computations and proofs.

## Planned Worked Examples

1. A concrete computation that uses surrogates.
2. A proof example that uses majorize-minimize.
3. A boundary example showing when optimization transfer should hand off to another book.

## Planned Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.

## Source Notes

- Primary index: `docs/computational-imaging-source-notes.md`.
- Source cache family: `sources/computational-imaging/`.
- Stub status: planned scaffold; not a replacement-quality chapter.
