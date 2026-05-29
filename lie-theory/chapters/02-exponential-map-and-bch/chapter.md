---
title: Exponential Map And BCH
status: drafted
sources:
  - lie-theory-source-notes section-exponential-map-and-bch
kg_deps: []
exports:
  - def:lie-theory-exponential-map-and-bch
  - thm:lie-theory-exponential-map-and-bch
---

<!-- markdownlint-disable MD028 -->

## Question

How does an infinitesimal matrix `X` produce a curve in a Lie group, and what
does noncommutativity do to products of such curves?

## Learning Targets

- Compute matrix exponentials in diagonal, nilpotent, and rotation cases.
- Recognize one-parameter subgroups as solutions of `gamma'(t)=X gamma(t)`.
- Use the first Baker-Campbell-Hausdorff terms to measure noncommutativity.
- Know when exponential coordinates are local, global, one-to-one, or neither.
- Route global topology questions away from purely infinitesimal arguments.

## Prerequisites

Use power series, matrix multiplication, commutators, and the tangent-space
computations from Chapter 1. Source use follows `lie-theory-source-notes`; no
restricted cache prose is reproduced.

## Motivation

The Lie algebra tells us which first-order motions are allowed. The exponential
map turns such a motion into an actual path:

```text
exp X = I + X + X^2/2! + X^3/3! + ...
```

For matrices this is a convergent series. For `X in g`, `exp(tX)` is the
canonical one-parameter subgroup through the identity. The subtle point is that
`exp X exp Y` usually is not `exp(X + Y)`. The correction terms are exactly
where the Lie bracket enters.

## Core Definitions

> [!def] Exponential Map And BCH Core Object {#def:lie-theory-exponential-map-and-bch}
> The exponential map sends a Lie algebra element `X` to the time-one value of
> the one-parameter subgroup `t |-> exp(tX)`. For matrix groups this is the
> ordinary matrix exponential.

> [!thm] Exponential Map And BCH Working Test {#thm:lie-theory-exponential-map-and-bch}
> Near the identity, products of exponentials are controlled by the
> Baker-Campbell-Hausdorff expansion
> `log(exp X exp Y) = X + Y + (1/2)[X,Y] +` higher commutators. The bracket is
> the first obstruction to commuting exponential coordinates.

## Three Computation Types

If `X` is diagonal with entries `lambda_i`, then `exp X` is diagonal with
entries `exp(lambda_i)`.

If `N^k = 0`, the series stops:

```text
exp N = I + N + N^2/2! + ... + N^(k-1)/(k-1)!.
```

If `J = [[0,-1],[1,0]]`, then `J^2 = -I` and
`exp(tJ) = I cos t + J sin t`, the rotation matrix.

These three cases cover much of the first contact with Lie theory: scaling,
shearing, and rotating.

## Worked Example: A Nilpotent Shear

Let

```text
N = [ 0  1 ]
    [ 0  0 ].
```

Since `N^2 = 0`, `exp(tN) = I + tN`, so

```text
exp(tN) = [ 1  t ]
          [ 0  1 ].
```

This curve lies in `SL_2(R)` because its determinant is `1`. Its derivative at
`0` is `N`, so it realizes `N` as an infinitesimal area-preserving shear.

Now compare it with a diagonal element

```text
H = [ 1   0 ]
    [ 0  -1 ].
```

A direct multiplication gives `[H,N] = 2N`. Therefore
`exp(sH) exp(tN)` cannot be replaced by `exp(sH + tN)` without correction.
The first BCH correction is `(1/2)[sH,tN] = stN`.

## One-Parameter Subgroups

A one-parameter subgroup is a smooth homomorphism from `(R,+)` to `G`. For
matrices it satisfies `gamma(s+t)=gamma(s)gamma(t)`. If `X = gamma'(0)`, then
the differential equation forces `gamma(t)=exp(tX)`.

This gives a test: if a proposed curve has `gamma(0)=I` but fails
`gamma(s+t)=gamma(s)gamma(t)`, it may be a parametrized path in the group, but
it is not the exponential of a fixed Lie algebra element.

## Local Versus Global

The exponential map is local near `0` for many matrix groups, but global claims
need proof. For `SO(2)`, exponential covers the group and has kernel
`2 pi Z J`. For `GL_n(R)`, matrices with negative determinant are not in the
identity component and cannot be exponentials of real matrices connected to
`I` by `exp(tX)`.

## Exercises

1. Compute `exp(tH)` for `H = diag(1,-1)`.
2. Verify directly that `exp(sH) N exp(-sH) = exp(2s) N`.
3. Compute the first BCH approximation for `X=sH` and `Y=tN` in `sl_2`.
4. Give a curve in `SO(2)` that is not a one-parameter subgroup.
5. Explain why exponential data alone cannot decide all connected components
   of a matrix group.

## Source Notes

- Primary index: `docs/lie-theory-source-notes.md`.
- Source cache family: `sources/lie-theory/`.
- Rights posture: standard power-series and commutator calculations.
