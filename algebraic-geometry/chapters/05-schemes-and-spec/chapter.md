---
title: Schemes And Spec
status: drafted
sources:
  - algebraic-geometry-source-notes section-schemes-and-spec
kg_deps: []
exports:
  - def:algebraic-geometry-schemes-and-spec
  - thm:algebraic-geometry-schemes-and-spec
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Why replace point sets of solutions by spectra of rings with sheaves of local functions?

## Objections

One objection says schemes add prime ideals where ordinary points would do.

Another objection says the structure sheaf is technical overhead.

## On The Contrary

Schemes keep nilpotents, arithmetic points, generic points, and local functions in one object.

## Main Answer

> [!def] Schemes And Spec Core Object {#def:algebraic-geometry-schemes-and-spec}
> This chapter studies prime spectrum, structure sheaf, locally ringed spaces. The objects are chosen so equations, functions, local data, and route choices remain visible in the same proof.
> `Spec A` is the prime spectrum with Zariski topology.
> `D(f)` is the basic open where `f` is invertible.
> The structure sheaf records local rings of functions.
> A scheme is glued from affine schemes as a locally ringed space.

> [!thm] Schemes And Spec Working Test {#thm:algebraic-geometry-schemes-and-spec}
> A scheme argument is complete when it identifies affine charts, prime ideals or basic opens, relevant localizations, and the stalk/local-ring condition used by the proof.
> [!proof]
> The listed hypotheses are exactly the data used by the chapter methods. If one is missing, the conclusion either weakens or routes to another chapter.

### Core Route

For a commutative ring `A`, `Spec A` is the set of prime ideals of `A` with the Zariski topology. Closed sets have form `V(I)={p in Spec A : I subset p}`. Basic open sets have form `D(f)={p : f notin p}`.
The structure sheaf `O_Spec A` assigns rings of local functions to open sets. On a basic open, `O(D(f))=A_f`. Stalks are local rings: at prime `p`, the stalk is `A_p`.
A scheme is a locally ringed space locally isomorphic to `Spec A`. Locally ringed means every stalk is a local ring and morphisms respect maximal ideals in stalks.
The first mental shift is that points are not only closed points. The generic point of an irreducible affine scheme is the zero prime when the ring is a domain. It specializes to every nonempty closed subset.

### Proof And Computation Pattern

1. Translate topological questions into containments among prime ideals.
2. Use `D(f)` as the standard open chart and replace its ring by `A_f`.
3. Use stalks `A_p` for local questions.
4. Use nilpotents and nonclosed points as evidence that a scheme argument is needed.

### Worked Examples

> [!example] Compute `Spec k` for a field `k`. {#ex:ag-spec-field}
> **Problem.** Compute `Spec k` for a field `k`.
> **Setup.** Prime ideals of a field are limited.
> **Steps.**
> 1. The only ideals are `(0)` and `k`.
> 2. `k` is not prime because prime ideals are proper.
> 3. `(0)` is prime.
> **Answer.** `Spec k` has one point, with local ring `k`.
> **Check.** This is the affine scheme point.

> [!example] Describe `D(2) subset Spec Z`. {#ex:ag-spec-z-basic-open}
> **Problem.** Describe `D(2) subset Spec Z`.
> **Setup.** Primes of `Z` are `(0)` and `(p)` for prime numbers `p`.
> **Steps.**
> 1. A prime belongs to `D(2)` iff it does not contain `2`.
> 2. `(2)` is excluded.
> 3. `(0)` and `(p)` for odd primes remain.
> **Answer.** `D(2)=Spec Z[1/2]`.
> **Check.** Basic opens correspond to localization.

> [!example] Compare `Spec k[epsilon]/(epsilon^2)` with `Spec k`. {#ex:ag-dual-numbers}
> **Problem.** Compare `Spec k[epsilon]/(epsilon^2)` with `Spec k`.
> **Setup.** The ring has nilpotent `epsilon`.
> **Steps.**
> 1. The only prime is `(epsilon)`.
> 2. The topological space has one point.
> 3. The local ring is not reduced because `epsilon^2=0`.
> **Answer.** The scheme is a nonreduced thickened point.
> **Check.** Classical varieties would lose this nilpotent information.

## Common Failure Modes

- Treating only maximal ideals as points.
- Using `A/(f)` when the open set `D(f)` requires localization `A_f`.
- Ignoring nilpotents because they do not change closed points.
- Calling a locally ringed space a scheme without affine-local models.

## Practice Directions

- List the points of `Spec k[x]` when `k` is algebraically closed.
- What ring is attached to `D(x)` in `Spec k[x]`?
- Why is `(0)` a point of `Spec k[x]`?
- Find closed points of `Spec Z`.
- Explain why `k[x]/(x^2)` forces scheme language.

## Replies

To the first objection: the chapter language is needed when the named data changes valid arguments, not when it is decorative.

To the second objection: the concrete calculation remains central, but the route records which hypotheses make it legitimate.

## Source Notes

- Primary index: `docs/algebraic-geometry-source-notes.md`.
- Source cache family: `sources/algebraic-geometry/`.
- Rights posture: clean-room synthesis only; no restricted source prose copied.
