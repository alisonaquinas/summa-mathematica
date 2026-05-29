---
title: Estimation And Detection
status: drafted
sources:
  - signal-processing-source-notes section-estimation-and-detection
kg_deps: []
exports:
  - def:signal-processing-estimation-and-detection
  - thm:signal-processing-estimation-and-detection
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Detection chooses among hypotheses; estimation infers unknown values. Matched filters, ML rules, and Wiener filters are optimal only relative to stated noise and signal models.

## Objections

One objection says the topic is only vocabulary. Another says formulas can be used before hypotheses. A third says boundary cases can be repaired after the calculation.

## On The Contrary

A signal-processing method is valid only after the signal model, system model, units, and failure mode are explicit.

## Main Answer

> [!def] Estimation And Detection Core Object {#def:signal-processing-estimation-and-detection}
> Detection chooses among hypotheses; estimation infers unknown values. Matched filters, ML rules, and Wiener filters are optimal only relative to stated noise and signal models.

> [!thm] Estimation And Detection Working Test {#thm:signal-processing-estimation-and-detection}
> A problem belongs in this chapter when the solution changes if one of the chapter targets is removed. The route is model, compute, verify, then state the design tradeoff or boundary case.
> [!proof]
> The test follows from dependency: load-bearing signal objects change admissible inputs, legal transformations, and interpretation of the answer.

Source alignment: clean-room synthesis from `docs/signal-processing-source-notes.md` and the local `sources/signal-processing/` boundary map. Restricted source prose was not copied.

### Load-Bearing Objects

> [!def] Matched Filters {#def:09-estimation-and-detection:1}
> `matched filters` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Ml Detection {#def:09-estimation-and-detection:2}
> `ML detection` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Wiener Filters {#def:09-estimation-and-detection:3}
> `Wiener filters` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

### Theorem Shelf

> [!thm] Matched Filters Test {#thm:09-estimation-and-detection:1}
> A valid use of `matched filters` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Ml Detection Test {#thm:09-estimation-and-detection:2}
> A valid use of `ML detection` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Wiener Filters Test {#thm:09-estimation-and-detection:3}
> A valid use of `Wiener filters` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

### Proof And Design Architecture

- Write the observation model first; decide whether output is a decision or estimate; check priors, covariance, timing, and cost before claiming optimality.
- Declare indexing, units, and finite-record convention.
- Run one numeric trace to catch scaling or support errors.
- State what would make the answer fail.

## Worked Examples

> [!example] Detect `+A` versus `-A` in equal-prior zero-mean Gaussian noise. {#ex:09-binary}
> **Problem.** Detect `+A` versus `-A` in equal-prior zero-mean Gaussian noise.
>
> **Setup.** Scalar observation `r=s+w`.
>
> **Steps.**
> 1. ML chooses the closer signal.
> 2. Boundary midpoint is `0`.
> 3. Choose `+A` when `r>0`, otherwise `-A`.
>
> **Answer.** The detector is a sign test.
>
> **Check.** Unequal priors shift threshold.

> [!example] Choose between `s0=[1,1,0]` and `s1=[0,1,1]` for `r=[0.8,1.0,0.2]`. {#ex:09-matched}
> **Problem.** Choose between `s0=[1,1,0]` and `s1=[0,1,1]` for `r=[0.8,1.0,0.2]`.
>
> **Setup.** Equal priors, white noise, equal energies.
>
> **Steps.**
> 1. `<r,s0>=1.8`.
> 2. `<r,s1>=1.2`.
> 3. Larger matched-filter output is for `s0`.
>
> **Answer.** Decide `s0`.
>
> **Check.** Different energies need an energy penalty.

> [!example] Estimate `x` from `y=x+v` with independent variances. {#ex:09-wiener}
> **Problem.** Estimate `x` from `y=x+v` with independent variances.
>
> **Setup.** Use linear estimator `a y`.
>
> **Steps.**
> 1. Orthogonality gives `aE[y^2]=E[xy]`.
> 2. `E[xy]=sigma_x^2`; `E[y^2]=sigma_x^2+sigma_v^2`.
> 3. Solve for `a`.
>
> **Answer.** `hat x=(sigma_x^2/(sigma_x^2+sigma_v^2))y`.
>
> **Check.** High noise shrinks the estimate toward zero.

## Edge Cases And Repairs

Optimality claims are model-local. A matched filter is not universally optimal.

## Verification Lab

- Write the observation model first; decide whether output is a decision or estimate; check priors, covariance, timing, and cost before claiming optimality.
- Check normalization, units, and boundary convention.
- Compare the answer with a nonexample.
- Explain what design choice was made.

## Practice Prompts

- Find ML threshold for scalar signals `0` and `2` with equal priors.
- Why does colored noise change a matched filter?
- Derive scalar Wiener coefficient for `y=x+v`.
- Diagnose: largest correlation always gives ML decision.

## Common Failure Mode

The common failure is to apply a recognizable formula before proving the problem satisfies that formula's model. Repair it by writing model, units, hypotheses, computation, and boundary check in that order.

## Replies

To the first objection: vocabulary is not enough; the object must constrain the calculation. To the second: formulas inherit hypotheses. To the third: boundary cases are part of the answer.
