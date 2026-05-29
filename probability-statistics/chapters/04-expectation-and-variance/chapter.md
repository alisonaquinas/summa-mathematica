---
title: Expectation And Variance
status: tested
sources:
  - probability-statistics-repo-derived ch.4
  - evans-rosenthal-probability-statistics moments and conditioning boundary
kg_deps:
  def:probability-statistics-expectation-and-variance: []
  def:probability-statistics-conditional-expectation:
    - def:probability-statistics-expectation-and-variance
  thm:probability-statistics-expectation-and-variance-test:
    - def:probability-statistics-expectation-and-variance
    - def:probability-statistics-conditional-expectation
exports:
  - def:probability-statistics-expectation-and-variance
  - def:probability-statistics-conditional-expectation
  - thm:probability-statistics-expectation-and-variance-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use expectation and variance to solve probability and
statistics problems without reducing the topic to a formula label?

## Objections

One objection says that the chapter title already identifies the method.
Another says that numerical examples are secondary to the rule. A third says
that assumptions can be checked after the calculation.

## On The Contrary

Probability and statistics are model-dependent. A calculation teaches only when
the random mechanism, assumptions, computation, and interpretation are visible.

## Main Answer

> [!def] Probability Statistics Expectation And Variance {#def:probability-statistics-expectation-and-variance}
> Expectation is the probability-weighted long-run average. In the discrete case E[X]=sum_x x p(x). Variance is Var(X)=E[(X-mu)^2]=E[X^2]-mu^2.

> [!def] Conditional Expectation {#def:probability-statistics-conditional-expectation}
> Conditional expectation averages a random variable after information is fixed; for an event B with P(B)>0, E[X|B] uses the conditional distribution given B.

> [!thm] Probability Statistics Expectation And Variance Test {#thm:probability-statistics-expectation-and-variance-test}
> A moment calculation is complete when it states the distribution, computes E[X] and E[X^2] or a transformation expectation, and interprets units and spread.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

The load-bearing ideas are:

- expectation
- variance
- covariance
- indicator variables
- conditioning identities

Linearity is the workhorse: E[aX+bY+c]=aE[X]+bE[Y]+c, without requiring independence.

Variance is different: Var(aX+b)=a^2 Var(X), and Var(X+Y)=Var(X)+Var(Y)+2 Cov(X,Y). Independence removes the covariance term.

Indicators turn counting into expectation. If I_i marks whether event A_i occurs, then E[sum I_i]=sum P(A_i).

Covariance is the correction for double-counted dependence. Expanding Var(X+Y) gives E[(X-mu_X+Y-mu_Y)^2], so the cross term is 2E[(X-mu_X)(Y-mu_Y)]=2 Cov(X,Y). Total expectation works similarly: average within groups first, then average group means by group probabilities.

Useful formulas and checks:

- $E[X]=sum_x x p(x)$
- $E[X]=int x f(x) dx$ for a continuous density
- $Var(X)=E[X^2]-E[X]^2$
- $Cov(X,Y)=E[XY]-E[X]E[Y]$
- $E[X]=E[E[X|Y]]$

A compact teaching table:

| x | 0 | 1 | 2 |
| --- | --- | --- | --- |
| P(X=x) | 0.2 | 0.5 | 0.3 |

> [!example] Routine computation {#ex:04-expectation-and-variance-routine}
> **Problem.** For P(X=0)=0.2, P(X=1)=0.5, P(X=2)=0.3, compute E[X] and Var(X).
>
> **Setup.** Use E[X]=sum x p(x) and Var(X)=E[X^2]-E[X]^2.
>
> **Steps.**
>
> 1. E[X]=0*0.2+1*0.5+2*0.3=1.1.
> 2. E[X^2]=0+1*0.5+4*0.3=1.7.
> 3. Var(X)=1.7-1.1^2.
>
> **Answer.** E[X]=1.1 and Var(X)=0.49.
>
> **Check.** Variance is nonnegative and in squared units.
> [!example] Diagnostic check {#ex:04-expectation-and-variance-diagnostic}
> **Problem.** In 20 trials with success probability 0.3, let N be the number of successes. Compute E[N] using indicators.
>
> **Setup.** Write N=I_1+...+I_20 where E[I_i]=0.3.
>
> **Steps.**
>
> 1. Apply linearity of expectation.
> 2. E[N]=sum_i E[I_i]=20*0.3.
> 3. Independence is not needed for this expectation.
>
> **Answer.** E[N]=6.
>
> **Check.** This agrees with the binomial mean np.
> [!example] Conditional and continuous expectation {#ex:04-expectation-and-variance-conditional}
> **Problem.** A part is from machine A with probability 0.7 and has mean lifetime 10, or from machine B with probability 0.3 and has mean lifetime 18. Find the unconditional mean lifetime.
>
> **Setup.** Use the law of total expectation.
>
> **Steps.**
>
> 1. Condition on machine type.
> 2. E[L]=E[E[L|machine]].
> 3. Compute 0.7*10+0.3*18=12.4.
>
> **Answer.** The mean lifetime is 12.4 units.
>
> **Check.** This is an average over sources, not a claim that any part lasts exactly 12.4.
>
> For continuous variables, replace sums by integrals. If X has density
> f(x)=2x on 0<=x<=1, then E[X]=int_0^1 x*2x dx=2/3 and
> E[X^2]=int_0^1 x^2*2x dx=1/2, so Var(X)=1/2-(2/3)^2=1/18.
> [!example] Indicators and covariance {#ex:04-expectation-and-variance-indicator-covariance}
> **Problem.** Draw two cards without replacement from a 10-card deck with 4 red cards. Let I1 and I2 mark whether draw 1 and draw 2 are red. Find E[I1+I2] and Cov(I1,I2).
>
> **Setup.** Each draw has red probability 4/10, but the indicators are dependent.
>
> **Steps.**
>
> 1. E[I1+I2]=E[I1]+E[I2]=0.4+0.4=0.8.
> 2. E[I1I2]=P(both red)=(4/10)(3/9)=2/15.
> 3. E[I1]E[I2]=0.4*0.4=0.16.
> 4. Cov(I1,I2)=2/15-0.16=-1/37.5.
>
> **Answer.** E[I1+I2]=0.8 and Cov(I1,I2)=-0.0267.
>
> **Check.** Linearity gives the mean without independence; covariance records the without-replacement dependence.

## Working Method

1. Write the distribution or density first.
2. Compute E[X] from the definition before using shortcuts.
3. Use E[X^2]-E[X]^2 for variance when convenient.
4. Use total expectation or total variance when groups or conditions matter.
5. Use covariance for sums of dependent variables.
6. Interpret mean as center and variance as spread, not as guaranteed values.

## Common Failure Mode

The common error is assuming Var(X+Y)=Var(X)+Var(Y) without checking covariance or independence.

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.
