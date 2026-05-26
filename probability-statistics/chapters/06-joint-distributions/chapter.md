---
title: Joint Distributions
status: tested
sources:
  - probability-statistics-repo-derived section 6
  - evans-rosenthal-probability-statistics joint-distribution boundary
  - probabilitycourse-web joint-distribution routing
kg_deps:
  def:probability-statistics-joint-distributions: []
  def:probability-statistics-support-region:
    - def:probability-statistics-joint-distributions
  thm:probability-statistics-joint-distributions-test:
    - def:probability-statistics-joint-distributions
    - def:probability-statistics-support-region
exports:
  - def:probability-statistics-joint-distributions
  - def:probability-statistics-support-region
  - thm:probability-statistics-joint-distributions-test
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

> [!thm] Probability Statistics Joint Distributions Test {#thm:probability-statistics-joint-distributions-test}
> A joint-distribution solution is complete when it starts from the joint law, derives marginals or conditionals from it, and tests independence by factorization.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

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

Useful formulas and checks:

- $p_X(x)=sum_y p_{X,Y}(x,y)$
- $f_X(x)=int f_{X,Y}(x,y) dy$ over legal y
- $p_{Y|X}(y|x)=p_{X,Y}(x,y)/p_X(x)$
- $Cov(X,Y)=E[XY]-E[X]E[Y]$

A compact teaching table:

| p(x,y) | y=0 | y=1 |
| --- | --- | --- |
| x=0 | 0.20 | 0.30 |
| x=1 | 0.10 | 0.40 |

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
