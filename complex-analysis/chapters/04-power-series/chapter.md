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

## Replies

To the first objection: formulas become useful only after the object and invariant are explicit. To the second: domain hypotheses are part of the mathematical claim, not a proofreading step.
