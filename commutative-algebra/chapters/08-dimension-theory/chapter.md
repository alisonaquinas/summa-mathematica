---
title: Dimension Theory
status: drafted
sources:
  - commutative-algebra-source-notes section-dimension-theory
kg_deps: []
exports:
  - def:commutative-algebra-dimension-theory
  - thm:commutative-algebra-dimension-theory
---

<!-- markdownlint-disable MD028 -->

## Question

How does commutative algebra measure dimension through chains of prime ideals and growth of graded pieces?

## Learning Targets

- Use Krull dimension in a proof or computation, not just as vocabulary.
- Use height in a proof or computation, not just as vocabulary.
- Use Hilbert polynomial in a proof or computation, not just as vocabulary.
- Work one concrete example from setup to verification.
- Identify a failure mode that blocks a tempting but false shortcut.

## Prerequisites

This chapter assumes the abstract-algebra prerequisites listed in `book.json`:
rings, ideals, quotients, homomorphisms, and basic polynomial examples. The
source IDs in the frontmatter mark topic boundaries. The prose below is
clean-room teaching text and does not copy restricted source prose.

## Opening Problem

The chain $(0)\subset(x)\subset(x,y)$ in $k[x,y]$ has length $2$, matching the dimension of the affine plane.

## Core Definitions

> [!def] Dimension Theory Core Object {#def:commutative-algebra-dimension-theory}
> Krull dimension is the supremum of lengths of strict chains of prime ideals.
> The height of $\mathfrak p$ is the supremum of lengths of prime chains ending at $\mathfrak p$.
> A Hilbert function counts graded pieces and eventually agrees with a Hilbert polynomial in standard Noetherian settings.
> Height often measures codimension, but naive equation counting can fail.

## Working Test

> [!thm] Dimension Theory Working Test {#thm:commutative-algebra-dimension-theory}
> Build prime chains for lower bounds; use quotient presentations, height, or known structure for upper bounds.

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

> [!example] Dimension Theory Worked Route {#ex:commutative-algebra-dimension-theory}
> **Problem.** Compute $\dim k[x,y]/(xy)$.
> **Setup.** The quotient is the union of two coordinate axes.
> **Steps.**
> 1. The minimal primes over $(xy)$ are $(x)$ and $(y)$.
> 2. The quotient by $(x)$ is $k[y]$, which has dimension $1$.
> 3. Similarly, the quotient by $(y)$ has dimension $1$.
> 4. A chain $(x)/(xy)\subset(x,y)/(xy)$ has length $1$.
>
> **Answer.** $\dim k[x,y]/(xy)=1$.
> **Check.** The ring has two components, but each component is a curve.

## Failure Modes

- Do not blindly compute variables minus equations.
- Height and quotient dimension are different measurements.
- A Hilbert polynomial is eventual data; early values can mislead.

## Exercises

1. Give a prime chain of length $2$ in $k[x,y]$.
2. Compute $\dim k[x,y]/(x,y)$.
3. What is the height of $(x,y)$ in $k[x,y]$?

## Solutions

1. Use $(0)\subset(x)\subset(x,y)$.
2. The quotient is $k$, so the dimension is $0$.
3. It is $2$.

## Chapter Synthesis

The chapter should leave the learner with a routing habit: identify the
load-bearing object, run a small exact test, and keep a nonexample nearby. If a
computation changes after localization, completion, or passage to `Spec`, that
change is information rather than noise.
