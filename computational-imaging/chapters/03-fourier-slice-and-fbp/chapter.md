---
title: Fourier Slice And FBP
status: planned
sources:
  - computational-imaging-source-notes section-fourier-slice-and-fbp
kg_deps: []
exports:
  - def:computational-imaging-fourier-slice-and-fbp
  - thm:computational-imaging-fourier-slice-and-fbp
---

<!-- markdownlint-disable MD028 -->

## Question

What a first-pass reader must know about fourier slice and fbp before using it as part of Computational Imaging.

## Learning Targets

- Explain Fourier slice theorem in the chapter's notation.
- Explain filtered backprojection in the chapter's notation.
- Explain sampling in the chapter's notation.
- Route a problem involving fourier slice and fbp to the right prerequisite and continuation material.

## Prerequisites

This planned chapter assumes the prerequisites listed in `book.json` and only uses source-index evidence recorded in `docs/computational-imaging-source-notes.md` and `sources/computational-imaging/`.

## Stub Teaching Spine

> [!def] Fourier Slice And FBP Core Object {#def:computational-imaging-fourier-slice-and-fbp}
> The core object for this chapter is the reusable structure that organizes Fourier slice theorem, filtered backprojection, sampling. The full chapter should define it, give canonical examples, and separate coordinate, algebraic, analytic, and computational viewpoints when those viewpoints differ.

> [!thm] Fourier Slice And FBP Working Test {#thm:computational-imaging-fourier-slice-and-fbp}
> A problem belongs in this chapter when its hypotheses force the learner to use Fourier slice theorem, filtered backprojection, sampling. The finished chapter should turn that test into a checklist with examples, nonexamples, and source-backed boundary cases.

> [!ex] First Routing Example {#ex:computational-imaging-fourier-slice-and-fbp}
> Problem: Decide whether a sample task is really about fourier slice and fbp.
> Setup: Compare the task against the targets Fourier slice theorem, filtered backprojection, sampling.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. If a target is missing, route to the prerequisite or continuation chapter instead.
> Answer: The task belongs here exactly when the chapter targets are load-bearing, not merely decorative.
> Check: This is a planning example; a replacement-quality chapter must replace it with domain-specific computations and proofs.

## Planned Worked Examples

1. A concrete computation that uses Fourier slice theorem.
2. A proof example that uses filtered backprojection.
3. A boundary example showing when fourier slice and fbp should hand off to another book.

## Planned Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.

## Source Notes

- Primary index: `docs/computational-imaging-source-notes.md`.
- Source cache family: `sources/computational-imaging/`.
- Stub status: planned scaffold; not a replacement-quality chapter.
