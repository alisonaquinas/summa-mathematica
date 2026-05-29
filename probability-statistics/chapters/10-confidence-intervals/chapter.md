---
title: Confidence Intervals
status: tested
sources:
  - probability-statistics-repo-derived ch.10
kg_deps:
  def:probability-statistics-confidence-intervals: []
  thm:probability-statistics-confidence-intervals-test:
    - def:probability-statistics-confidence-intervals
exports:
  - def:probability-statistics-confidence-intervals
  - thm:probability-statistics-confidence-intervals-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use confidence intervals to solve probability and
statistics problems without reducing the topic to a formula label?

## Objections

One objection says that the chapter title already identifies the method.
Another says that numerical examples are secondary to the rule. A third says
that assumptions can be checked after the calculation.

## On The Contrary

Probability and statistics are model-dependent. A calculation teaches only when
the random mechanism, assumptions, computation, and interpretation are visible.

## Main Answer

> [!def] Probability Statistics Confidence Intervals {#def:probability-statistics-confidence-intervals}
> A confidence interval is produced by a repeated-sampling procedure designed to cover a fixed parameter at a stated long-run rate.

> [!thm] Probability Statistics Confidence Intervals Test {#thm:probability-statistics-confidence-intervals-test}
> A confidence-interval solution is complete when it selects the procedure from design and model, computes estimate plus/minus critical value times standard error, checks assumptions, and interprets confidence as procedure reliability.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

The load-bearing ideas are:

- confidence level
- margin of error
- standard error
- mean intervals
- proportion intervals
- t versus normal
- assumptions

The common pattern is estimate plus/minus critical value times SE. The critical value comes from a reference distribution; the SE comes from the estimator sampling distribution.

Use z procedures for proportions and known-sigma mean models when conditions justify them. Use t procedures for means when sigma is unknown and the sample is reasonably normal or large.

Assumption checks are part of the interval, not optional commentary. Check how the sample was obtained, whether observations can be treated as independent, whether the reference distribution is credible, and whether the standard error formula matches the design. A formula can be arithmetically correct and still answer the wrong question.

After data are observed, the parameter is not random in frequentist inference. A 95% confidence statement describes long-run coverage of the method.

Useful formulas and checks:

- $mean CI with unknown sigma: xbar +/- t* s/sqrt(n)$
- $proportion CI: phat +/- z* sqrt(phat(1-phat)/n)$
- $margin of error = critical value * SE$

A compact teaching table:

| Situation | Estimate | Standard error | Reference |
| --- | --- | --- | --- |
| one mean, sigma unknown | xbar | s/sqrt(n) | t(df=n-1) |
| one proportion | phat | sqrt(phat(1-phat)/n) | normal approx |

> [!example] Routine computation {#ex:10-confidence-intervals-routine}
> **Problem.** A sample of n=36 has mean 72 and sample standard deviation 12. Build an approximate 95% t interval using t*=2.03.
>
> **Setup.** Use xbar +/- t* s/sqrt(n).
>
> **Steps.**
>
> 1. SE=12/sqrt(36)=2.
> 2. Margin=2.03*2=4.06.
> 3. Add and subtract from 72.
>
> **Answer.** The interval is (67.94, 76.06).
>
> **Check.** Because sigma is unknown, the t reference is appropriate.
> [!example] Diagnostic check {#ex:10-confidence-intervals-diagnostic}
> **Problem.** In a survey of 500 adults, 280 support a proposal. Find an approximate 95% CI using z*=1.96.
>
> **Setup.** phat=280/500=0.56 and SE=sqrt(0.56*0.44/500).
>
> **Steps.**
>
> 1. Compute SE approx 0.0222.
> 2. Margin=1.96*0.0222 approx 0.0435.
> 3. Add and subtract from 0.56.
>
> **Answer.** The interval is approximately (0.516, 0.604).
>
> **Check.** Expected successes and failures are both large.
> [!example] Assumption check before interval choice {#ex:10-confidence-intervals-assumption-check}
> **Problem.** A class of 18 students reports quiz times. The sample mean is 42 minutes, s=9, and a dotplot has one extreme high value. What interval issue must be resolved before using a t interval?
>
> **Setup.** The t interval for a mean assumes independent observations and a sampling distribution for the mean that is reasonably t-like.
>
> **Steps.**
>
> 1. Check whether the class is a sample from a broader target or the whole target group.
> 2. Inspect whether the extreme value is a data error or genuine skew.
> 3. For n=18, strong skew or an outlier can make the t reference unstable.
> 4. Consider a transformation, robust/bootstrap interval, or a narrower target statement.
>
> **Answer.** Do not mechanically report 42 +/- t* 9/sqrt(18) until design and outlier assumptions are resolved.
>
> **Check.** The obstacle is not computing SE; it is justifying the repeated-sampling procedure.

## Working Method

1. Identify the parameter.
2. Choose z, t, or another interval from model and design.
3. Compute estimate, SE, and critical value.
4. Check independence, sample size, normality, and design assumptions.
5. Interpret as a property of the procedure.

## Common Failure Mode

The common error is saying there is a 95% probability the fixed parameter lies in this particular interval. That is credible-interval language, not confidence-interval language.

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.
