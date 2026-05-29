---
title: Block Ciphers And Modes
status: planned
sources:
  - cryptography-source-notes section-block-ciphers-and-modes
kg_deps: []
exports:
  - def:cryptography-block-ciphers-and-modes
  - thm:cryptography-block-ciphers-and-modes
---

<!-- markdownlint-disable MD028 -->

## Question

What a first-pass reader must know about block ciphers and modes before using it as part of Cryptography.

## Learning Targets

- Explain block ciphers in the chapter's notation.
- Explain modes in the chapter's notation.
- Explain nonce discipline in the chapter's notation.
- Route a problem involving block ciphers and modes to the right prerequisite and continuation material.

## Prerequisites

This planned chapter assumes the prerequisites listed in `book.json` and only uses source-index evidence recorded in `docs/cryptography-source-notes.md` and `sources/cryptography/`.

## Stub Teaching Spine

> [!def] Block Ciphers And Modes Core Object {#def:cryptography-block-ciphers-and-modes}
> The core object for this chapter is the reusable structure that organizes block ciphers, modes, nonce discipline. The full chapter should define it, give canonical examples, and separate coordinate, algebraic, analytic, and computational viewpoints when those viewpoints differ.

> [!thm] Block Ciphers And Modes Working Test {#thm:cryptography-block-ciphers-and-modes}
> A problem belongs in this chapter when its hypotheses force the learner to use block ciphers, modes, nonce discipline. The finished chapter should turn that test into a checklist with examples, nonexamples, and source-backed boundary cases.

> [!ex] First Routing Example {#ex:cryptography-block-ciphers-and-modes}
> Problem: Decide whether a sample task is really about block ciphers and modes.
> Setup: Compare the task against the targets block ciphers, modes, nonce discipline.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. If a target is missing, route to the prerequisite or continuation chapter instead.
> Answer: The task belongs here exactly when the chapter targets are load-bearing, not merely decorative.
> Check: This is a planning example; a replacement-quality chapter must replace it with domain-specific computations and proofs.

## Planned Worked Examples

1. A concrete computation that uses block ciphers.
2. A proof example that uses modes.
3. A boundary example showing when block ciphers and modes should hand off to another book.

## Planned Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.

## Source Notes

- Primary index: `docs/cryptography-source-notes.md`.
- Source cache family: `sources/cryptography/`.
- Stub status: planned scaffold; not a replacement-quality chapter.
