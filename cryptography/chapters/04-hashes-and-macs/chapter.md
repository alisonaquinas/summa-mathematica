---
title: Hashes And MACs
status: planned
sources:
  - cryptography-source-notes section-hashes-and-macs
kg_deps: []
exports:
  - def:cryptography-hashes-and-macs
  - thm:cryptography-hashes-and-macs
---

<!-- markdownlint-disable MD028 -->

## Question

What a first-pass reader must know about hashes and macs before using it as part of Cryptography.

## Learning Targets

- Explain collision resistance in the chapter's notation.
- Explain MACs in the chapter's notation.
- Explain universal hashing in the chapter's notation.
- Route a problem involving hashes and macs to the right prerequisite and continuation material.

## Prerequisites

This planned chapter assumes the prerequisites listed in `book.json` and only uses source-index evidence recorded in `docs/cryptography-source-notes.md` and `sources/cryptography/`.

## Stub Teaching Spine

> [!def] Hashes And MACs Core Object {#def:cryptography-hashes-and-macs}
> The core object for this chapter is the reusable structure that organizes collision resistance, MACs, universal hashing. The full chapter should define it, give canonical examples, and separate coordinate, algebraic, analytic, and computational viewpoints when those viewpoints differ.

> [!thm] Hashes And MACs Working Test {#thm:cryptography-hashes-and-macs}
> A problem belongs in this chapter when its hypotheses force the learner to use collision resistance, MACs, universal hashing. The finished chapter should turn that test into a checklist with examples, nonexamples, and source-backed boundary cases.

> [!ex] First Routing Example {#ex:cryptography-hashes-and-macs}
> Problem: Decide whether a sample task is really about hashes and macs.
> Setup: Compare the task against the targets collision resistance, MACs, universal hashing.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. If a target is missing, route to the prerequisite or continuation chapter instead.
> Answer: The task belongs here exactly when the chapter targets are load-bearing, not merely decorative.
> Check: This is a planning example; a replacement-quality chapter must replace it with domain-specific computations and proofs.

## Planned Worked Examples

1. A concrete computation that uses collision resistance.
2. A proof example that uses MACs.
3. A boundary example showing when hashes and macs should hand off to another book.

## Planned Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.

## Source Notes

- Primary index: `docs/cryptography-source-notes.md`.
- Source cache family: `sources/cryptography/`.
- Stub status: planned scaffold; not a replacement-quality chapter.
