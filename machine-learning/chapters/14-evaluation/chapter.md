---
title: Evaluation
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis; detailed alignment references are in source-map.md
kg_deps:
  def:machine-learning-evaluation:
    - def:machine-learning-loss-and-risk
    - def:machine-learning-classification
  thm:machine-learning-evaluation-test:
    - def:machine-learning-evaluation
exports:
  - def:machine-learning-evaluation
  - thm:machine-learning-evaluation-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should model performance be measured without leaking information or overstating certainty?

## Answer

> [!def] Machine Learning Evaluation {#def:machine-learning-evaluation}
> Evaluation estimates how a trained model will perform on future data. It requires a split protocol, task metric, baseline, leakage check, uncertainty estimate, and model-selection rule.

Use training data to fit parameters, validation data to tune choices, and test data once for final reporting. Cross-validation repeats this when data are limited. Leakage occurs when training uses information unavailable at prediction time or information from validation/test examples.

For regression:

$$
\mathrm{RMSE}=\sqrt{{1\over n}\sum_i(\hat y_i-y_i)^2}.
$$

For probabilistic classification, calibration asks whether events predicted with probability $0.8$ happen about $80\%$ of the time. For a test accuracy $\hat p$ on $n$ iid cases, a rough standard error is:

$$
\mathrm{SE}\approx \sqrt{\hat p(1-\hat p)/n}.
$$

> [!thm] Machine Learning Evaluation Test {#thm:machine-learning-evaluation-test}
> An evaluation report is complete only when it states split construction, metric formulas, baseline comparison, leakage audit, uncertainty, and selection path.
> [!proof]
> Metrics without split context can be contaminated. Point estimates without uncertainty can overstate small differences. Baselines and selection path make the reported number interpretable.

> [!example] Accuracy uncertainty {#ex:14-evaluation-routine}
> **Problem.** A classifier gets 84 correct on 100 test examples. Estimate accuracy and a rough two-standard-error interval.
>
> **Setup.** $\hat p=0.84$, $n=100$.
>
> **Steps.**
> 1. Accuracy is $0.84$.
> 2. SE is $\sqrt{0.84(0.16)/100}\approx0.0367$.
> 3. Two-SE interval is about $0.84\pm0.073$.
>
> **Answer.** Report about $84\%$ accuracy, with rough interval $76.7\%$ to $91.3\%$.
>
> **Check.** A competing model at $86\%$ is not clearly better from this test alone.

> [!example] Leakage diagnostic {#ex:14-evaluation-diagnostic}
> **Problem.** A hospital readmission model uses "billing code assigned after readmission" as a feature.
>
> **Setup.** The feature is unavailable at prediction time.
>
> **Steps.**
> 1. Identify prediction time.
> 2. Remove future-derived columns.
> 3. Rebuild splits by patient or time if records repeat.
>
> **Answer.** The original evaluation is leaked and too optimistic.
>
> **Check.** A valid feature must be available when the decision is made.


> [!example] Cross-validation mean and uncertainty {#ex:14-evaluation-cross-validation}
> **Problem.** Five validation folds have accuracies $0.78,0.80,0.79,0.83,0.75$. Report the cross-validation mean and the main caution.
>
> **Setup.** Average fold metrics after using the same model-selection protocol in each fold.
>
> **Steps.**
> 1. The mean is $(0.78+0.80+0.79+0.83+0.75)/5=0.79$.
> 2. The spread is nontrivial: best fold is $0.83$, worst fold is $0.75$.
> 3. Use the mean for selection, but keep an untouched test set for final reporting.
>
> **Answer.** Cross-validation estimates validation accuracy around $0.79$ with visible fold variability.
>
> **Check.** Cross-validation is not permission to tune on the final test set.

## Working Method

1. Freeze data split before tuning.
2. Choose metric tied to task cost.
3. Compare to simple and previous baselines.
4. Audit leakage and distribution mismatch.
5. Report uncertainty and selection process.

## Common Failure Mode

The common failure is selecting many models on the test set. Repair by moving selection to validation and using test once.
