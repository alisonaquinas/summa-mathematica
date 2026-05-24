---
title: Hypothesis Tests
status: tested
sources:
  - probability-statistics-repo-derived section 11
kg_deps:
  def:probability-statistics-hypothesis-tests: []
  thm:probability-statistics-hypothesis-tests-test:
    - def:probability-statistics-hypothesis-tests
exports:
  - def:probability-statistics-hypothesis-tests
  - thm:probability-statistics-hypothesis-tests-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use hypothesis tests to solve probability and
statistics problems without reducing the topic to a formula label?

## Objections

One objection says that the chapter title already identifies the method.
Another says that numerical examples are secondary to the rule. A third says
that assumptions can be checked after the calculation.

## On The Contrary

Probability and statistics are model-dependent. A calculation teaches only when
the random mechanism, assumptions, computation, and interpretation are visible.

## Main Answer

> [!def] Probability Statistics Hypothesis Tests {#def:probability-statistics-hypothesis-tests}
> A hypothesis test compares observed data with a null model by using a test statistic and reference distribution to compute a p-value or rejection rule.

> [!thm] Probability Statistics Hypothesis Tests Test {#thm:probability-statistics-hypothesis-tests-test}
> A hypothesis-test solution is complete when it states H0 and Ha, chooses the statistic and reference distribution, computes p-value or rejection decision, and interprets the result with error limits.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

The load-bearing ideas are:

- null hypothesis
- alternative hypothesis
- test statistic
- reference distribution
- p-value
- Type I error
- Type II error
- power

The null hypothesis is the model tested against. The alternative determines tail direction. A p-value is P(data at least as extreme as observed | H0), not P(H0 | data).

The significance level alpha controls long-run Type I error: rejecting a true null. Type II error is failing to reject a false null; power is 1 minus Type II error.

A test conclusion is conditional on design and model assumptions. Statistical significance is not the same as practical importance.

Useful formulas and checks:

- $z=(xbar-mu_0)/(sigma/sqrt(n))$
- $p-value=P(T at least as extreme as observed under H0)$
- $power(theta)=P_theta(reject H0)$

A compact teaching table:

| Error | Meaning | Controlled by |
| --- | --- | --- |
| Type I | reject true H0 | alpha |
| Type II | fail to reject false H0 | sample size, effect size, alpha, variability |

> [!example] Routine computation {#ex:11-hypothesis-tests-routine}
> **Problem.** Test H0: mu=100 versus Ha: mu>100. A sample has n=64, xbar=103, and known sigma=12. Use alpha=0.05.
>
> **Setup.** Use z=(xbar-mu0)/(sigma/sqrt(n)).
>
> **Steps.**
>
> 1. SE=12/sqrt(64)=1.5.
> 2. z=(103-100)/1.5=2.
> 3. One-sided p-value=P(Z>=2) approx 0.0228.
> 4. Compare p with alpha=0.05.
>
> **Answer.** Reject H0 at 0.05; the data give statistically significant evidence for an increase.
>
> **Check.** The conclusion is about evidence against mu=100, not proof that assumptions are true.
> [!example] Diagnostic check {#ex:11-hypothesis-tests-diagnostic}
> **Problem.** A test gives p=0.18 at alpha=0.05. What can and cannot be concluded?
>
> **Setup.** Compare p with alpha and avoid probability-of-null language.
>
> **Steps.**
>
> 1. Since 0.18>0.05, do not reject H0.
> 2. Do not say H0 is proven true.
> 3. Mention that the study may lack power for small effects.
>
> **Answer.** The data do not provide statistically significant evidence against H0 at alpha=0.05.
>
> **Check.** Failing to reject is not accepting the null as fact.

## Working Method

1. State H0 and Ha with parameters.
2. Choose one-sided or two-sided direction from the question.
3. Compute statistic and reference distribution.
4. Compute p-value or rejection region.
5. Report conclusion, effect size context, and error risks.

## Common Failure Mode

The common error is interpreting the p-value as P(H0 | data). It is computed under H0, not as a posterior probability.

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.
