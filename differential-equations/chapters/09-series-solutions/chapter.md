---
title: Series Solutions
status: tested
sources:
  - trench-elementary-differential-equations sections 7.1-7.7
  - mat-504-advanced-differential-equations-1 Block II singular points
  - differential-equations-repo-derived section 1
kg_deps:
  def:differential-equations-series-solutions: []
  thm:differential-equations-series-solutions-test:
    - def:differential-equations-series-solutions
exports:
  - def:differential-equations-series-solutions
  - thm:differential-equations-series-solutions-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use series solutions without reducing it to a memorized formula?

## Objections

One objection says worked examples are enough. Another says the chapter title already tells the method. A third says checking is optional after algebra is finished.

## On The Contrary

A differential-equations answer is correct only when the equation form, data, hypotheses, and verification all agree.

## Main Answer

> [!def] Series Solutions {#def:differential-equations-series-solutions}
> A series solution writes `y=sum a_n x^n`, or near a regular singular point `y=x^r sum a_n x^n`, and determines coefficients recursively.

> [!thm] Series Solutions Working Test {#thm:differential-equations-series-solutions-test}
> At an ordinary point with analytic coefficients, substituting a power series and equating like powers determines local analytic solutions from the free initial coefficients.
> [!proof]
> Analytic operations preserve local power series. Equality of power series forces equality of corresponding coefficients, yielding recurrence relations.

The load-bearing ideas are: power series, ordinary points, recurrence relations, local radius, Euler equations, regular singular points, Frobenius, indicial equations.

### Ordinary-point recurrence

For `y''+xy=0`, let `y=sum a_n x^n`. Then `y''=sum (n+2)(n+1)a_(n+2)x^n` and `xy=sum a_(n-1)x^n` for `n>=1`. Thus `a_2=0` and `a_(n+2)=-a_(n-1)/[(n+2)(n+1)]` for `n>=1`. The free coefficients `a_0` and `a_1` match the two initial data.

### Euler and Frobenius

For `x^2y''-3xy'+4y=0`, try `y=x^r`; the indicial equation is `r^2-4r+4=0`, so `r=2` repeated and solutions are `x^2` and `x^2 ln x`. For `x^2y''+xy'+(x^2-1)y=0`, the lowest power in the Frobenius substitution gives indicial equation `r^2-1=0`.

### Validity

After standard form, the nearest singularity of coefficient functions limits an ordinary-point radius. Frobenius solutions are local near a regular singular point and require interval choices that respect the singular endpoint.

## Working Method

1. Classify the equation and the data.
2. State why the method applies.
3. Solve while preserving constants, domains, and exceptional cases.
4. Verify by substitution and by the initial, boundary, qualitative, numerical, or modeling check.
5. Interpret the answer in the original variables.

## Common Failure Mode

The common failure is choosing a method from a surface pattern before checking hypotheses. The repair is to write one sentence before solving: `This method applies because ...`, and one sentence after solving: `This answer checks because ...`.

## Replies

To the first objection: examples teach only when the definition names what is being used. To the second: method names do not replace hypotheses. To the third: ODE work often creates lost equilibria, extraneous branches, wrong intervals, or data mismatches, so verification is part of the method.
