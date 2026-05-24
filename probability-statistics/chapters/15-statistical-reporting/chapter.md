---
title: Statistical Reporting
status: tested
sources:
  - probability-statistics-repo-derived section 15
kg_deps:
  def:probability-statistics-statistical-reporting: []
  thm:probability-statistics-statistical-reporting-test:
    - def:probability-statistics-statistical-reporting
exports:
  - def:probability-statistics-statistical-reporting
  - thm:probability-statistics-statistical-reporting-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use statistical reporting to solve probability and
statistics problems without reducing the topic to a formula label?

## Objections

One objection says that the chapter title already identifies the method.
Another says that numerical examples are secondary to the rule. A third says
that assumptions can be checked after the calculation.

## On The Contrary

Probability and statistics are model-dependent. A calculation teaches only when
the random mechanism, assumptions, computation, and interpretation are visible.

## Main Answer

> [!def] Probability Statistics Statistical Reporting {#def:probability-statistics-statistical-reporting}
> Statistical reporting translates an analysis into claims that preserve design, model, uncertainty, effect size, assumptions, and limitations.

> [!thm] Probability Statistics Statistical Reporting Test {#thm:probability-statistics-statistical-reporting-test}
> A statistical report is complete when it says where data came from, what was estimated or tested, how uncertainty was quantified, what assumptions were checked, and what claims are not justified.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

The load-bearing ideas are:

- data source
- design
- assumptions
- uncertainty
- effect size
- intervals
- p-values
- plots
- limitations

A report should start with data generation, not the p-value. Sampling, assignment, missingness, and measurement define what the analysis can mean.

Numerical results need scale. Report estimates with units, intervals, and sample sizes. A tiny p-value for a trivial effect can be practically unimportant.

Plots are evidence, not decoration. Histograms, scatterplots, residual plots, and interval plots show shape, outliers, model fit, and uncertainty that a single summary hides.

Useful formulas and checks:

- $estimate +/- uncertainty statement$
- $effect size = estimate in context-relevant units$
- $p-value interpreted under H0 and model assumptions$

A compact teaching table:

| Report element | Example sentence |
| --- | --- |
| design | The 240 patients were randomly assigned within clinic. |
| estimate | The treatment group mean was 4.2 points lower. |
| uncertainty | 95% CI: 1.1 to 7.3 points lower. |
| limitation | Follow-up lasted only eight weeks. |

> [!example] Routine computation {#ex:15-statistical-reporting-routine}
> **Problem.** Rewrite: p=0.01, so the program works. The randomized study of 120 students found a mean gain difference of 3.4 points with 95% CI (0.8,6.0).
>
> **Setup.** Include design, effect size, interval, and causal scope.
>
> **Steps.**
>
> 1. Name the randomized comparison.
> 2. Report the estimated effect in points.
> 3. Report the confidence interval.
> 4. State scope rather than proof.
>
> **Answer.** In this randomized study of 120 students, the program increased mean score by an estimated 3.4 points versus control (95% CI 0.8 to 6.0; p=0.01), within the study setting.
>
> **Check.** The rewrite reports magnitude and uncertainty, not only significance.
> [!example] Diagnostic check {#ex:15-statistical-reporting-diagnostic}
> **Problem.** A survey report omits response rate and sampling frame. Why does that matter?
>
> **Setup.** Generalization depends on who could be sampled and who responded.
>
> **Steps.**
>
> 1. Missing frame prevents checking coverage.
> 2. Missing response rate prevents judging nonresponse bias.
> 3. Sample size alone cannot repair these omissions.
>
> **Answer.** The report should disclose frame, recruitment, response rate, weighting, and likely nonresponse direction before population claims.
>
> **Check.** This is a reporting failure even if computations are correct.

## Working Method

1. State question, data source, and design.
2. Summarize variables and missingness.
3. Report estimates with units and uncertainty.
4. Include model checks or visual evidence.
5. Separate statistical, practical, and causal claims.

## Common Failure Mode

The common error is presenting p-values as final answers. Reports need effect sizes, intervals, assumptions, and limitations.

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.
