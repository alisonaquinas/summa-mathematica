---
title: Responsible Ml
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis
  - docs/machine-learning-source-notes.md
  - docs/machine-learning-cross-index.md
  - MML Ch 8
  - Goodfellow Deep Learning practical methodology
kg_deps:
  def:machine-learning-responsible-ml:
    - def:machine-learning-evaluation
  thm:machine-learning-responsible-ml-test:
    - def:machine-learning-responsible-ml
exports:
  - def:machine-learning-responsible-ml
  - thm:machine-learning-responsible-ml-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can responsibility be made measurable in an ML workflow?

## Answer

> [!def] Machine Learning Responsible Ml {#def:machine-learning-responsible-ml}
> Responsible ML treats model behavior as a set of measurable constraints and review duties: subgroup performance, fairness criteria, privacy, robustness, security, shift monitoring, documentation, and human impact.

Evaluation must be sliced by relevant groups. For a loan model, false-negative rate by group is:

$$
\mathrm{FNR}_g={FN_g\over FN_g+TP_g}.
$$

Equal opportunity asks recall or true-positive rate to be similar across groups. Demographic parity asks positive prediction rates to be similar. These criteria can conflict with calibration and business constraints; the report must name the chosen criterion and why it fits the use case.

Responsibility also includes data consent, minimization, robustness to perturbations, privacy risk, monitoring for distribution shift, and documentation through model cards or datasheets.

> [!thm] Machine Learning Responsible Ml Test {#thm:machine-learning-responsible-ml-test}
> A responsible-ML review is complete only when it states affected parties, deployment decision, subgroup metrics, fairness criterion, privacy/robustness risks, monitoring plan, and escalation rule.
> [!proof]
> Harm happens in deployment, not in an aggregate metric alone. Subgroup and operational checks connect model behavior to the people and decisions affected.

> [!example] Subgroup recall audit {#ex:15-responsible-ml-routine}
> **Problem.** Group A has TP=80, FN=20. Group B has TP=45, FN=45. Compare recall.
>
> **Setup.** Recall is $TP/(TP+FN)$.
>
> **Steps.**
> 1. Group A recall is $80/(80+20)=0.80$.
> 2. Group B recall is $45/(45+45)=0.50$.
> 3. Gap is $0.30$.
>
> **Answer.** The model finds positives much less often in Group B.
>
> **Check.** Aggregate recall could hide this gap if Group A is larger.

> [!example] Deployment diagnostic {#ex:15-responsible-ml-diagnostic}
> **Problem.** A resume-screening model performs well overall but uses ZIP code and has low recall for one protected subgroup.
>
> **Setup.** ZIP code may proxy socioeconomic or demographic variables.
>
> **Steps.**
> 1. Run subgroup metrics and feature review.
> 2. Test alternatives without proxy features.
> 3. Add human review, documentation, monitoring, or stop deployment if harm remains.
>
> **Answer.** The model needs mitigation before use.
>
> **Check.** High average accuracy is not a defense against measurable subgroup harm.

## Review Checklist

1. Define deployment decision and affected parties.
2. Audit data provenance and consent.
3. Compute subgroup metrics and uncertainty.
4. State fairness criterion and trade-offs.
5. Test robustness, privacy, and shift.
6. Document limits, owner, and rollback path.

## Common Failure Mode

The common failure is treating ethics as prose after model selection. Repair by adding measurable constraints before training and blocking deployment when constraints fail.
