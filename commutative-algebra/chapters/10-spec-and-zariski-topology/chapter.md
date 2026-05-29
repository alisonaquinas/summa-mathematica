---
title: Spec And Zariski Topology
status: drafted
sources:
  - commutative-algebra-source-notes section-spec-and-zariski-topology
kg_deps: []
exports:
  - def:commutative-algebra-spec-and-zariski-topology
  - thm:commutative-algebra-spec-and-zariski-topology
---

<!-- markdownlint-disable MD028 -->

## Question

How does $\operatorname{Spec}R$ turn prime ideals into a space, and why do closed sets reverse containment?

## Learning Targets

- Use Spec R in a proof or computation, not just as vocabulary.
- Use closed sets in a proof or computation, not just as vocabulary.
- Use structure-sheaf preview in a proof or computation, not just as vocabulary.
- Work one concrete example from setup to verification.
- Identify a failure mode that blocks a tempting but false shortcut.

## Prerequisites

This chapter assumes the abstract-algebra prerequisites listed in `book.json`:
rings, ideals, quotients, homomorphisms, and basic polynomial examples. The
source IDs in the frontmatter mark topic boundaries. The prose below is
clean-room teaching text and does not copy restricted source prose.

## Opening Problem

In $k[x]$, the prime $(0)$ is the generic point of the line. Spec contains more than maximal ideals because irreducible pieces also have generic primes.

## Core Definitions

> [!def] Spec And Zariski Topology Core Object {#def:commutative-algebra-spec-and-zariski-topology}
> $\operatorname{Spec}R$ is the set of prime ideals of $R$.
> $V(I)$ is the set of primes containing $I$.
> $D(f)$ is the set of primes not containing $f$.
> The structure sheaf preview assigns local rings so functions can be checked locally.

## Working Test

> [!thm] Spec And Zariski Topology Working Test {#thm:commutative-algebra-spec-and-zariski-topology}
> Translate geometry into containment: if $I\subseteq J$, then $V(J)\subseteq V(I)$.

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

> [!example] Spec And Zariski Topology Worked Route {#ex:commutative-algebra-spec-and-zariski-topology}
> **Problem.** Describe $V(xy)$ in $\operatorname{Spec}k[x,y]$.
> **Setup.** A prime containing $xy$ contains $x$ or $y$.
> **Steps.**
> 1. Let $\mathfrak p$ be prime and suppose $xy\in\mathfrak p$.
> 2. Primality gives $x\in\mathfrak p$ or $y\in\mathfrak p$.
> 3. So $V(xy)\subseteq V(x)\cup V(y)$.
> 4. The reverse containment follows from $(xy)\subseteq(x)$ and $(xy)\subseteq(y)$.
>
> **Answer.** $V(xy)=V(x)\cup V(y)$.
> **Check.** For sums, $V(I+J)=V(I)\cap V(J)$, so unions and intersections must not be swapped.

## Failure Modes

- Do not replace Spec by only maximal ideals unless stated.
- Do not forget containment reversal.
- Do not use sheaf language without localization meaning.

## Exercises

1. Compute $D(x)$ in $\operatorname{Spec}k[x]$.
2. Show that $V(IJ)=V(I)\cup V(J)$.
3. Why is $(0)$ in $\operatorname{Spec}k[x]$?

## Solutions

1. It is the set of primes not containing $x$.
2. A prime containing $IJ$ contains $I$ or $J$.
3. Because $k[x]$ is a domain.

## Chapter Synthesis

The chapter should leave the learner with a routing habit: identify the
load-bearing object, run a small exact test, and keep a nonexample nearby. If a
computation changes after localization, completion, or passage to `Spec`, that
change is information rather than noise.
