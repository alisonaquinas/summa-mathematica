---
title: Number Theoretic Assumptions
status: planned
sources:
  - cryptography-source-notes section-number-theoretic-assumptions
kg_deps: []
exports:
  - def:cryptography-number-theoretic-assumptions
  - thm:cryptography-number-theoretic-assumptions
---

<!-- markdownlint-disable MD028 -->

## Question

What a first-pass reader must know about number theoretic assumptions before using it as part of Cryptography.

## Learning Targets

- Explain RSA in the chapter's notation.
- Explain discrete logarithm in the chapter's notation.
- Explain elliptic curves in the chapter's notation.
- Route a problem involving number theoretic assumptions to the right prerequisite and continuation material.

## Prerequisites

This planned chapter assumes the prerequisites listed in `book.json` and only uses source-index evidence recorded in `docs/cryptography-source-notes.md` and `sources/cryptography/`.

## Stub Teaching Spine

> [!def] Number Theoretic Assumptions Core Object {#def:cryptography-number-theoretic-assumptions}
> The core object for this chapter is the reusable structure that organizes RSA, discrete logarithm, elliptic curves. The full chapter should define it, give canonical examples, and separate coordinate, algebraic, analytic, and computational viewpoints when those viewpoints differ.

> [!thm] Number Theoretic Assumptions Working Test {#thm:cryptography-number-theoretic-assumptions}
> A problem belongs in this chapter when its hypotheses force the learner to use RSA, discrete logarithm, elliptic curves. The finished chapter should turn that test into a checklist with examples, nonexamples, and source-backed boundary cases.

> [!ex] First Routing Example {#ex:cryptography-number-theoretic-assumptions}
> Problem: Decide whether a sample task is really about number theoretic assumptions.
> Setup: Compare the task against the targets RSA, discrete logarithm, elliptic curves.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. If a target is missing, route to the prerequisite or continuation chapter instead.
> Answer: The task belongs here exactly when the chapter targets are load-bearing, not merely decorative.
> Check: This is a planning example; a replacement-quality chapter must replace it with domain-specific computations and proofs.

## Planned Worked Examples

1. A concrete computation that uses RSA.
2. A proof example that uses discrete logarithm.
3. A boundary example showing when number theoretic assumptions should hand off to another book.

## Planned Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.

## Source Notes

- Primary index: `docs/cryptography-source-notes.md`.
- Source cache family: `sources/cryptography/`.
- Stub status: planned scaffold; not a replacement-quality chapter.
