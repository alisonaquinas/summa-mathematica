---
title: Random Variables
status: tested
sources:
  - probability-statistics-repo-derived ch.3
kg_deps:
  def:probability-statistics-random-variables: []
  thm:probability-statistics-random-variables-test:
    - def:probability-statistics-random-variables
exports:
  - def:probability-statistics-random-variables
  - thm:probability-statistics-random-variables-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use random variables to solve probability and
statistics problems without reducing the topic to a formula label?

## Objections

One objection says that the chapter title already identifies the method.
Another says that numerical examples are secondary to the rule. A third says
that assumptions can be checked after the calculation.

## On The Contrary

Probability and statistics are model-dependent. A calculation teaches only when
the random mechanism, assumptions, computation, and interpretation are visible.

## Main Answer

> [!def] Probability Statistics Random Variables {#def:probability-statistics-random-variables}
> A random variable is a numerical function X on the sample space. Its distribution can be described by a pmf p(x)=P(X=x), a pdf f(x) whose areas are probabilities, or a cdf F(x)=P(X<=x).

> [!thm] Probability Statistics Random Variables Test {#thm:probability-statistics-random-variables-test}
> A random-variable solution is complete when it defines the mapping from outcomes to values, states the support, uses the correct pmf/pdf/cdf object, and computes by summing masses or integrating densities.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

The load-bearing ideas are:

- random variables
- support
- pmf
- pdf
- cdf
- discrete and continuous probability

A random variable is not the outcome itself. For two dice, X=sum maps ordered pairs to values 2 through 12, and many outcomes can map to the same value.

For a discrete variable, probabilities are masses and sum to 1. For a continuous variable, P(X=x)=0 at a single point; interval probabilities are areas.

The cdf works for both types. It is nondecreasing, approaches 0 to the left and 1 to the right, and has jumps exactly where there are point masses.

Mixed distributions need both habits. If a variable has a point mass and a continuous part, the cdf has a jump at the mass and smooth growth over intervals with density. Interval probabilities still use right-minus-left cdf values, with attention to which endpoints include jumps.

Useful formulas and checks:

- $p_X(x)=P(X=x)$
- $F_X(x)=P(X<=x)$
- $P(a<X<=b)=F_X(b)-F_X(a)$

A compact teaching table:

| Outcome | HH | HT | TH | TT |
| --- | --- | --- | --- | --- |
| X=# heads | 2 | 1 | 1 | 0 |

> [!example] Routine computation {#ex:03-random-variables-routine}
> **Problem.** Two fair coins are tossed. Let X be the number of heads. Give the pmf and find P(X>=1).
>
> **Setup.** Omega={HH,HT,TH,TT}. X(HH)=2, X(HT)=X(TH)=1, X(TT)=0.
>
> **Steps.**
>
> 1. The support is {0,1,2}.
> 2. P(X=0)=1/4, P(X=1)=2/4, P(X=2)=1/4.
> 3. Sum masses at 1 and 2.
>
> **Answer.** P(X>=1)=3/4.
>
> **Check.** The probabilities sum to 1 over the support.
> [!example] Diagnostic check {#ex:03-random-variables-diagnostic}
> **Problem.** Let X have density f(x)=2x on 0<=x<=1. Find P(0.25<X<0.75) and explain why P(X=0.5)=0.
>
> **Setup.** Use area under the density, not height as probability.
>
> **Steps.**
>
> 1. Integrate 2x from 0.25 to 0.75.
> 2. The antiderivative is x^2.
> 3. Compute 0.75^2-0.25^2=0.5.
>
> **Answer.** P(0.25<X<0.75)=0.5, while P(X=0.5)=0.
>
> **Check.** The total integral from 0 to 1 is 1.
> [!example] Cdf and mixed support {#ex:03-random-variables-mixed-cdf}
> **Problem.** X equals 0 with probability 0.3. With probability 0.7 it is uniform on (0,1). Find F(0), F(0.4), and P(0<X<=0.4).
>
> **Setup.** Combine the point mass at 0 with the continuous uniform part.
>
> **Steps.**
>
> 1. F(0)=P(X<=0)=0.3.
> 2. For 0<x<1, F(x)=0.3+0.7x.
> 3. F(0.4)=0.3+0.7*0.4=0.58.
> 4. P(0<X<=0.4)=F(0.4)-F(0)=0.28.
>
> **Answer.** F(0)=0.3, F(0.4)=0.58, and P(0<X<=0.4)=0.28.
>
> **Check.** The jump at 0 is included in F(0), but not in P(0<X<=0.4).

## Working Method

1. Define X as a function of outcomes.
2. List or describe the support.
3. Choose pmf for discrete variables and pdf/cdf for continuous variables.
4. Sum masses or integrate density over the event.
5. Check nonnegativity and total probability 1.

## Common Failure Mode

The common error is treating density height f(x) as P(X=x). Density is probability per unit; area is probability.

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.
