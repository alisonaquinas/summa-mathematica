---
title: Homological Preview
status: drafted
sources:
  - commutative-algebra-source-notes section-homological-preview
kg_deps: []
exports:
  - def:commutative-algebra-homological-preview
  - thm:commutative-algebra-homological-preview
---

<!-- markdownlint-disable MD028 -->

## Question

How do free resolutions turn failure of exactness into computable invariants such as Tor and Ext?

## Learning Targets

- Use Tor in a proof or computation, not just as vocabulary.
- Use Ext in a proof or computation, not just as vocabulary.
- Use free resolutions in a proof or computation, not just as vocabulary.
- Work one concrete example from setup to verification.
- Identify a failure mode that blocks a tempting but false shortcut.

## Prerequisites

This chapter assumes the abstract-algebra prerequisites listed in `book.json`:
rings, ideals, quotients, homomorphisms, and basic polynomial examples. The
source IDs in the frontmatter mark topic boundaries. The prose below is
clean-room teaching text and does not copy restricted source prose.

## Opening Problem

Tensor products can destroy injections. Tor records that failure; Ext records a parallel failure for Hom.

## Core Definitions

> [!def] Homological Preview Core Object {#def:commutative-algebra-homological-preview}
> A free resolution is an exact complex of free modules ending in the module of interest.
> $\operatorname{Tor}^R_i(M,N)$ is computed by resolving one input and tensoring.
> $\operatorname{Ext}^i_R(M,N)$ is computed by resolving one input and applying Hom.
> Projective dimension measures how long a projective resolution must be.

## Working Test

> [!thm] Homological Preview Working Test {#thm:commutative-algebra-homological-preview}
> Resolve, apply the functor, then take homology of the resulting complex.

The test is useful only after the hypotheses are visible. A correct solution
must name the object being tested, the allowed map or quotient, and the property
that survives the operation being used.

## Standard Workflow

1. Name the ring, module, ideal, prime, or map under discussion.
2. Replace vague language with the exact target concept for this chapter.
3. Run the smallest quotient, localization, chain, or presentation test that
   exposes the issue.
4. Check a boundary case where the same words would give a false conclusion.
5. Record whether the answer is global, local, completed, or only a preview for
   a later subject.

## Worked Example

> [!example] Homological Preview Worked Route {#ex:commutative-algebra-homological-preview}
> **Problem.** Compute $\operatorname{Tor}^{\mathbb Z}_1(\mathbb Z/n\mathbb Z,A)$.
> **Setup.** Use $0\to\mathbb Z\xrightarrow{\times n}\mathbb Z\to\mathbb Z/n\mathbb Z\to0$.
> **Steps.**
> 1. Tensor the resolution with $A$.
> 2. The first map becomes $A\xrightarrow{\times n}A$.
> 3. The first Tor group is the kernel of that map.
> 4. That kernel is the $n$-torsion subgroup of $A$.
>
> **Answer.** $\operatorname{Tor}^{\mathbb Z}_1(\mathbb Z/n\mathbb Z,A)=\{a\in A:na=0\}$.
> **Check.** For $A=\mathbb Z$ it is zero; for $A=\mathbb Z/n\mathbb Z$ it is all of $A$.

## Failure Modes

- Do not compute Tor from a nonexact sequence.
- Do not lose track of which variable was resolved.
- This is a preview, not a replacement for homological algebra.

## Exercises

1. Write a free resolution of $\mathbb Z/2\mathbb Z$ over $\mathbb Z$.
2. Compute $\operatorname{Tor}^{\mathbb Z}_1(\mathbb Z/2\mathbb Z,\mathbb Z/3\mathbb Z)$.
3. What does nonzero Tor detect?

## Solutions

1. Use multiplication by $2$ on $\mathbb Z$.
2. It is zero.
3. Failure of tensoring to preserve exactness on the left.

## Chapter Synthesis

The chapter should leave the learner with a routing habit: identify the
load-bearing object, run a small exact test, and keep a nonexample nearby. If a
computation changes after localization, completion, or passage to `Spec`, that
change is information rather than noise.
