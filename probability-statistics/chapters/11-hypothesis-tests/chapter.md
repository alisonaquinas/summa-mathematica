---
title: Hypothesis Tests
status: tested
sources:
  - probability-statistics-repo-derived section 11
  - openstax-introductory-statistics-2e applied hypothesis tests
  - evans-rosenthal-probability-statistics inference boundary
kg_deps:
  def:probability-statistics-hypothesis-tests: []
  def:probability-statistics-power:
    - def:probability-statistics-hypothesis-tests
  def:probability-statistics-chi-square-tests:
    - def:probability-statistics-hypothesis-tests
  thm:probability-statistics-hypothesis-tests-test:
    - def:probability-statistics-hypothesis-tests
    - def:probability-statistics-power
    - def:probability-statistics-chi-square-tests
exports:
  - def:probability-statistics-hypothesis-tests
  - def:probability-statistics-power
  - def:probability-statistics-chi-square-tests
  - thm:probability-statistics-hypothesis-tests-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner test statistical claims without confusing a p-value, an
effect size, and a model check?

## Objections

One objection says that every test is the same z formula. Another says that a
small p-value is enough for a report. A third says that power and sample size
belong after the test, not in the test design.

## On The Contrary

A test is a controlled comparison between data and a reference model. Changing
the parameter, sampling design, or data type changes the statistic and the
reference distribution.

## Main Answer

