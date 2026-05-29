---
title: Completions
status: drafted
sources:
  - commutative-algebra-source-notes section-completions
kg_deps: []
exports:
  - def:commutative-algebra-completions
  - thm:commutative-algebra-completions
---

<!-- markdownlint-disable MD028 -->

## Question

How does completion replace a ring by compatible approximations modulo higher powers of an ideal?

## Learning Targets

- Use adic topology in a proof or computation, not just as vocabulary.
- Use completion in a proof or computation, not just as vocabulary.
- Use Hensel orientation in a proof or computation, not just as vocabulary.
- Work one concrete example from setup to verification.
- Identify a failure mode that blocks a tempting but false shortcut.

## Prerequisites

This chapter assumes the abstract-algebra prerequisites listed in `book.json`:
rings, ideals, quotients, homomorphisms, and basic polynomial examples. The
source IDs in the frontmatter mark topic boundaries. The prose below is
clean-room teaching text and does not copy restricted source prose.

## Opening Problem

The $p$-adic integers remember all congruences modulo $p^n$ at once. Completion is an inverse limit, not a single quotient.

## Core Definitions

> [!def] Completions Core Object {#def:commutative-algebra-completions}
> The $I$-adic topology uses powers $I^n$ as neighborhoods of $0$.
> The $I$-adic completion is $\widehat R=\varprojlim R/I^n$.
> A compatible system of residues modulo $I^n$ is one element of the completion.
> Hensel-style lifting uses completeness plus a nondegenerate derivative condition.

## Working Test

> [!thm] Completions Working Test {#thm:commutative-algebra-completions}
> Work modulo $I^n$ and check compatibility under reduction maps.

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

> [!example] Completions Worked Route {#ex:commutative-algebra-completions}
> **Problem.** Identify the $(x)$-adic completion of $k[x]$.
> **Setup.** The quotients are $k[x]/(x^n)$.
> **Steps.**
> 1. An element of the inverse limit is a compatible sequence of truncations.
> 2. Compatibility fixes the coefficients degree by degree.
> 3. The data is a sequence $a_0,a_1,a_2,\ldots$.
> 4. That sequence forms a formal power series.
>
> **Answer.** The completion is $k\llbracket x\rrbracket$.
> **Check.** The infinite series $1+x+x^2+\cdots$ is a valid formal limit but not a polynomial.

## Failure Modes

- Completion is not localization.
- The map $R\to\widehat R$ need not be injective without separatedness.
- Hensel lifting needs its derivative or coprimality hypothesis.

## Exercises

1. Describe the $p$-adic completion of $\mathbb Z$.
2. Compute $k\llbracket x\rrbracket/(x^3)$.
3. How does completion differ from localization?

## Solutions

1. It is $\mathbb Z_p=\varprojlim\mathbb Z/p^n\mathbb Z$.
2. It is $k[x]/(x^3)$.
3. Completion adds compatible limits; localization adds inverses.

## Chapter Synthesis

The chapter should leave the learner with a routing habit: identify the
load-bearing object, run a small exact test, and keep a nonexample nearby. If a
computation changes after localization, completion, or passage to `Spec`, that
change is information rather than noise.
