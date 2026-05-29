---
title: Modules And Exactness
status: drafted
sources:
  - commutative-algebra-source-notes section-modules-and-exactness
kg_deps: []
exports:
  - def:commutative-algebra-modules-and-exactness
  - thm:commutative-algebra-modules-and-exactness
---

<!-- markdownlint-disable MD028 -->

## Question

How do modules make linear algebra depend on a ring, and how does exactness record what a map hits and kills?

## Learning Targets

- Use modules in a proof or computation, not just as vocabulary.
- Use exact sequences in a proof or computation, not just as vocabulary.
- Use snake lemma orientation in a proof or computation, not just as vocabulary.
- Work one concrete example from setup to verification.
- Identify a failure mode that blocks a tempting but false shortcut.

## Prerequisites

This chapter assumes the abstract-algebra prerequisites listed in `book.json`:
rings, ideals, quotients, homomorphisms, and basic polynomial examples. The
source IDs in the frontmatter mark topic boundaries. The prose below is
clean-room teaching text and does not copy restricted source prose.

## Opening Problem

For the map $\mathbb Z \xrightarrow{\times 2} \mathbb Z$, the image is $2\mathbb Z$. Reduction modulo $2$ has exactly the same kernel. Exactness is that equality, checked at the middle term.

## Core Definitions

> [!def] Modules And Exactness Core Object {#def:commutative-algebra-modules-and-exactness}
> An $R$-module is an abelian group with scalar multiplication by $R$.
> A sequence $A\to B\to C$ is exact at $B$ when the image entering $B$ equals the kernel leaving $B$.
> A short exact sequence $0\to A\to B\to C\to 0$ identifies $A$ as a submodule and $C$ as the quotient.
> The snake lemma is a diagram tool for extracting a connecting map from two exact rows.

## Working Test

> [!thm] Modules And Exactness Working Test {#thm:commutative-algebra-modules-and-exactness}
> At each node, compute image and kernel as submodules and compare them exactly.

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

> [!example] Modules And Exactness Worked Route {#ex:commutative-algebra-modules-and-exactness}
> **Problem.** Check exactness of $0\to\mathbb Z\xrightarrow{\times2}\mathbb Z\to\mathbb Z/2\mathbb Z\to0$.
> **Setup.** The last map is reduction modulo $2$.
> **Steps.**
> 1. Multiplication by $2$ is injective.
> 2. Its image is $2\mathbb Z$.
> 3. The kernel of reduction modulo $2$ is also $2\mathbb Z$.
> 4. Reduction modulo $2$ is surjective.
>
> **Answer.** The sequence is short exact.
> **Check.** Replacing $\times2$ by the zero map breaks exactness at the first nonzero term.

## Failure Modes

- Surjectivity at one map does not prove exactness at the previous term.
- A subgroup need not be an $R$-submodule unless it is closed under all scalars.
- Snake-lemma arguments need exact rows and commuting squares.

## Exercises

1. Show that $k[x]/(x)$ is not a free $k[x]$-module.
2. Check exactness of $\mathbb Z\xrightarrow{\times3}\mathbb Z\to\mathbb Z/3\mathbb Z\to0$.
3. What must be checked before using the snake lemma?

## Solutions

1. It has $x$-torsion, while a nonzero free module over $k[x]$ does not.
2. Image and kernel are both $3\mathbb Z$, and the last map is onto.
3. Exact rows and commuting squares.

## Chapter Synthesis

The chapter should leave the learner with a routing habit: identify the
load-bearing object, run a small exact test, and keep a nonexample nearby. If a
computation changes after localization, completion, or passage to `Spec`, that
change is information rather than noise.
