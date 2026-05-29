---
title: Affine Varieties
status: drafted
sources:
  - algebraic-geometry-source-notes section-affine-varieties
kg_deps: []
exports:
  - def:algebraic-geometry-affine-varieties
  - thm:algebraic-geometry-affine-varieties
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do polynomial equations become geometric objects without losing the algebra that controls them?

## Objections

One objection says an affine variety is only a solution set, so ordinary equation solving should be enough.

Another objection says the coordinate ring is only notation for the same equations.

## On The Contrary

Affine geometry works because the set of common zeros and the quotient ring remember different but linked information. The bridge is strongest over an algebraically closed field.

## Main Answer

> [!def] Affine Varieties Core Object {#def:algebraic-geometry-affine-varieties}
> This chapter studies zero sets, coordinate rings, Nullstellensatz. The objects are chosen so equations, functions, local data, and route choices remain visible in the same proof.
> An affine algebraic set is a common zero set `V(I)` in affine space.
> An affine variety in this chapter means an irreducible affine algebraic set; reducible algebraic sets are treated by components.
> The coordinate ring `k[X]` is the ring of regular polynomial functions on `X`.
> The vanishing ideal `I(X)` reverses inclusion: larger sets have smaller vanishing ideals.

> [!thm] Affine Varieties Working Test {#thm:algebraic-geometry-affine-varieties}
> A classical affine calculation is complete when it names the field, writes the ideal or zero set, passes through `I(X)` or `k[X]`, and checks radicality or irreducibility when using a dictionary statement.
> [!proof]
> The listed hypotheses are exactly the data used by the chapter methods. If one is missing, the conclusion either weakens or routes to another chapter.

### Core Route

Fix an algebraically closed field `k` unless a warning says otherwise. For an ideal `I subset k[x_1,...,x_n]`, the affine zero set is `V(I)={a in A^n_k : f(a)=0 for every f in I}`. For a subset `X subset A^n_k`, the ideal of functions vanishing on `X` is `I(X)={f : f(a)=0 for every a in X}`.
The coordinate ring of an affine algebraic set `X=V(I)` is `k[X]=k[x_1,...,x_n]/I(X)`. It is not just a shorter way to write equations. Its elements are polynomial functions on `X`, with two polynomials identified when they agree at every point of `X`.
Hilbert Nullstellensatz supplies the main correction: over algebraically closed `k`, `I(V(I))=sqrt(I)`. Thus radical ideals, not arbitrary ideals, are the ideals that exactly encode affine algebraic sets. If `I` is not radical, its nilpotent information is invisible to the classical point set.
Route choice: use affine varieties when equations live in one polynomial ring and the problem asks for zeros, functions, maps, or ideal containment. Route to schemes when nilpotents, non-algebraically closed fields, or prime ideals matter as objects rather than side conditions.

### Proof And Computation Pattern

1. To prove `X subset Y`, show `I(Y) subset I(X)` or check every generator of `I(Y)` vanishes on `X`.
2. To prove two affine algebraic sets are equal, prove mutual inclusion or prove their vanishing ideals agree.
3. To compute functions on `X`, quotient the polynomial ring by `I(X)`, not by a nonradical presentation unless scheme structure is intended.
4. To test irreducibility, check whether `I(X)` is prime.

### Worked Examples

> [!example] Compute the coordinate ring of the affine parabola `X=V(y-x^2) subset A^2_k`. {#ex:ag-affine-parabola-ring}
> **Problem.** Compute the coordinate ring of the affine parabola `X=V(y-x^2) subset A^2_k`.
> **Setup.** Work over algebraically closed `k`; the ideal is already prime.
> **Steps.**
> 1. Start with `k[x,y]/(y-x^2)`.
> 2. Use the relation `y=x^2` to eliminate `y`.
> 3. The map `k[t] -> k[x,y]/(y-x^2)` with `t -> x` is an isomorphism.
> **Answer.** `k[X] congruent k[t]`; the parabola has the same coordinate ring as affine line.
> **Check.** The result is about regular functions, not Euclidean shape.

> [!example] Describe `V(xy) subset A^2_k` and its coordinate ring. {#ex:ag-affine-two-lines}
> **Problem.** Describe `V(xy) subset A^2_k` and its coordinate ring.
> **Setup.** `xy=0` means at least one factor vanishes.
> **Steps.**
> 1. The zero set is `V(x) union V(y)`.
> 2. The coordinate ring is `k[x,y]/(xy)`.
> 3. The ideal `(xy)` is radical but not prime.
> **Answer.** `V(xy)` is the union of two coordinate axes and is reducible.
> **Check.** Radical captures the point set; nonprime captures reducibility.

> [!example] Compare `V(x)` and `V(x^2)` in `A^1_k`. {#ex:ag-affine-nilpotent-warning}
> **Problem.** Compare `V(x)` and `V(x^2)` in `A^1_k`.
> **Setup.** Classical affine zero sets see common zeros, not nilpotent thickness.
> **Steps.**
> 1. Both ideals vanish exactly at `0`.
> 2. `sqrt((x^2))=(x)`.
> 3. Their classical coordinate ring is `k[x]/(x)` if we use `I(V(x^2))`.
> **Answer.** As classical algebraic sets they are the same point; as schemes they differ.
> **Check.** This is the handoff from varieties to schemes.

## Common Failure Modes

- Using `k[x]/(x^2)` as a classical coordinate ring for the reduced point.
- Applying Nullstellensatz over a field not known to be algebraically closed.
- Forgetting inclusion reversal between sets and ideals.
- Calling `V(xy)` irreducible because it is cut out by one equation.

## Practice Directions

- For `X=V(x-y) subset A^2_k`, compute `k[X]`.
- Find `I({(0,0)})` in `A^2_k`.
- Prove `V(I) subset V(J)` iff `sqrt(J) subset sqrt(I)` over algebraically closed `k`.
- Give two different ideals with the same affine zero set.
- Explain why nilpotent thickness routes from affine varieties to schemes.

## Replies

To the first objection: the chapter language is needed when the named data changes valid arguments, not when it is decorative.

To the second objection: the concrete calculation remains central, but the route records which hypotheses make it legitimate.

## Source Notes

- Primary index: `docs/algebraic-geometry-source-notes.md`.
- Source cache family: `sources/algebraic-geometry/`.
- Rights posture: clean-room synthesis only; no restricted source prose copied.
