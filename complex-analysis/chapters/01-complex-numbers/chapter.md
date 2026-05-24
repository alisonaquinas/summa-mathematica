---
title: Complex Numbers
status: tested
sources:
  - complex-analysis-repo-derived §1
kg_deps:
  thm:complex-analysis-complex-numbers-test:
    - def:complex-analysis-complex-numbers
    - def:complex-analysis-conjugate-modulus
    - def:complex-analysis-polar-form
    - def:complex-analysis-roots-unity
    - def:complex-analysis-complex-neighborhood
exports:
  - def:complex-analysis-complex-numbers
  - def:complex-analysis-conjugate-modulus
  - def:complex-analysis-polar-form
  - def:complex-analysis-roots-unity
  - def:complex-analysis-complex-neighborhood
  - thm:complex-analysis-complex-numbers-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do complex numbers carry algebraic, geometric, and topological information at the same time?

## Objections

One objection says that complex numbers can be handled by pattern matching once formulas are visible. Another says that the domain hypotheses can be repaired after the computation is done.

## On The Contrary

The reliable route is to name the complex object, state the domain, and preserve the invariant that makes the method valid.

## Main Answer

This chapter's load-bearing content is algebra in a+bi, conjugates, modulus, argument, polar form, roots of unity, and open disks in C. The working rule is to choose rectangular form for addition and division, polar form for multiplication and roots, and open-disk language for local statements.

> [!def] Complex number {#def:complex-analysis-complex-numbers}
> A complex number is an expression `z=a+bi`, with real part `a`, imaginary part `b`, and `i^2=-1`; it is also the point `(a,b)` in the complex plane.

> [!def] Conjugate and modulus {#def:complex-analysis-conjugate-modulus}
> The conjugate of `z=a+bi` is `bar z=a-bi`, and the modulus is `|z|=sqrt(a^2+b^2)`, so `z bar z=|z|^2`.

> [!def] Polar form {#def:complex-analysis-polar-form}
> A nonzero complex number can be written `z=r(cos theta+i sin theta)=r e^{i theta}`, where `r=|z|` and `theta` is determined modulo `2 pi`.

> [!def] Roots of unity {#def:complex-analysis-roots-unity}
> The `n`th roots of a nonzero complex number split its argument into `n` equally spaced directions while taking the positive `n`th root of its modulus.

> [!def] Complex neighborhood {#def:complex-analysis-complex-neighborhood}
> An open disk `D(z_0,r)` consists of complex points whose distance from `z_0` is less than `r`; domains are open connected sets built from such disks.

Algebraic form is best for addition and division. The identity `z bar z=|z|^2` turns division into multiplication by a conjugate and turns distance questions into modulus questions. For example, `(3+4i)/(1-2i)=((3+4i)(1+2i))/5=-1+2i`.

Polar form records two invariants separately: distance from the origin and direction from the positive real axis. Multiplication multiplies moduli and adds arguments. The cube roots of `8` are `2`, `2e^{2 pi i/3}`, and `2e^{4 pi i/3}` because all arguments differing by `2 pi` must be divided.

The topology vocabulary is small but decisive. A statement about a function near `z_0` means there is some disk around `z_0` where the statement holds. Later derivative and contour theorems need that local disk before calculation starts.

### Worked Example

> [!example] Complex Numbers worked check {#ex:complex-numbers-worked-check}
> **Problem.** Compute `(2-i)(-1+3i)` and explain the geometry.
> > **Setup.** Rectangular multiplication gives `1+7i`; polar reasoning predicts moduli multiplying and arguments adding.
> > **Steps.**
> > 1. Multiply term by term using `i^2=-1`.
> > 2. Check `|2-i||-1+3i|=sqrt(50)`.
> > 3. Interpret the product as a rotation and scaling.
> > **Answer.** The product is `1+7i`.
> > **Check.** Its modulus is `sqrt(50)`, matching the geometric prediction.

### Chapter Test

> [!thm] Complex Numbers Test {#thm:complex-analysis-complex-numbers-test}
> A solution using complex numbers is complete when it identifies the object, states the domain and hypotheses, uses the chapter method, and checks the result against the original condition.
> > [!proof]
> > The object and domain determine which definitions apply. The hypotheses license the method: choose rectangular form for addition and division, polar form for multiplication and roots, and open-disk language for local statements. The final check prevents a calculation that solves a nearby problem but not the stated one.

## Common Failure Mode

Treating an argument as a single real number instead of a class modulo `2 pi` loses roots.

## Practice Directions

- calculation: Compute `(4+i)/(2-3i)` and state the conjugate step.
- geometry: Convert `-sqrt(3)+i` to polar form.
- roots: List the fourth roots of `16`.
- topology: Explain why `D(1+i,2)` is open in `C`.

## Replies

To the first objection: formulas become useful only after the object and invariant are explicit. To the second: domain hypotheses are part of the mathematical claim, not a proofreading step.
