---
title: Joint Distributions
status: tested
sources:
  - probability-statistics-repo-derived ch.6
  - evans-rosenthal-probability-statistics joint-distribution boundary
  - probabilitycourse-web joint-distribution routing
kg_deps:
  def:probability-statistics-joint-distributions: []
  def:probability-statistics-support-region:
    - def:probability-statistics-joint-distributions
  def:probability-statistics-covariance-correlation:
    - def:probability-statistics-joint-distributions
  def:probability-statistics-joint-transformations:
    - def:probability-statistics-support-region
  thm:probability-statistics-joint-distributions-test:
    - def:probability-statistics-joint-distributions
    - def:probability-statistics-support-region
  thm:probability-statistics-joint-change-of-variables:
    - def:probability-statistics-joint-transformations
exports:
  - def:probability-statistics-joint-distributions
  - def:probability-statistics-support-region
  - def:probability-statistics-covariance-correlation
  - def:probability-statistics-joint-transformations
  - thm:probability-statistics-joint-distributions-test
  - thm:probability-statistics-joint-change-of-variables
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use joint distributions to solve probability and
statistics problems without reducing the topic to a formula label?

## Objections

One objection says that the chapter title already identifies the method.
Another says that numerical examples are secondary to the rule. A third says
that assumptions can be checked after the calculation.

## On The Contrary

Probability and statistics are model-dependent. A calculation teaches only when
the random mechanism, assumptions, computation, and interpretation are visible.

## Main Answer

