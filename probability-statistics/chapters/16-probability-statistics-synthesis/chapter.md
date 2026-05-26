---
title: Probability Statistics Synthesis
status: tested
sources:
  - probability-statistics-repo-derived section 16
  - openstax-introductory-statistics-2e applied inference and reporting
  - probabilitycourse-web simulation routing
  - evans-rosenthal-probability-statistics inference boundary
kg_deps:
  def:probability-statistics-probability-statistics-synthesis: []
  def:probability-statistics-capstone-workflow:
    - def:probability-statistics-probability-statistics-synthesis
  def:probability-statistics-sensitivity-analysis:
    - def:probability-statistics-probability-statistics-synthesis
  thm:probability-statistics-probability-statistics-synthesis-test:
    - def:probability-statistics-probability-statistics-synthesis
    - def:probability-statistics-capstone-workflow
    - def:probability-statistics-sensitivity-analysis
exports:
  - def:probability-statistics-probability-statistics-synthesis
  - def:probability-statistics-capstone-workflow
  - def:probability-statistics-sensitivity-analysis
  - thm:probability-statistics-probability-statistics-synthesis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What does a full probability-statistics analysis look like when design,
visualization, estimation, testing, model checking, simulation, Bayesian
sensitivity, and reporting all have to agree?

## Objections

One objection says that a capstone only needs one confidence interval. Another
says that simulation and Bayesian checks duplicate classical inference. A third
says that model checks are optional once a calculation is significant.

## On The Contrary

Probability and statistics form a workflow. Each calculation inherits design
and model choices made earlier, so the final claim must show the whole chain.

## Main Answer

