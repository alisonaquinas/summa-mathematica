---
title: Joint Distributions
status: tested
sources:
  - probability-statistics-repo-derived section 6
kg_deps:
  def:probability-statistics-joint-distributions: []
  thm:probability-statistics-joint-distributions-test:
    - def:probability-statistics-joint-distributions
exports:
  - def:probability-statistics-joint-distributions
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

For discrete variables, p_X(x)=sum_y p(x,y) and p_{Y|X}(y|x)=p(x,y)/p_X(x). Continuous versions replace sums with integrals.

For independent discrete X and Y, convolution gives P(X+Y=s)=sum_x P(X=x)P(Y=s-x).

Useful formulas and checks:

- $p_X(x)=sum_y p_{X,Y}(x,y)$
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

## Working Method

1. Write the joint table, density, or support region.
2. Find marginals by summing or integrating.
3. Find conditionals by dividing by the marginal.
4. Test independence by factorization.
5. Use the joint law for covariance and transformations.

## Common Failure Mode

The common error is using marginals as if they determine dependence. They do not.

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.
