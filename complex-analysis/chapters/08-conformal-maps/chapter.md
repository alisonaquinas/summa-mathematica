---
title: Conformal Maps
status: tested
sources:
  - complex-analysis-repo-derived §8
kg_deps:
  thm:complex-analysis-conformal-maps-test:
    - def:complex-analysis-conformal-maps
    - def:complex-analysis-mobius-map
    - def:complex-analysis-local-invertibility
    - def:complex-analysis-cross-ratio
    - def:complex-analysis-disk-halfplane-map
exports:
  - def:complex-analysis-conformal-maps
  - def:complex-analysis-mobius-map
  - def:complex-analysis-local-invertibility
  - def:complex-analysis-cross-ratio
  - def:complex-analysis-disk-halfplane-map
  - thm:complex-analysis-conformal-maps-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When does a complex function preserve local angles while changing scale and position?

## Objections

One objection says that conformal maps can be handled by pattern matching once formulas are visible. Another says that the domain hypotheses can be repaired after the computation is done.

## On The Contrary

The reliable route is to name the complex object, state the domain, and preserve the invariant that makes the method valid.

## Main Answer

This chapter's load-bearing content is conformality, nonzero derivative, Mobius transformations, local inverses, boundary correspondence, and disk-half-plane maps. The working rule is to check holomorphicity and nonzero derivative locally, then verify boundary and pole behavior for global mapping claims.

> [!def] Conformal map {#def:complex-analysis-conformal-maps}
> A map is conformal at a point when it preserves oriented angles there; holomorphicity plus nonzero derivative gives conformality.

> [!def] Mobius map {#def:complex-analysis-mobius-map}
> A Mobius transformation has form `(az+b)/(cz+d)` with `ad-bc not=0`, defined where `cz+d not=0`.

> [!def] Local invertibility {#def:complex-analysis-local-invertibility}
> If `f` is holomorphic and `f'(a) not=0`, then near `a` the map has a local inverse and behaves like multiplication by `f'(a)`.

> [!def] Cross-ratio {#def:complex-analysis-cross-ratio}
> The cross-ratio is a projective quantity preserved by Mobius transformations.

> [!def] Disk-half-plane map {#def:complex-analysis-disk-halfplane-map}
> Certain Mobius maps send the unit disk to a half-plane by sending boundary circles to boundary lines.

Conformality is local. The map `z^2` is conformal away from `0`, but at `0` its derivative vanishes and angle preservation fails.

Mobius transformations are useful because they send generalized circles to generalized circles. They can move boundary points to simpler positions without losing holomorphic structure.

A mapping claim must identify the domain, the target, and the boundary correspondence. The formula alone is not enough if it has a pole in the wrong place.

### Worked Example

> [!example] Conformal Maps worked check {#ex:conformal-maps-worked-check}
> **Problem.** Explain why `z^2` is conformal at `1+i` but not at `0`.
> > **Setup.** The derivative is `2z`.
> > **Steps.**
> > 1. Evaluate the derivative at both points.
> > 2. Use holomorphic plus nonzero derivative.
> > 3. Compare with angle-doubling near zero.
> > **Answer.** It is conformal at `1+i` and not conformal at `0`.
> > **Check.** The derivative test matches the local geometry.

### Chapter Test

> [!thm] Conformal Maps Test {#thm:complex-analysis-conformal-maps-test}
> A solution using conformal maps is complete when it identifies the object, states the domain and hypotheses, uses the chapter method, and checks the result against the original condition.
> > [!proof]
> > The object and domain determine which definitions apply. The hypotheses license the method: check holomorphicity and nonzero derivative locally, then verify boundary and pole behavior for global mapping claims. The final check prevents a calculation that solves a nearby problem but not the stated one.

## Common Failure Mode

Calling a holomorphic map conformal at a critical point ignores the nonzero derivative requirement.

## Practice Directions

- derivative: Where is `e^z` conformal?
- critical: Where does `z^3` fail the test?
- mobius: Where is `(z+1)/(z-2)` undefined?
- boundary: What must be checked for a disk-to-half-plane claim?

## Replies

To the first objection: formulas become useful only after the object and invariant are explicit. To the second: domain hypotheses are part of the mathematical claim, not a proofreading step.
