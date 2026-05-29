---
title: Curves And Riemann Roch
status: drafted
sources:
  - algebraic-geometry-source-notes section-curves-and-riemann-roch
kg_deps: []
exports:
  - def:algebraic-geometry-curves-and-riemann-roch
  - thm:algebraic-geometry-curves-and-riemann-roch
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a divisor on a smooth projective curve control meromorphic functions and differentials?

## Objections

One objection says curves should be studied by plane equations alone.

Another objection says Riemann-Roch is only a dimension formula to memorize.

## On The Contrary

Smooth projective curves turn divisors into finite-dimensional spaces of functions, and Riemann-Roch balances functions against differentials.

## Main Answer

> [!def] Curves And Riemann Roch Core Object {#def:algebraic-geometry-curves-and-riemann-roch}
> This chapter studies smooth curves, canonical divisor, Riemann-Roch. The objects are chosen so equations, functions, local data, and route choices remain visible in the same proof.
> Smooth curves are one-dimensional smooth projective varieties in this chapter.
> `L(D)` is the space of rational functions with poles bounded by `D`.
> A canonical divisor is the divisor of a nonzero rational differential.
> Riemann-Roch relates `L(D)` and `L(K-D)` by degree and genus.

> [!thm] Curves And Riemann Roch Working Test {#thm:algebraic-geometry-curves-and-riemann-roch}
> A curve computation is complete when it states smooth/projective hypotheses, computes degree, identifies `K` or genus, applies Riemann-Roch with `K-D`, and interprets the resulting dimension.
> [!proof]
> The listed hypotheses are exactly the data used by the chapter methods. If one is missing, the conclusion either weakens or routes to another chapter.

### Core Route

A smooth projective curve over `k` is a one-dimensional smooth projective variety. Smoothness gives well-behaved local parameters; projectivity gives compactness-like finiteness.
For a divisor `D`, the vector space `L(D)=H^0(C,O(D))` consists of rational functions `f` with `div(f)+D >= 0`, plus zero. It allows poles only where `D` permits them and only to the allowed order.
The canonical divisor `K` records rational differentials. Its degree is `2g-2`, where `g` is the genus of the smooth projective curve.
Riemann-Roch says `ell(D)-ell(K-D)=deg(D)+1-g`. It is not only a formula: it tells when divisors force enough functions to build maps to projective space.

### Proof And Computation Pattern

1. Translate pole conditions into divisor inequalities.
2. Use degree to predict vanishing of `L(E)` when `deg(E)<0`.
3. Apply Riemann-Roch to trade an unknown `ell(D)` for `ell(K-D)`.
4. Check special divisors separately when `K-D` has nonnegative degree.

### Worked Examples

> [!example] Compute `ell(n[infty])` on `P^1` for `n>=0`. {#ex:ag-rr-p1-d-point}
> **Problem.** Compute `ell(n[infty])` on `P^1` for `n>=0`.
> **Setup.** Functions with pole of order at most `n` at infinity are polynomials of degree at most `n`.
> **Steps.**
> 1. Basis is `1,t,...,t^n`.
> 2. There are `n+1` basis elements.
> 3. Genus of `P^1` is `0`, agreeing with Riemann-Roch.
> **Answer.** `ell(n[infty])=n+1`.
> **Check.** The divisor controls allowed pole order.

> [!example] Find the degree of a canonical divisor on `P^1`. {#ex:ag-canonical-p1}
> **Problem.** Find the degree of a canonical divisor on `P^1`.
> **Setup.** `P^1` has genus `0`.
> **Steps.**
> 1. Use `deg K=2g-2`.
> 2. Substitute `g=0`.
> 3. Get `-2`.
> **Answer.** `deg K=-2`; for example `dt` has divisor `-2[infty]`.
> **Check.** Negative canonical degree explains vanishing of global regular differentials on `P^1`.

> [!example] Use Riemann-Roch when `deg D > 2g-2`. {#ex:ag-rr-large-degree}
> **Problem.** Use Riemann-Roch when `deg D > 2g-2`.
> **Setup.** Then `deg(K-D)<0`.
> **Steps.**
> 1. A divisor of negative degree has no nonzero global sections.
> 2. So `ell(K-D)=0`.
> 3. Riemann-Roch gives `ell(D)=deg D+1-g`.
> **Answer.** Large degree divisors are nonspecial.
> **Check.** The inequality is the route choice.

## Common Failure Modes

- Applying curve Riemann-Roch to nonprojective or singular curves without correction.
- Forgetting the `ell(K-D)` term.
- Assuming degree alone determines `ell(D)` for special divisors.
- Confusing rational functions with regular functions.

## Practice Directions

- Compute `ell(2[infty])` on `P^1`.
- What inequality defines membership in `L(D)`?
- If `g=2` and `deg D=5`, compute `ell(D)` assuming `deg D>2g-2`.
- Why does projectivity matter for Riemann-Roch?
- Explain how this chapter depends on sheaf cohomology.

## Replies

To the first objection: the chapter language is needed when the named data changes valid arguments, not when it is decorative.

To the second objection: the concrete calculation remains central, but the route records which hypotheses make it legitimate.

## Source Notes

- Primary index: `docs/algebraic-geometry-source-notes.md`.
- Source cache family: `sources/algebraic-geometry/`.
- Rights posture: clean-room synthesis only; no restricted source prose copied.
