---
title: Statistical Reporting
status: tested
sources:
  - probability-statistics-repo-derived section 15
  - openstax-introductory-statistics-2e descriptive statistics and reporting
kg_deps:
  def:probability-statistics-statistical-reporting: []
  def:probability-statistics-descriptive-visualization:
    - def:probability-statistics-statistical-reporting
  def:probability-statistics-model-checking-report:
    - def:probability-statistics-statistical-reporting
  thm:probability-statistics-statistical-reporting-test:
    - def:probability-statistics-statistical-reporting
    - def:probability-statistics-descriptive-visualization
    - def:probability-statistics-model-checking-report
exports:
  - def:probability-statistics-statistical-reporting
  - def:probability-statistics-descriptive-visualization
  - def:probability-statistics-model-checking-report
  - thm:probability-statistics-statistical-reporting-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should statistical results be reported so that a reader sees the data,
uncertainty, model checks, and limits instead of only a final p-value?

## Objections

One objection says that a report should be short, so a p-value and conclusion
are enough. Another says that plots are decorative. A third says that
limitations weaken the result and should be minimized.

## On The Contrary

Statistical claims depend on design and model assumptions. Reporting must show
the evidence path, not only the last arithmetic step.

## Main Answer

> [!def] Statistical Reporting {#def:probability-statistics-statistical-reporting}
> Statistical reporting communicates the question, data design, summaries, model, uncertainty, diagnostics, conclusion, and limits in a way that lets the reader audit the claim.

> [!def] Descriptive Visualization {#def:probability-statistics-descriptive-visualization}
> Descriptive visualization pairs numerical summaries with plots that reveal center, spread, shape, outliers, groups, and relationships before formal inference.

> [!def] Model-Checking Report {#def:probability-statistics-model-checking-report}
> A model-checking report states which assumptions were checked, what evidence was used, and how violations change the conclusion.

> [!thm] Complete Statistical Report Test {#thm:probability-statistics-statistical-reporting-test}
> A report is complete when it states the data-generating process, gives descriptive summaries and visuals, reports effect size and uncertainty, checks model assumptions, and separates statistical evidence from practical or causal claims.
> [!proof]
> Descriptions show what was observed. Inference shows how variable the
> estimate would be under a model. Diagnostics show whether that model is
> credible. Limitations identify which conclusions do and do not follow.

Begin with descriptive statistics. For one quantitative variable, report n,
missing count, mean or median, spread, and a plot such as a histogram or box
plot. For grouped data, report each group separately before comparing groups.
For paired or relational data, show differences or a scatterplot.

Common report elements:

| Element | Purpose | Example wording |
| --- | --- | --- |
| design | tells what population claims can reach | "random sample from registered users" |
| missingness | shows data loss | "8 of 240 records lacked the outcome" |
| descriptive summary | shows observed scale and variation | "median 12, IQR 7 to 18" |
| visual | reveals shape or relationship | "right-skewed histogram" |
| estimate | states effect size | "difference in means 3.1 points" |
| uncertainty | quantifies sampling error | "95% CI 0.8 to 5.4" |
| model check | audits assumptions | "residual plot showed no strong curve" |
| limitation | blocks overclaiming | "observational design cannot prove causation" |

Plots are not decorations. A histogram can show skew that makes a mean less
representative. A box plot can reveal group spread differences. A scatterplot
can reveal curvature or an outlier. A residual plot can show model failure even
when a coefficient is significant.

> [!example] Descriptive report table {#ex:15-statistical-reporting-descriptive}
> **Problem.** A study records wait times in minutes for 12 customers: 4, 5, 6, 6, 7, 8, 8, 9, 12, 15, 22, 31. Draft the descriptive part.
>
> **Setup.** Use center, spread, and shape.
>
> **Steps.**
>
> 1. n=12 and no missing values are reported.
> 2. Mean=11.1 minutes; median=(8+8)/2=8 minutes.
> 3. The high values 22 and 31 make the mean exceed the median.
> 4. A histogram or box plot should show right skew.
>
> **Answer.** "Wait times were right-skewed (n=12, median 8 minutes, mean 11.1 minutes), with two long waits above 20 minutes."
>
> **Check.** The median is more representative than the mean for a skewed service-time summary.

> [!example] Full applied report {#ex:15-statistical-reporting-report}
> **Problem.** A randomized pilot compares reminder messages. Control has n=80, mean completion 62%, and treatment has n=82, mean completion 70%. A 95% CI for treatment minus control is 0.01 to 0.15.
>
> **Setup.** Report design, effect, uncertainty, and limits.
>
> **Steps.**
>
> 1. Name the randomized design.
> 2. State descriptive group summaries.
> 3. Report effect size: 8 percentage points.
> 4. Report uncertainty: 1 to 15 percentage points.
> 5. State limits: pilot sample and short follow-up.
>
> **Answer.** "In this randomized pilot, completion was 62% in control and 70% with reminders, an estimated increase of 8 percentage points (95% CI 1 to 15). The result supports a short-term reminder effect in this pilot population, but larger follow-up is needed before general deployment."
>
> **Check.** The report includes effect size and uncertainty, not only whether p<0.05.

> [!example] Model-check paragraph {#ex:15-statistical-reporting-model-check}
> **Problem.** A regression slope is significant, but residuals grow wider as fitted values increase. How should the report mention this?
>
> **Setup.** Separate coefficient evidence from model concern.
>
> **Steps.**
>
> 1. State the detected residual pattern.
> 2. Explain that constant-spread assumptions are questionable.
> 3. Avoid overstating precision.
> 4. Suggest robust SEs, transformation, or a different model as follow-up.
>
> **Answer.** "The fitted slope was positive, but residual spread increased with fitted values, so standard-error-based intervals may be too optimistic. We report the association as exploratory pending a variance-stabilizing or robust analysis."
>
> **Check.** Diagnostics change the strength of the claim even when the coefficient is significant.

## Working Method

1. Start with the question and design.
2. Show descriptive statistics and at least one appropriate visual summary.
3. Report the estimate in natural units before the test result.
4. Add confidence interval, p-value, or posterior summary as appropriate.
5. State model checks, sensitivity checks, missingness, and limitations.

## Common Failure Mode

The common error is a report that says only "significant" or "not
significant." A reader needs the size of the effect, uncertainty, assumptions,
and scope to know what the result means.

## Replies

To the first objection: short reports can still include design, effect size,
uncertainty, and limits. To the second: plots reveal patterns that formulas can
hide. To the third: limitations make the conclusion honest and usable.
