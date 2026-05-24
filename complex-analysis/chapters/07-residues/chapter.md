---
title: Residues
status: tested
sources:
  - complex-analysis-repo-derived §7
kg_deps:
  thm:complex-analysis-residues-test:
    - def:complex-analysis-residues
    - def:complex-analysis-laurent-series
    - def:complex-analysis-isolated-singularity
    - def:complex-analysis-pole-order
    - def:complex-analysis-residue-theorem
exports:
  - def:complex-analysis-residues
  - def:complex-analysis-laurent-series
  - def:complex-analysis-isolated-singularity
  - def:complex-analysis-pole-order
  - def:complex-analysis-residue-theorem
  - thm:complex-analysis-residues-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do isolated singularities reduce contour integrals to local coefficients?

## Objections

One objection says that residues can be handled by pattern matching once formulas are visible. Another says that the domain hypotheses can be repaired after the computation is done.

## On The Contrary

The reliable route is to name the complex object, state the domain, and preserve the invariant that makes the method valid.

## Main Answer

This chapter's load-bearing content is Laurent series, isolated singularities, residues, poles, and the residue theorem. The working rule is to locate singularities, keep only those inside the contour, compute residues, and multiply their sum by `2 pi i` with orientation.

> [!def] Residue {#def:complex-analysis-residues}
> The residue of `f` at an isolated singularity `a` is the coefficient of `(z-a)^(-1)` in the Laurent expansion.

> [!def] Laurent series {#def:complex-analysis-laurent-series}
> A Laurent series permits negative powers and represents a function on an annulus around a singular point.

> [!def] Isolated singularity {#def:complex-analysis-isolated-singularity}
> An isolated singularity is a point where `f` may fail to be holomorphic but is holomorphic on a punctured disk around it.

> [!def] Pole order {#def:complex-analysis-pole-order}
> A pole of order `m` at `a` is a singularity where `(z-a)^m f(z)` becomes holomorphic and nonzero at `a`.

> [!def] Residue theorem {#def:complex-analysis-residue-theorem}
> For a meromorphic function inside and on a positively oriented contour, the integral equals `2 pi i` times the sum of residues inside.

In a Laurent series, every term except `(z-a)^(-1)` integrates to zero around a small circle centered at `a`. That coefficient is exactly what the contour detects.

At a simple pole of `g/h`, with `h(a)=0` and `h'(a) not=0`, the residue is `g(a)/h'(a)`. For higher-order poles, expand or use the derivative formula carefully.

The residue theorem turns a global contour integral into a finite local inventory of singularities inside the contour.

Isolated singularities split into three types. A removable singularity has no negative Laurent powers after extension. A pole has finitely many negative powers, equivalently `(z-a)^m f(z)` becomes holomorphic and nonzero for some `m`. An essential singularity has infinitely many negative powers. The residue is only one coefficient, so classification must happen before computation.

Residue extraction methods:

1. Simple pole: if `f=g/h`, `h(a)=0`, `h'(a) not=0`, then `Res(f,a)=g(a)/h'(a)`.
2. Pole of order `m`: `Res(f,a)=1/(m-1)!` times the `(m-1)`st derivative at `a` of `(z-a)^m f(z)`.
3. Series method: expand the analytic factors and read the coefficient of `(z-a)^(-1)`.
4. Symmetry method for real integrals: close a contour, show the added arc vanishes, then relate the real integral to residues in the chosen half-plane.

Argument principle and Rouche are residue tools with a different output. They count zeros, not integrals. Chapter 11 uses them for meromorphic functions after this chapter has built local singularity computation.

### Worked Example

> [!example] Residues worked check {#ex:residues-worked-check}
> **Problem.** Evaluate `int_{|z|=2} e^z/(z^2+1) dz`.
> **Setup.** The simple poles `i` and `-i` are both inside.
> **Steps.**
> 1. Factor the denominator.
> 2. Compute residues `e^i/(2i)` and `e^{-i}/(-2i)`.
> 3. Sum the residues to get `sin(1)`.
> 4. Multiply by `2 pi i`.
> **Answer.** The integral is `2 pi i sin(1)`.
> **Check.** Both poles are inside and no pole lies on the contour.

> [!example] Real integral by residues {#ex:residues-real-integral}
> **Problem.** Evaluate `int_{-infty}^{infty} dx/(x^2+1)`.
> **Setup.** Close the contour in the upper half-plane for `1/(z^2+1)`.
> **Steps.**
> 1. The upper half-plane pole is `z=i`.
> 2. Its residue is `1/(2i)`.
> 3. The large semicircle contribution tends to `0` by the ML estimate.
> 4. The closed contour integral tends to the real integral.
> 5. Multiply the residue by `2 pi i`.
> **Answer.** The real integral is `pi`.
> **Check.** The lower pole `-i` is not inside the chosen upper contour.

### Chapter Test

> [!thm] Residues Test {#thm:complex-analysis-residues-test}
> A solution using residues is complete when it identifies the object, states the domain and hypotheses, uses the chapter method, and checks the result against the original condition.
> > [!proof]
> > The object and domain determine which definitions apply. The hypotheses license the method: locate singularities, keep only those inside the contour, compute residues, and multiply their sum by `2 pi i` with orientation. The final check prevents a calculation that solves a nearby problem but not the stated one.

## Common Failure Mode

Including singularities outside the contour corrupts the residue sum.

## Practice Directions

- residue: Find the residue of `1/(z-3)` at `3`.
- residue: Find the residue of `cos z/(z-pi/2)` at `pi/2`.
- classification: What is the pole order of `1/(z-1)^4`?
- integral: Compute `int_{|z|=2} 1/(z-1) dz`.
- higher-order: Find the residue of `e^z/(z-1)^2` at `1`.
- real-integral: Use a semicircle contour to evaluate `int_{-infty}^{infty} dx/(x^2+4)`.

## Replies

To the first objection: formulas become useful only after the object and invariant are explicit. To the second: domain hypotheses are part of the mathematical claim, not a proofreading step.