> [!def] Probability Statistics Joint Distributions {#def:probability-statistics-joint-distributions}
> A joint distribution assigns probability to pairs or vectors of random variables. Marginals sum or integrate out other variables; conditionals divide the joint law by the relevant marginal.

> [!def] Support Region {#def:probability-statistics-support-region}
> A support region is the set of variable pairs where a joint mass or density can be nonzero; for continuous variables it determines the limits of integration.

> [!def] Covariance And Correlation {#def:probability-statistics-covariance-correlation}
> Covariance measures joint deviation from means, while correlation rescales covariance to a unitless number between -1 and 1 when both variances are positive.

> [!def] Joint Transformations {#def:probability-statistics-joint-transformations}
> A joint transformation rewrites a vector of random variables in new coordinates and must transform both density height and support geometry.

> [!thm] Probability Statistics Joint Distributions Test {#thm:probability-statistics-joint-distributions-test}
> A joint-distribution solution is complete when it starts from the joint law, derives marginals or conditionals from it, and tests independence by factorization.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

> [!thm] Joint Change-Of-Variables Test {#thm:probability-statistics-joint-change-of-variables}
> A continuous transformation calculation is complete only after giving the inverse map, the absolute Jacobian determinant, and the transformed support.
> [!proof]
> The inverse map tells which original density value is used. The Jacobian
> rescales area. The transformed support gives the legal integration limits.

The load-bearing ideas are:

- joint distribution
- marginal distribution
- conditional distribution
- independence
- covariance
- transformations
- convolution

Joint laws preserve dependence information that marginals lose. Two variables can have the same marginal distributions but be equal, opposite, or independent.

For discrete variables, p_X(x)=sum_y p(x,y) and p_{Y|X}(y|x)=p(x,y)/p_X(x). Continuous versions replace sums with integrals over the support region. If f(x,y)=2 on 0<y<x<1, then the density is valid because int_0^1 int_0^x 2 dy dx=1.

For independent discrete X and Y, convolution gives P(X+Y=s)=sum_x P(X=x)P(Y=s-x).

Covariance uses the joint law, not just separate marginals. Positive covariance means large values tend to appear together relative to their means; zero covariance is weaker than independence. Correlation rescales covariance by the two standard deviations.

Transformations of several continuous variables require two tasks: describe the new support and multiply by the absolute Jacobian determinant. For example, if U=X+Y and V=X, then x=v and y=u-v. The legal values of v depend on u, so the support is part of the calculation, not decoration.

Useful formulas and checks:

- $p_X(x)=sum_y p_{X,Y}(x,y)$
- $f_X(x)=int f_{X,Y}(x,y) dy$ over legal y
- $p_{Y|X}(y|x)=p_{X,Y}(x,y)/p_X(x)$
- $Cov(X,Y)=E[XY]-E[X]E[Y]$
- $Corr(X,Y)=Cov(X,Y)/(sd(X)sd(Y))$
- $f_{U,V}(u,v)=f_{X,Y}(x(u,v),y(u,v))|J|$

A compact teaching table:

| p(x,y) | y=0 | y=1 |
| --- | --- | --- |
| x=0 | 0.20 | 0.30 |
| x=1 | 0.10 | 0.40 |

![Joint support and transformation](../../figures/src/joint-transform.svg)

> [!example] Routine computation {#ex:06-joint-distributions-routine}
> **Problem.** Using the joint table, find P(Y=1 | X=0) and test independence.
>
> **Setup.** Compute marginals from row and column sums.
>
> **Steps.**
>
> 1. P(X=0)=0.20+0.30=0.50.
> 2. P(Y=1 | X=0)=0.30/0.50=0.60.
> 3. P(Y=1)=0.30+0.40=0.70.
>
> **Answer.** P(Y=1 | X=0)=0.60; the variables are dependent.
>
> **Check.** The joint entry 0.30 is not P(X=0)P(Y=1)=0.35.
> [!example] Covariance and correlation {#ex:06-joint-distributions-covariance}
> **Problem.** Using the joint table, compute Cov(X,Y) and Corr(X,Y).
>
> **Setup.** X and Y are 0-1 variables, so E[X]=P(X=1), E[Y]=P(Y=1), and E[XY]=P(X=1,Y=1).
>
> **Steps.**
>
> 1. E[X]=0.10+0.40=0.50 and E[Y]=0.30+0.40=0.70.
> 2. E[XY]=0.40.
> 3. Cov(X,Y)=0.40-(0.50)(0.70)=0.05.
> 4. Var(X)=0.50(0.50)=0.25 and Var(Y)=0.70(0.30)=0.21.
> 5. Corr(X,Y)=0.05/sqrt(0.25*0.21) approx 0.218.
>
> **Answer.** Cov(X,Y)=0.05 and Corr(X,Y) approx 0.218.
>
> **Check.** The positive sign agrees with P(Y=1 | X=1)=0.80 being larger than P(Y=1)=0.70.
> [!example] Diagnostic check {#ex:06-joint-distributions-diagnostic}
> **Problem.** Let X and Y be independent fair dice. Find P(X+Y=5) by convolution.
>
> **Setup.** Sum over x with y=5-x also in 1,...,6.
>
> **Steps.**
>
> 1. Valid pairs are (1,4),(2,3),(3,2),(4,1).
> 2. Each pair has probability 1/36.
> 3. Add the four probabilities.
>
> **Answer.** P(X+Y=5)=4/36=1/9.
>
> **Check.** Convolution counts ordered pairs because X and Y are separate dice.
> [!example] Continuous support region {#ex:06-joint-distributions-continuous}
> **Problem.** For f(x,y)=2 on 0<y<x<1, find f_X(x) and P(Y<1/2).
>
> **Setup.** Integrate only over the triangular support.
>
> **Steps.**
>
> 1. For fixed x, legal y runs from 0 to x.
> 2. f_X(x)=int_0^x 2 dy=2x for 0<x<1.
> 3. For P(Y<1/2), split x from 0 to 1 with y from 0 to min(x,1/2).
> 4. Compute int_0^(1/2) int_0^x 2 dy dx + int_(1/2)^1 int_0^(1/2) 2 dy dx = 1/4+1/2.
>
> **Answer.** f_X(x)=2x and P(Y<1/2)=3/4.
>
> **Check.** Rectangular limits would overcount points outside 0<y<x<1.
> [!example] Change of variables {#ex:06-joint-distributions-transform}
> **Problem.** Let X and Y be independent Uniform(0,1). Set U=X+Y and V=X. Find the density of U.
>
> **Setup.** Use the transformation x=v, y=u-v. The Jacobian absolute value is 1.
>
> **Steps.**
>
> 1. The original support 0<x<1 and 0<y<1 becomes 0<v<1 and 0<u-v<1.
> 2. For 0<u<1, legal v runs from 0 to u, so f_U(u)=int_0^u 1 dv=u.
> 3. For 1<u<2, legal v runs from u-1 to 1, so f_U(u)=int_(u-1)^1 1 dv=2-u.
> 4. Outside 0<u<2, the density is 0.
>
> **Answer.** f_U(u)=u for 0<u<1 and f_U(u)=2-u for 1<u<2.
>
> **Check.** This is the triangular distribution; the limits come from support geometry, not from fixed rectangular bounds.

## Working Method

1. Write the joint table, density, or support region.
2. Find marginals by summing or integrating.
3. Find conditionals by dividing by the marginal.
4. Test independence by factorization.
5. Use the joint law for covariance, transformations, and support-region probabilities.

## Common Failure Mode

The common error is using marginals as if they determine dependence. They do not.

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.
