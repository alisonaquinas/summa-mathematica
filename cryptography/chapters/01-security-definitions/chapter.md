---
title: Security Definitions
status: planned
sources:
  - cryptography-source-notes section-security-definitions
kg_deps: []
exports:
  - def:cryptography-security-definitions
  - thm:cryptography-security-definitions
---

<!-- markdownlint-disable MD028 -->

## Question

What a first-pass reader must know about security definitions before using it as part of Cryptography.

## Learning Targets

- Explain threat models in the chapter's notation.
- Explain games in the chapter's notation.
- Explain reductions in the chapter's notation.
- Route a problem involving security definitions to the right prerequisite and continuation material.

## Prerequisites

This planned chapter assumes the prerequisites listed in `book.json` and only uses source-index evidence recorded in `docs/cryptography-source-notes.md` and `sources/cryptography/`.

## Stub Teaching Spine

> [!def] Security Definitions Core Object {#def:cryptography-security-definitions}
> The core object for this chapter is the reusable structure that organizes threat models, games, reductions. The full chapter should define it, give canonical examples, and separate coordinate, algebraic, analytic, and computational viewpoints when those viewpoints differ.

> [!thm] Security Definitions Working Test {#thm:cryptography-security-definitions}
> A problem belongs in this chapter when its hypotheses force the learner to use threat models, games, reductions. The finished chapter should turn that test into a checklist with examples, nonexamples, and source-backed boundary cases.

> [!ex] First Routing Example {#ex:cryptography-security-definitions}
> Problem: Decide whether a sample task is really about security definitions.
> Setup: Compare the task against the targets threat models, games, reductions.
> Steps:
> 1. Identify the mathematical objects named in the task.
> 2. Match each object to a definition or theorem lane in this chapter.
> 3. If a target is missing, route to the prerequisite or continuation chapter instead.
> Answer: The task belongs here exactly when the chapter targets are load-bearing, not merely decorative.
> Check: This is a planning example; a replacement-quality chapter must replace it with domain-specific computations and proofs.

## Planned Worked Examples

1. A concrete computation that uses threat models.
2. A proof example that uses games.
3. A boundary example showing when security definitions should hand off to another book.

## Planned Exercises

1. State the main definition of this chapter in a minimal example.
2. Prove a basic closure, invariance, optimality, or convergence claim from the chapter target list.
3. Diagnose a problem whose surface vocabulary suggests this chapter but whose load-bearing concept belongs elsewhere.

## Source Notes

- Primary index: `docs/cryptography-source-notes.md`.
- Source cache family: `sources/cryptography/`.
- Stub status: planned scaffold; not a replacement-quality chapter.
