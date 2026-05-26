---
title: Power Series
status: tested
sources:
  - complex-analysis-repo-derived §4
kg_deps:
  thm:complex-analysis-power-series-test:
    - def:complex-analysis-power-series
    - def:complex-analysis-radius-convergence
    - def:complex-analysis-analytic-function
    - def:complex-analysis-termwise-calculus
    - def:complex-analysis-taylor-series
exports:
  - def:complex-analysis-power-series
  - def:complex-analysis-radius-convergence
  - def:complex-analysis-analytic-function
  - def:complex-analysis-termwise-calculus
  - def:complex-analysis-taylor-series
  - thm:complex-analysis-power-series-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Why do power series turn local estimates into holomorphic functions with termwise calculus?

## Objections

One objection says that power series can be handled by pattern matching once formulas are visible. Another says that the domain hypotheses can be repaired after the computation is done.

## On The Contrary

The reliable route is to name the complex object, state the domain, and preserve the invariant that makes the method valid.

## Main Answer

This chapter's load-bearing content is power series, radius and disk of convergence, analytic representation, Taylor coefficients, and termwise calculus. The working rule is to find the convergence disk first, then use termwise differentiation or integration only inside that disk.

> [!def] Power series {#def:complex-analysis-power-series}
> A power series centered at `a` is `sum_{n>=0} c_n (z-a)^n`.

> [!def] Radius of convergence {#def:complex-analysis-radius-convergence}
> The radius of convergence is `R` such that the series converges for `|z-a|<R` and diverges for `|z-a|>R`.

> [!def] Analytic function {#def:complex-analysis-analytic-function}
> A function is analytic at `a` when it agrees with a power series on some disk around `a`.

> [!def] Termwise calculus {#def:complex-analysis-termwise-calculus}
> Inside the disk of convergence, a power series may be differentiated and integrated term by term with the same radius.

> [!def] Taylor series {#def:complex-analysis-taylor-series}
> For a holomorphic function represented near `a`, the coefficients are `c_n=f^{(n)}(a)/n!`.

Convergence depends on `|z-a|`, so the natural region is a disk. Convergence at one point implies absolute convergence at closer points; divergence at one point implies divergence farther out.

Inside the disk, power series behave like polynomials for calculus. From `1/(1-z)=sum z^n` on `|z|<1`, termwise differentiation gives `1/(1-z)^2=sum_{n>=1} n z^{n-1}` on the same disk.

The closed-form expression may exist outside the disk, but the series expression is licensed only where the convergence statement permits it.

Uniform convergence is the bridge from numerical series to function theory. A power series converges uniformly on every closed smaller disk `|z-a|<=r<R`. That compact-inside-disk fact is what licenses termwise differentiation, integration, and continuity arguments. Boundary points `|z-a|=R` remain separate problems; one boundary point may converge while another diverges.

Taylor theory gives the local representation: if `f` is holomorphic on a disk around `a`, then `f(z)=sum f^(n)(a)(z-a)^n/n!` on every smaller disk. Zeros are then rigid. If the first nonzero Taylor coefficient is order `m`, then `f(z)=(z-a)^m g(z)` with `g(a) not=0`. If all coefficients vanish, the identity theorem forces the function to vanish on the connected component.

The handoff to Laurent theory occurs when the center is not holomorphic. Around an isolated singularity, the right object is an annulus and negative powers may appear. The coefficient of `(z-a)^(-1)` becomes the residue in Chapter 7.

### Learning Route

Power-series work has three different checkpoints, and mixing them is the usual source of wrong solutions.

1. **Numerical convergence.** Apply the root or ratio test to the coefficients and the distance `|z-a|`. This gives an open disk. It says nothing automatic about the boundary circle.
2. **Function convergence.** On each closed disk `|z-a|<=r<R`, use uniform convergence. This is the checkpoint that permits continuity, integration, and differentiation term by term.
3. **Holomorphic representation.** Once a holomorphic function is represented by a power series on a disk, Taylor coefficients are forced. Two different series for the same function on a connected disk cannot have different coefficients.

The boundary deserves its own line in every solution. For example, `sum z^n` has radius `1` and diverges everywhere on `|z|=1` except nowhere special; `sum z^n/n^2` has the same radius but converges absolutely on the boundary; `sum z^n/n` converges at some boundary points and diverges at `z=1`. The radius is only the first answer.

Taylor expansion is local. The formula `1/(1-z)=sum z^n` is true near `0`, while the expansion around `a=2` is a different series:
`1/(1-z)=-1/(z-1)=-1/(1+(z-2))=-sum_{n>=0}(-1)^n(z-2)^n` for `|z-2|<1`. The same function can have different disks and coefficients at different centers.

Laurent expansion is not a separate trick; it is what Taylor theory becomes on an annulus. Around `0`, the function `1/(z(1-z))` has
`1/z + 1 + z + z^2 + ...` on `0<|z|<1`. The negative term records the isolated singularity, while the nonnegative tail behaves like an ordinary power series.

### Worked Example

> [!example] Power Series worked check {#ex:power-series-worked-check}
> **Problem.** Find the radius of convergence of `sum n z^n/3^n`.
> **Setup.** Use the ratio of successive absolute terms.
> **Steps.**
> 1. Compute the ratio of term `n+1` to term `n`.
> 2. The limit is `|z|/3`.
> 3. Require the limit to be less than `1`.
> **Answer.** The radius is `3`.
> **Check.** The boundary circle still needs separate tests.

> [!example] Taylor coefficient and zero order {#ex:power-series-zero-order}
> **Problem.** Find the order of the zero of `f(z)=e^z-1-z` at `0`.
> **Setup.** Use the Taylor series `e^z=1+z+z^2/2+z^3/6+...`.
> **Steps.**
> 1. Subtract `1+z` from the Taylor series.
> 2. The first remaining term is `z^2/2`.
> 3. Factor `f(z)=z^2(1/2+z/6+...)`.
> 4. Check that the remaining factor is nonzero at `0`.
> **Answer.** The zero has order `2`.
> **Check.** This is a Taylor argument inside the disk where the series represents the function, here all of `C`.

> [!example] Boundary behavior with the same radius {#ex:power-series-boundary-cases}
> **Problem.** Compare boundary behavior for `sum z^n/n` and `sum z^n/n^2`.
> **Setup.** Both have radius `1` by the root test because `n^(1/n)` and `(n^2)^(1/n)` tend to `1`.
> **Steps.**
> 1. At `z=1`, `sum 1/n` diverges, while `sum 1/n^2` converges.
> 2. At `z=-1`, `sum (-1)^n/n` converges conditionally by the alternating test.
> 3. For `sum z^n/n^2`, absolute convergence holds at every boundary point because `|z^n/n^2|=1/n^2`.
> 4. Record that the root test gives only the open disk and outside region.
> **Answer.** Equal radii do not imply equal boundary behavior.
> **Check.** Each boundary point is a separate numerical series.

> [!example] Laurent preview from a puncture {#ex:power-series-laurent-preview}
> **Problem.** Expand `1/(z(1-z))` on `0<|z|<1`.
> **Setup.** Use the geometric series for `1/(1-z)`.
> **Steps.**
> 1. On `|z|<1`, write `1/(1-z)=sum_{n>=0} z^n`.
> 2. Multiply by `1/z`.
> 3. Obtain `z^{-1}+1+z+z^2+...`.
> 4. Identify the coefficient of `z^{-1}` as the later residue.
> **Answer.** The Laurent expansion is `z^{-1}+sum_{n>=0}z^n`.
> **Check.** The annulus excludes `0`, where the original function is not holomorphic.

### Chapter Test

> [!thm] Power Series Test {#thm:complex-analysis-power-series-test}
> A solution using power series is complete when it identifies the object, states the domain and hypotheses, uses the chapter method, and checks the result against the original condition.
> > [!proof]
> > The object and domain determine which definitions apply. The hypotheses license the method: find the convergence disk first, then use termwise differentiation or integration only inside that disk. The final check prevents a calculation that solves a nearby problem but not the stated one.

## Common Failure Mode

Using a series representation outside its convergence disk because the closed form still exists there is invalid.

## Practice Directions

- radius: Find the radius of `sum ((z-2i)/5)^n`.
- series: Differentiate `sum z^n` inside `|z|<1`.
- domain: Why does `1/(1-z)=sum z^n` not hold at `z=2`?
- coefficients: Find the coefficient of `(z-a)^3` in a Taylor series.
- uniform: Why is termwise integration valid on `|z|<=1/2` for `sum z^n`?
- zeros: Find the order of the zero of `sin z` at `0`.
- boundary: Test convergence of `sum z^n/n` at `z=1`, `z=-1`, and `z=i`.
- laurent: Expand `1/(z(1-z))` on `0<|z|<1` and identify the negative-power term.

## Replies

To the first objection: formulas become useful only after the object and invariant are explicit. To the second: domain hypotheses are part of the mathematical claim, not a proofreading step.
