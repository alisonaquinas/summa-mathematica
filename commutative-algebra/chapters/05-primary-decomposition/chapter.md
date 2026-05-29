---
title: Primary Decomposition
status: drafted
sources:
  - commutative-algebra-source-notes section-primary-decomposition
kg_deps: []
exports:
  - def:commutative-algebra-primary-decomposition
  - thm:commutative-algebra-primary-decomposition
---

<!-- markdownlint-disable MD028 -->

## Question

How does primary decomposition separate an ideal into pieces supported at prime ideals, including hidden embedded pieces?

## Learning Targets

- Use primary ideals in a proof or computation, not just as vocabulary.
- Use associated primes in a proof or computation, not just as vocabulary.
- Use embedded components in a proof or computation, not just as vocabulary.
- Work one concrete example from setup to verification.
- Identify a failure mode that blocks a tempting but false shortcut.

## Prerequisites

This chapter assumes the abstract-algebra prerequisites listed in `book.json`:
rings, ideals, quotients, homomorphisms, and basic polynomial examples. The
source IDs in the frontmatter mark topic boundaries. The prose below is
clean-room teaching text and does not copy restricted source prose.

## Opening Problem

The ideal $(x^2,xy)$ has radical $(x)$, but it still remembers an extra condition at the origin. Primary decomposition keeps that hidden algebraic thickness visible.

## Core Definitions

> [!def] Primary Decomposition Core Object {#def:commutative-algebra-primary-decomposition}
> $Q$ is $\mathfrak p$-primary when $\sqrt Q=\mathfrak p$ and zero divisors in $R/Q$ are nilpotent.
> A primary decomposition writes an ideal as an intersection of primary ideals.
> Associated primes occur as annihilators of elements of $R/I$.
> An embedded prime is associated but not minimal over the ideal.

## Working Test

> [!thm] Primary Decomposition Working Test {#thm:commutative-algebra-primary-decomposition}
> Find minimal primes from the radical, then look for annihilators that reveal embedded components.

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

> [!example] Primary Decomposition Worked Route {#ex:commutative-algebra-primary-decomposition}
> **Problem.** Decompose $I=(x^2,xy)$ in $k[x,y]$.
> **Setup.** Compare $I$ with $(x)$ and $(x^2,y)$.
> **Steps.**
> 1. Both $(x)$ and $(x^2,y)$ contain $I$.
> 2. An element in their intersection is divisible by $x$ and has the form $x(ax+by)$.
> 3. That form lies in $(x^2,xy)$.
> 4. The components are $(x)$ and the $(x,y)$-primary ideal $(x^2,y)$.
>
> **Answer.** $(x^2,xy)=(x)\cap(x^2,y)$. The embedded prime is $(x,y)$.
> **Check.** Taking radicals hides the embedded component, so radical data alone is insufficient.

## Failure Modes

- Do not replace intersections by products without proof.
- Do not ignore embedded primes when module structure matters.
- Noetherian hypotheses matter for general existence statements.

## Exercises

1. Show that $(x^n)$ is $(x)$-primary in $k[x]$.
2. Decompose $(xy)$ in $k[x,y]$.
3. Which prime is embedded in $(x^2,xy)$?

## Solutions

1. The quotient has nilpotent class of $x$, and zero divisors are divisible by $x$.
2. It is $(x)\cap(y)$.
3. The prime $(x,y)$.

## Chapter Synthesis

The chapter should leave the learner with a routing habit: identify the
load-bearing object, run a small exact test, and keep a nonexample nearby. If a
computation changes after localization, completion, or passage to `Spec`, that
change is information rather than noise.