> [!def] Probability Statistics Synthesis {#def:probability-statistics-probability-statistics-synthesis}
> A probability-statistics workflow connects a probability model, data design, estimator, uncertainty calculation, model check, and report into one coherent analysis.

> [!def] Capstone Workflow {#def:probability-statistics-capstone-workflow}
> A capstone workflow starts with a real question, audits the data design, summarizes and visualizes the data, chooses models, computes inference, checks assumptions, and writes a limited conclusion.

> [!def] Sensitivity Analysis {#def:probability-statistics-sensitivity-analysis}
> Sensitivity analysis repeats a conclusion under reasonable alternate models, priors, or assumptions to see which claims are stable.

> [!thm] Capstone Coherence Test {#thm:probability-statistics-probability-statistics-synthesis-test}
> A synthesis solution is complete when every probability or statistical tool is justified by the previous modeling decision and the final claim includes design limits, descriptive evidence, uncertainty, model checks, sensitivity, and reporting language.
> [!proof]
> Design determines what data can say. Descriptive summaries reveal observed
> structure. Models turn that structure into estimators and reference
> distributions. Checks and sensitivity analysis test whether the conclusion is
> stable enough to report.

### Capstone Case

A campus dining team pilots a text reminder intended to increase weekly meal
plan use. Students are randomized within residence halls to reminder or control.
The primary outcome is whether a student used at least 10 meals during the week.
A secondary quantitative outcome is the number of meals used. The pilot records
these summaries:

| Group | n | used >=10 meals | mean meals | sd meals | missing outcome |
| --- | ---: | ---: | ---: | ---: | ---: |
| Control | 120 | 66 | 9.8 | 3.1 | 4 |
| Reminder | 118 | 80 | 11.0 | 3.4 | 3 |

Descriptive reading comes first. Control success is 66/120=0.550. Reminder
success is 80/118=0.678. A side-by-side bar chart should show the success-rate
difference. Box plots or histograms of meal counts should show whether means are
representative and whether spread differs by group. Missing outcomes are small
but must be reported.

#### Proportion Inference

The estimated success-rate difference is `0.678-0.550=0.128`, or 12.8
percentage points. A large-sample standard error for the difference is
`sqrt(0.678*0.322/118 + 0.550*0.450/120)=0.0625`. A 95% interval is
`0.128 +/- 1.96*0.0625`, or about `0.006` to `0.251`.

The two-sided z statistic for no difference is about `0.128/0.0625=2.05`,
giving p near 0.04. The test and interval tell the same story: evidence of an
increase, but with wide uncertainty.

#### Two-Sample Mean Check

For meal counts, the mean difference is `11.0-9.8=1.2` meals. The Welch-style
standard error is `sqrt(3.4^2/118+3.1^2/120)=0.421`, so `t=1.2/0.421=2.85`.
This supports a mean meal-use increase if randomization and measurement are
credible.

#### Goodness-Of-Fit And Model Checks

The binary model assumes each student contributes one independent Bernoulli
outcome within the randomized design. Hall-level clustering could weaken this,
so a better final analysis should check whether success rates differ strongly
by residence hall. For meal counts, inspect box plots and residual-style
grouped deviations. If reminder students have a much wider spread, a standard
equal-variance test is less defensible than Welch or a bootstrap.

A chi-square independence check can summarize the binary table:

| Group | success | not success |
| --- | ---: | ---: |
| Control | 66 | 54 |
| Reminder | 80 | 38 |

Expected count for control-success under independence is
`120*146/238=73.6`. The chi-square statistic is about 4.15 with 1 df, matching
the two-proportion conclusion at a similar level.

#### Simulation And Bootstrap

Simulation checks the sampling model. Under the null of equal success rates,
pool successes: `146/238=0.613`. Repeatedly simulate 120 control and 118
reminder Bernoulli outcomes with p=0.613, recording the difference each time.
The p-value is the fraction of simulated absolute differences at least 0.128.

A bootstrap check samples students with replacement within each randomized
group and recomputes the success-rate difference. If the bootstrap percentile
interval is similar to the analytic interval, the conclusion is less dependent
on the normal approximation.

#### Bayesian Sensitivity

Use independent weak priors `Beta(2,2)` for each group success probability.
Posterior control is `Beta(68,56)` and posterior reminder is `Beta(82,40)`.
Posterior means are `68/124=0.548` and `82/122=0.672`, close to the sample
proportions. The posterior mean difference is about 0.124. A stronger skeptical
prior centered near no effect would pull the difference toward 0; because n is
moderate, the direction should remain positive but the probability of a large
effect may change.

#### Power And Next Sample Size

The pilot interval is wide. If the team wants a future two-arm study to detect
an 8 percentage point increase near p=0.60 with 80% power at alpha=0.05, a
rough per-group calculation uses
`n per group approx 2*(1.96+0.84)^2*0.60*0.40/0.08^2`, about 588 per group.
The pilot is useful for direction and planning, not precise deployment sizing.

> [!example] Integrated inference {#ex:16-probability-statistics-synthesis-routine}
> **Problem.** Using the capstone table, estimate the reminder-control success-rate difference and give a 95% interval.
>
> **Setup.** Use independent two-proportion large-sample SE.
>
> **Steps.**
>
> 1. phatR=80/118=0.678 and phatC=66/120=0.550.
> 2. Difference=0.128.
> 3. SE=sqrt(0.678*0.322/118+0.550*0.450/120)=0.0625.
> 4. CI=0.128 +/- 1.96*0.0625=(0.006,0.251).
>
> **Answer.** Estimated increase is 12.8 percentage points, with 95% CI about 0.6 to 25.1 points.
>
> **Check.** The interval is positive but wide; the practical size is uncertain.

> [!example] Model-check and simulation plan {#ex:16-probability-statistics-synthesis-model-check}
> **Problem.** State two model checks and one simulation check for the capstone.
>
> **Setup.** Connect each check to an assumption.
>
> **Steps.**
>
> 1. Check hall-level success rates for clustering or randomization imbalance.
> 2. Use box plots for meal counts to inspect skew, outliers, and unequal spread.
> 3. Simulate Bernoulli assignments under pooled p=146/238 to approximate the null distribution of the success-rate difference.
>
> **Answer.** These checks audit independence, two-sample mean assumptions, and the normal approximation behind the proportion test.
>
> **Check.** A significant p-value does not remove the need to inspect assumptions.

> [!example] Final report {#ex:16-probability-statistics-synthesis-report}
> **Problem.** Write the final capstone conclusion.
>
> **Setup.** Include design, descriptive result, inference, checks, and limits.
>
> **Steps.**
>
> 1. Name the randomized pilot design.
> 2. Report success rates and meal-count means.
> 3. Report interval and p-value scale.
> 4. State missingness and model-check needs.
> 5. Limit the claim to the pilot population.
>
> **Answer.** In this randomized residence-hall pilot, reminder students had higher weekly meal-plan use than controls: 67.8% versus 55.0% reached at least 10 meals, an estimated increase of 12.8 percentage points (95% CI about 0.6 to 25.1). Mean meal counts were also higher by about 1.2 meals. The result supports a positive reminder effect in the pilot, but the interval is wide, missing outcomes must be disclosed, and hall-level clustering plus distributional checks should be reviewed before scaling.
>
> **Check.** The conclusion reports evidence and limits in the same paragraph.

## Working Method

1. Translate the real question into primary and secondary outcomes.
2. Audit randomization, sampling frame, missingness, and data scale.
3. Give descriptive summaries and visuals before inference.
4. Choose models and compute estimates, intervals, and tests.
5. Check assumptions with residuals, counts, plots, or simulation.
6. Compare analytic, bootstrap, and Bayesian sensitivity summaries.
7. Write a report that preserves design limits and practical uncertainty.

## Common Failure Mode

The common error is chaining correct formulas while dropping the design. The
capstone answer is not "p=0.04"; it is a bounded claim about a randomized pilot,
with observed effect size, uncertainty, diagnostics, and a next-study plan.

## Replies

To the first objection: one interval is not a capstone. To the second:
simulation and Bayesian checks test sensitivity, not duplication. To the third:
model checks decide whether the significant calculation deserves trust.
