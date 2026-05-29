---
title: Noetherian And Artinian Rings
status: drafted
sources:
  - commutative-algebra-source-notes section-noetherian-and-artinian-rings
kg_deps: []
exports:
  - def:commutative-algebra-noetherian-and-artinian-rings
  - thm:commutative-algebra-noetherian-and-artinian-rings
---

<!-- markdownlint-disable MD028 -->

## Question

How do chain conditions make infinite algebra finite enough for proofs and algorithms?

## Learning Targets

- Use chain conditions in a proof or computation, not just as vocabulary.
- Use Hilbert basis theorem in a proof or computation, not just as vocabulary.
- Use length in a proof or computation, not just as vocabulary.
- Work one concrete example from setup to verification.
- Identify a failure mode that blocks a tempting but false shortcut.

## Prerequisites

This chapter assumes the abstract-algebra prerequisites listed in `book.json`:
rings, ideals, quotients, homomorphisms, and basic polynomial examples. The
source IDs in the frontmatter mark topic boundaries. The prose below is
clean-room teaching text and does not copy restricted source prose.

## Opening Problem

$k[x_1,\ldots,x_n]$ has infinitely many elements but is Noetherian: every ideal is finitely generated. That is the finiteness behind many termination arguments.

## Core Definitions

> [!def] Noetherian And Artinian Rings Core Object {#def:commutative-algebra-noetherian-and-artinian-rings}
> Noetherian means every ascending chain of ideals or submodules stabilizes.
> Artinian means every descending chain stabilizes.
> Hilbert basis theorem says $R[x]$ is Noetherian when $R$ is Noetherian.
> Finite length means a finite composition series exists.

## Working Test

> [!thm] Noetherian And Artinian Rings Working Test {#thm:commutative-algebra-noetherian-and-artinian-rings}
> Convert nontermination into a strict chain and use the relevant chain condition to force it to stop.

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

> [!example] Noetherian And Artinian Rings Worked Route {#ex:commutative-algebra-noetherian-and-artinian-rings}
> **Problem.** Show that $k[x,y]/(x^2,y^3)$ is Artinian and compute its $k$-dimension.
> **Setup.** All monomials containing $x^2$ or $y^3$ vanish.
> **Steps.**
> 1. The surviving monomials are $1,y,y^2,x,xy,xy^2$.
> 2. They span the quotient over $k$.
> 3. No listed monomial lies in $(x^2,y^3)$.
> 4. A finite-dimensional $k$-algebra is Artinian.
>
> **Answer.** The quotient is Artinian and has $k$-dimension $6$.
> **Check.** $k[x]$ is not Artinian because $(x)\supset(x^2)\supset(x^3)\supset\cdots$ never stabilizes.

## Failure Modes

- Noetherian does not mean finite as a set.
- Polynomial rings over fields are Noetherian but usually not Artinian.
- Hilbert basis theorem needs a Noetherian base.

## Exercises

1. Show that $k[x]$ is not Artinian.
2. Why is $k[x_1,\ldots,x_n]$ Noetherian?
3. Find $\dim_k k[x]/(x^4)$.

## Solutions

1. Use the descending chain of powers of $(x)$.
2. Apply Hilbert basis theorem inductively.
3. The basis is $1,x,x^2,x^3$, so the dimension is $4$.

## Chapter Synthesis

The chapter should leave the learner with a routing habit: identify the
load-bearing object, run a small exact test, and keep a nonexample nearby. If a
computation changes after localization, completion, or passage to `Spec`, that
change is information rather than noise.
