---
title: Imaging Models
status: planned
sources:
  - computational-imaging-source-notes section-imaging-models
kg_deps: []
exports:
  - def:computational-imaging-imaging-models
  - thm:computational-imaging-imaging-models
---

<!-- markdownlint-disable MD028 -->

## Question

What a first-pass reader must know about imaging models before using it as part of Computational Imaging.

## Learning Targets

- Explain forward model in the chapter's notation.
- Explain system matrix in the chapter's notation.
- Explain noise model in the chapter's notation.
- Route a problem involving imaging models to the right prerequisite and continuation material.

## Prerequisites

This planned chapter assumes the prerequisites listed in `book.json` and only uses source-index evidence recorded in `docs/computational-imaging-source-notes.md` and `sources/computational-imaging/`.

## Stub Teaching Spine

> [!def] Imaging Models Core Object {#def:computational-imaging-imaging-models}
> The core object for this chapter is the reusable structure that organizes forward model, system matrix, noise model. The full chapter should define it, give canonical examples, and separate coordinate, algebraic, analytic, and computational viewpoints when those viewpoints differ.

> [!thm] Imaging Models Working Test {#thm:computational-imaging-imaging-models}
> A problem belongs in this chapter when its hypotheses force the learner to use forward model, system matrix, noise model. The finished chapter should turn that test into a checklist with examples, nonexamples, and source-backed boundary cases.

> [!ex] First Routing Example {#ex:computational-imaging-imaging-models}
> Problem: Decide whether a sample task is really about imaging models.
> Setup: Compare the task against the targets forward model, system matrix, noise model.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. If a target is missing, route to the prerequisite or continuation chapter instead.
> Answer: The task belongs here exactly when the chapter targets are load-bearing, not merely decorative.
> Check: This is a planning example; a replacement-quality chapter must replace it with domain-specific computations and proofs.

## Planned Worked Examples

1. A concrete computation that uses forward model.
2. A proof example that uses system matrix.
3. A boundary example showing when imaging models should hand off to another book.

## Planned Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.

## Source Notes

- Primary index: `docs/computational-imaging-source-notes.md`.
- Source cache family: `sources/computational-imaging/`.
- Stub status: planned scaffold; not a replacement-quality chapter.
