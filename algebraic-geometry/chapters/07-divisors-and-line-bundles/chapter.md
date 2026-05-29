---
title: Divisors And Line Bundles
status: drafted
sources:
  - algebraic-geometry-source-notes section-divisors-and-line-bundles
kg_deps: []
exports:
  - def:algebraic-geometry-divisors-and-line-bundles
  - thm:algebraic-geometry-divisors-and-line-bundles
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do codimension-one subvarieties, local equations, and line bundles encode the same geometric bookkeeping in good cases?

## Objections

One objection says a divisor is just a formal sum of hypersurfaces.

Another objection says line bundles are too abstract for concrete zeros and poles.

## On The Contrary

Divisors count zeros and poles in codimension one; line bundles package the same local transition data when hypotheses allow.

## Main Answer

> [!def] Divisors And Line Bundles Core Object {#def:algebraic-geometry-divisors-and-line-bundles}
> This chapter studies Weil divisors, Cartier divisors, Picard group. The objects are chosen so equations, functions, local data, and route choices remain visible in the same proof.
> Weil divisors are formal sums of codimension-one subvarieties.
> Cartier divisors are locally principal rational data.
> Principal divisors come from a rational function.
> `Pic(X)` records line bundles up to isomorphism.

> [!thm] Divisors And Line Bundles Working Test {#thm:algebraic-geometry-divisors-and-line-bundles}
> A divisor problem is complete when it states the ambient hypotheses, identifies codimension-one pieces or local equations, separates Weil from Cartier data, and names the equivalence relation used.
> [!proof]
> The listed hypotheses are exactly the data used by the chapter methods. If one is missing, the conclusion either weakens or routes to another chapter.

### Core Route

On a normal integral scheme, a Weil divisor is a finite formal integer sum of codimension-one integral closed subschemes. Positive coefficients mark zeros; negative coefficients mark poles.
A Cartier divisor is given locally by nonzero rational functions, modulo multiplication by units. It is therefore a divisor with local equations, not merely a formal cycle.
Every Cartier divisor determines an invertible sheaf, written `O_X(D)`. Principal divisors come from one global rational function and become trivial in divisor class calculations.
The Picard group `Pic(X)` is the group of isomorphism classes of line bundles under tensor product. Cartier divisor classes often map into or identify with `Pic(X)`, depending on regularity and normality hypotheses.

### Proof And Computation Pattern

1. For a rational function on a curve, compute orders of zero and pole at closed points.
2. For Cartier data, check local equations agree by units on overlaps.
3. For Picard questions, translate divisors into `O(D)` only under valid hypotheses.
4. For boundary cases, ask whether non-Cartier Weil divisors can occur.

### Worked Examples

> [!example] Compute the divisor of `t` on `P^1_k`. {#ex:ag-divisor-rational-function-p1}
> **Problem.** Compute the divisor of `t` on `P^1_k`.
> **Setup.** Use affine coordinate `t` and point at infinity `infty`.
> **Steps.**
> 1. `t` has one zero at `0`.
> 2. `t` has one pole at `infty`.
> 3. No other zeros or poles occur.
> **Answer.** `div(t)=[0]-[infty]`.
> **Check.** Principal divisors have degree zero on smooth projective curves.

> [!example] Describe the Cartier divisor `V(x)` on `A^2_k`. {#ex:ag-cartier-local-equation}
> **Problem.** Describe the Cartier divisor `V(x)` on `A^2_k`.
> **Setup.** `x` is a global regular function and nonzerodivisor on the domain `k[x,y]`.
> **Steps.**
> 1. Use one affine chart.
> 2. The local equation is `x`.
> 3. The associated support is the `y`-axis.
> **Answer.** `V(x)` is an effective Cartier divisor on `A^2_k`.
> **Check.** The local equation matters, not just the underlying set.

> [!example] What is the expected Picard group of `A^1_k`? {#ex:ag-pic-affine-line}
> **Problem.** What is the expected Picard group of `A^1_k`?
> **Setup.** `A^1_k=Spec k[t]`, and `k[t]` is a principal ideal domain.
> **Steps.**
> 1. Line bundles on affine schemes correspond to projective rank-one modules.
> 2. Over `k[t]`, such modules are free.
> 3. The tensor group has one class.
> **Answer.** `Pic(A^1_k)=0`.
> **Check.** This contrasts with projective curves, where Picard groups are rich.

## Common Failure Modes

- Using Weil and Cartier interchangeably without hypotheses.
- Forgetting negative coefficients for poles.
- Ignoring units in Cartier overlap data.
- Assuming every line bundle is globally trivial because it is locally trivial.

## Practice Directions

- Compute `div(1/t)` on `P^1_k`.
- What data defines a Weil divisor?
- Why does a Cartier divisor need local equations?
- Show principal divisors on a smooth projective curve have degree zero in the example of `t` on `P^1`.
- When should a divisor question route to sheaf cohomology?

## Replies

To the first objection: the chapter language is needed when the named data changes valid arguments, not when it is decorative.

To the second objection: the concrete calculation remains central, but the route records which hypotheses make it legitimate.

## Source Notes

- Primary index: `docs/algebraic-geometry-source-notes.md`.
- Source cache family: `sources/algebraic-geometry/`.
- Rights posture: clean-room synthesis only; no restricted source prose copied.
