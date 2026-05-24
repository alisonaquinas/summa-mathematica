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

### Worked Example

> [!example] Residues worked check {#ex:residues-worked-check}
> **Problem.** Evaluate `int_{|z|=2} e^z/(z^2+1) dz`.
> > **Setup.** The simple poles `i` and `-i` are both inside.
> > **Steps.**
> > 1. Factor the denominator.
> > 2. Compute residues `e^i/(2i)` and `e^{-i}/(-2i)`.
> > 3. Sum and multiply by `2 pi i`.
> > **Answer.** The integral is `2 pi i sin(1)`.
> > **Check.** Both poles are inside and no pole lies on the contour.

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

## Replies

To the first objection: formulas become useful only after the object and invariant are explicit. To the second: domain hypotheses are part of the mathematical claim, not a proofreading step.