> [!def] Hypothesis Test {#def:probability-statistics-hypothesis-tests}
> A hypothesis test compares observed data with a null model by using a test statistic and reference distribution to compute a p-value or rejection rule.

> [!def] Power {#def:probability-statistics-power}
> Power at an alternative value is the probability that the test rejects the null hypothesis when that alternative value is true.

> [!def] Chi-Square Test {#def:probability-statistics-chi-square-tests}
> A chi-square test compares observed categorical counts with expected counts by summing squared standardized count differences.

> [!thm] Hypothesis-Test Selection Test {#thm:probability-statistics-hypothesis-tests-test}
> A hypothesis-test solution is complete when it states H0 and Ha, matches the statistic to the design and data type, computes a p-value or rejection rule, checks assumptions, and interprets evidence, effect size, and error risk.
> [!proof]
> H0 supplies the reference distribution. The alternative fixes the tail or
> departure direction. The data type and design choose the statistic. The
> p-value measures extremeness under H0, while power and sample size describe
> how often the design would detect a meaningful departure.

The core workflow is:

1. State H0 and Ha using the parameter.
2. Identify the design: one sample, paired sample, two independent samples,
   categorical counts, or regression.
3. Choose the reference distribution: z, t, chi-square, F, or simulation.
4. Compute the statistic and p-value.
5. Report the conclusion with effect size, assumptions, and practical limits.

A p-value is `P(results at least this extreme | H0)`. It is not the probability
that H0 is true. Statistical significance is also not practical importance; a
large sample can make a tiny effect significant.

Common test choices:

| Design | Parameter or target | Typical statistic |
| --- | --- | --- |
| one mean, sigma known | mu | z |
| one mean, sigma unknown | mu | t with n-1 df |
| two independent means | mu1-mu2 | two-sample t |
| paired before/after | mean difference | one-sample t on differences |
| one or two proportions | p or p1-p2 | z, if count conditions hold |
| categorical goodness-of-fit | distribution over categories | chi-square |
| two categorical variables | independence | chi-square |
| several means | equality of group means | F / ANOVA |

For two independent means, a common large-sample standard error is
`sqrt(s1^2/n1+s2^2/n2)`. Use a Welch t reference unless equal-variance pooling
is justified by the design and diagnostics.

For chi-square tests, expected counts must be computed under H0. A
goodness-of-fit test uses `expected = n*p0`. A test of independence uses
`expected = row total * column total / grand total`. The statistic is
`sum((observed-expected)^2/expected)`. Small expected counts weaken the
chi-square approximation.

Power and sample size belong before data collection. For a two-sided one-sample
z test with known sigma, a planning approximation is
`n=((z_(1-alpha/2)+z_power)*sigma/delta)^2`, where delta is the smallest effect
worth detecting.

> [!example] One-sample z test {#ex:11-hypothesis-tests-routine}
> **Problem.** Test H0: mu=100 versus Ha: mu>100. A sample has n=64, xbar=103, and known sigma=12. Use alpha=0.05.
>
> **Setup.** Use z=(xbar-mu0)/(sigma/sqrt(n)).
>
> **Steps.**
>
> 1. SE=12/sqrt(64)=1.5.
> 2. z=(103-100)/1.5=2.
> 3. One-sided p-value=P(Z>=2) approx 0.0228.
> 4. Since 0.0228<0.05, reject H0.
>
> **Answer.** The data give statistically significant evidence that the mean is above 100.
>
> **Check.** The conclusion is about evidence against mu=100, not proof that assumptions are true.

> [!example] Two-sample mean test {#ex:11-hypothesis-tests-two-sample}
> **Problem.** Group A has n=40, xbar=18.2, s=5.0. Group B has n=36, xbar=15.7, s=4.6. Test whether the group means differ.
>
> **Setup.** Use a Welch-style two-sample t statistic for H0: muA-muB=0.
>
> **Steps.**
>
> 1. Difference = 18.2-15.7=2.5.
> 2. SE=sqrt(5.0^2/40+4.6^2/36)=1.10.
> 3. t=2.5/1.10=2.27.
> 4. A two-sided t reference gives p about 0.03 for moderate degrees of freedom.
>
> **Answer.** The data give evidence of a mean difference, with estimated effect 2.5 units.
>
> **Check.** Independence within and between groups is a design assumption, not a calculation result.

> [!example] Chi-square goodness-of-fit {#ex:11-hypothesis-tests-chi-square}
> **Problem.** A six-sided die is rolled 120 times. Counts are 14, 18, 19, 23, 21, 25. Test a fair-die model.
>
> **Setup.** Under fairness, each expected count is 120/6=20.
>
> **Steps.**
>
> 1. Compute `(O-E)^2/E` for the six cells: 1.8, 0.2, 0.05, 0.45, 0.05, 1.25.
> 2. Sum to get chi-square statistic 3.80.
> 3. Degrees of freedom are 6-1=5.
> 4. A chi-square(5) statistic of 3.80 is not unusual.
>
> **Answer.** Do not reject fairness at usual levels.
>
> **Check.** This does not prove the die is fair; it says these counts are compatible with the fair model.

> [!example] Power and sample size {#ex:11-hypothesis-tests-power}
> **Problem.** Plan a two-sided z test at alpha=0.05 with sigma=10. Detect delta=4 with about 80% power.
>
> **Setup.** Use z_(0.975)=1.96 and z_(0.80)=0.84.
>
> **Steps.**
>
> 1. Add critical and power quantiles: 1.96+0.84=2.80.
> 2. Multiply by sigma/delta: 2.80*10/4=7.
> 3. Square: n=49.
>
> **Answer.** About 49 observations are needed under the planning model.
>
> **Check.** The answer changes if sigma, target effect, alpha, or desired power changes.

## Working Method

1. Match test to design before computing.
2. Compute an effect estimate alongside the test statistic.
3. Check normal, large-count, independence, or model assumptions.
4. Interpret p-value as conditional evidence under H0.
5. Discuss power when a non-significant result could be underpowered.

## Common Failure Mode

The common error is treating "fail to reject" as "accept H0." A better report
says the data did not show statistically significant evidence against H0 and
then states the effect size, interval, and power limitations.

## Replies

To the first objection: z tests are only one case. To the second: a p-value
without design, effect size, and assumptions is incomplete. To the third: power
is part of design because it decides whether the study can detect a meaningful
effect.
