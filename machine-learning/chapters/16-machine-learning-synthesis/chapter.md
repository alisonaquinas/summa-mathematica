---
title: Machine Learning Synthesis
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis; detailed alignment references are in source-map.md
kg_deps:
  def:machine-learning-machine-learning-synthesis:
    - def:machine-learning-supervised-learning
    - def:machine-learning-loss-and-risk
    - def:machine-learning-linear-models
    - def:machine-learning-optimization
    - def:machine-learning-regularization
    - def:machine-learning-classification
    - def:machine-learning-kernels
    - def:machine-learning-trees-and-ensembles
    - def:machine-learning-neural-networks
    - def:machine-learning-representation-learning
    - def:machine-learning-probabilistic-models
    - def:machine-learning-unsupervised-learning
    - def:machine-learning-generative-models
    - def:machine-learning-evaluation
    - def:machine-learning-responsible-ml
  thm:machine-learning-machine-learning-synthesis-test:
    - def:machine-learning-machine-learning-synthesis
exports:
  - def:machine-learning-machine-learning-synthesis
  - thm:machine-learning-machine-learning-synthesis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do the chapters combine into an end-to-end ML workflow?

## Answer

> [!def] Machine Learning Synthesis {#def:machine-learning-machine-learning-synthesis}
> Machine-learning synthesis is the disciplined workflow that turns a prediction or discovery goal into data specification, baseline, model-family choice, training objective, optimization, regularization, evaluation, risk review, and monitoring.

The five source lanes give the decision map. Use linear models when explicit features and interpretability are central. Use kernels when similarity and margins matter but explicit nonlinear features are inconvenient. Use probabilistic models when uncertainty, latent variables, or posterior reasoning are load-bearing. Use optimization/generalization tools when model family is fixed but fitting, regularization, or validation is failing. Use deep learning when learned representations and scalable differentiable models are justified by data and task structure.

Capstone protocol:

1. Define prediction time, $x$, $y$, and forbidden leakage.
2. Choose baseline and metric.
3. Start with the simplest model that can expose failure.
4. Train with documented objective and optimizer.
5. Tune with validation only.
6. Evaluate once on test with uncertainty.
7. Review subgroup, privacy, robustness, and deployment risks.
8. Monitor data shift and performance after release.

> [!thm] Machine Learning Synthesis Test {#thm:machine-learning-machine-learning-synthesis-test}
> An end-to-end ML solution is complete only when every modeling choice can be traced to the data object, loss, validation evidence, source lane, and deployment constraint.
> [!proof]
> ML failures usually come from mismatched assumptions across stages: wrong target, wrong metric, leaked evaluation, overfit selection, or unreviewed deployment harm. Traceability catches those mismatches.

> [!example] Model-family decision {#ex:16-machine-learning-synthesis-routine}
> **Problem.** A tabular credit-risk task has 20 interpretable features, 50,000 labeled examples, class imbalance, and a requirement to explain adverse decisions.
>
> **Setup.** The task is supervised binary classification with high governance demand.
>
> **Steps.**
> 1. Use majority and logistic-regression baselines.
> 2. Compare regularized linear model, tree ensemble, and calibrated probabilities.
> 3. Evaluate precision/recall, subgroup metrics, calibration, and explanation quality.
>
> **Answer.** Start with regularized logistic regression; test tree ensemble only if it improves validation metrics without breaking explanation and fairness constraints.
>
> **Check.** A deep model is not automatically justified by dataset size when governance and tabular structure dominate.

> [!example] Workflow diagnostic {#ex:16-machine-learning-synthesis-diagnostic}
> **Problem.** A team reports 99 percent test accuracy after trying 80 feature sets and selecting the best test result.
>
> **Setup.** Test data was used for model selection.
>
> **Steps.**
> 1. Mark the reported test score as contaminated.
> 2. Create a validation protocol for feature/model selection.
> 3. Evaluate once on a new untouched test set if possible.
>
> **Answer.** The result is not credible as final generalization evidence.
>
> **Check.** The issue is workflow leakage, not the accuracy formula.


## Full Capstone Pattern

A complete capstone joins the book's lanes in one chain:

1. Supervised-learning contract: define $x$, $y$, prediction time, and forbidden information.
2. Loss/risk: choose the training loss and the reporting metric separately if needed.
3. Baseline: compare against majority, mean, or simple linear baseline before complex models.
4. Model routing: use linear, kernel, probabilistic, tree/ensemble, or neural methods because a data property demands it.
5. Optimization: state objective, optimizer, stopping rule, and failure diagnostics.
6. Regularization: tune capacity on validation evidence only.
7. Evaluation: reserve test evidence, quantify uncertainty, and check calibration or subgroup performance when relevant.
8. Responsibility: document privacy, robustness, fairness, human review, and monitoring triggers.

> [!example] End-to-end capstone audit {#ex:16-machine-learning-synthesis-capstone}
> **Problem.** A clinic wants to predict 30-day readmission from visits, labs, medications, and discharge notes. It has 80,000 historical stays, repeated patients, class imbalance, and a deployment rule that nurses review high-risk cases.
>
> **Setup.** The prediction time is discharge. Future visits and post-discharge outcomes are forbidden features.
>
> **Steps.**
> 1. Split by patient, not by row, to avoid the same patient appearing in train and test.
> 2. Start with regularized logistic regression on structured features and a documented majority/risk-score baseline.
> 3. Compare a tree ensemble for nonlinear interactions and a text representation only if validation lift survives calibration checks.
> 4. Optimize cross-entropy but report recall at the nurse-capacity threshold, calibration, subgroup recall, and uncertainty.
> 5. Add privacy review for notes, robustness checks for coding shifts, and monitoring for readmission-rate drift.
>
> **Answer.** The first credible model is not the most complex one; it is the simplest model that passes leakage, validation, calibration, subgroup, and workflow constraints.
>
> **Check.** The capstone fails if it reports accuracy without patient-level splitting, threshold choice, and deployment review.

## Handoffs

- Linear, kernel, probabilistic, optimization, and deep-learning lanes answer different bottlenecks.
- Evaluation must precede responsible-ML claims.
- Monitoring belongs to deployment, but ML mathematics still defines what must be monitored.

## Common Failure Mode

The common failure is jumping to a fashionable model before writing the data/loss/evaluation contract. Repair by completing the capstone protocol before training.
