---
title: Information Theory Synthesis
status: tested
sources:
  - information-theory-repo-derived §12
kg_deps:
  def:information-theory-information-theory-synthesis: []
  thm:information-theory-information-theory-synthesis-test:
    - def:information-theory-information-theory-synthesis
exports:
  - def:information-theory-information-theory-synthesis
  - thm:information-theory-information-theory-synthesis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do entropy, coding, channels, typicality, and learning links fit into one map?

## Objections

One objection says formulas can be used as recipes. A second says examples can
skip model assumptions because the notation is familiar. A third says
operational meaning can wait until after computation.

## On The Contrary

The same formula can serve different operational problems, so problem type comes first.

## Main Answer

> [!def] Information Theory Synthesis {#def:information-theory-information-theory-synthesis}
> Information-theory synthesis classifies the operational problem, then selects the matching entropy, divergence, mutual-information, rate-distortion, or rate-region calculation.

> [!thm] Information Theory Synthesis Completion Test {#thm:information-theory-information-theory-synthesis-test}
> A synthesis answer must classify the problem type, state quantities and prerequisites, compute a diagnostic value, and interpret it without switching models silently.
> [!proof]
> Information-theory quantities are functions of stated probability models.
> Once the model, units, and operational question are fixed, the formula has a
> determinate meaning. If one is missing, the same symbols can answer a
> different problem.

Load-bearing ideas:

- dependency graph
- formula table
- source vs channel coding
- typicality roles
- rate-distortion vs capacity
- network regions
- learning bridges
- mixed diagnosis

Core formulas:

- `lossless rate >= H(X)`
- `channel rate <= max I(X;Y)`
- `BSC capacity C=1-H_2(p)`
- `R(D)=min I(X;Xhat)`
- `Slepian-Wolf lower region`
- `MAC upper region`

Exact source representation uses entropy and source coding. Noisy communication uses channel models, MI, capacity, and codes. Approximate reconstruction uses rate-distortion.

Typicality is proof glue for source and channel coding. KL and cross-entropy support model comparison. Network problems require tuple checks.

Do not cross from capacity to rate-distortion, or from log loss to channel coding, unless the operational model changes explicitly.

## Worked Computations

> [!example] A fair bit source is sent over BSC(0.1). Can uncoded one bit/use be reliable asymptotically? {#ex:12-information-theory-synthesis-mixed}
> **Setup.** Compare source rate with channel capacity.
>
> **Steps.**
>
> 1. Source entropy is 1 bit/symbol.
> 1. BSC capacity is about 0.531 bits/use.
>
> **Answer.** No, one channel use per source bit is above capacity.
>
> **Check.** This is a channel-coding conclusion.
> [!example] Minimum bits for sensor values with mean-square error D. Which theory applies? {#ex:12-information-theory-synthesis-route}
> **Setup.** Approximate reconstruction means rate-distortion.
>
> **Steps.**
>
> 1. State source law and distortion.
> 1. If Gaussian, use (1/2)log_2(sigma^2/D).
>
> **Answer.** Use rate-distortion, not capacity.
>
> **Check.** Capacity needs a noisy channel model.

## Practice Set

> [!exercise] Routine {#exr:12-information-theory-synthesis-routine}
> Classify: compute P(Y=1) for BSC input law.
>
> [!solution] {#sol:12-information-theory-synthesis-routine}
> Channel models, using p(y)=sum_x p(x)W(y|x).
> [!exercise] Conceptual {#exr:12-information-theory-synthesis-conceptual}
> Why do H(X) and C have opposite inequality directions?
>
> [!solution] {#sol:12-information-theory-synthesis-conceptual}
> Source coding needs rate at least entropy; channel coding needs rate at most capacity.
> [!exercise] Derivation {#exr:12-information-theory-synthesis-derivation}
> Source H=0.4 over BEC(0.25), one channel use per symbol. First-order allowed?
>
> [!solution] {#sol:12-information-theory-synthesis-derivation}
> Capacity is 0.75, so 0.4<0.75 is not ruled out.
> [!exercise] Synthesis {#exr:12-information-theory-synthesis-synthesis}
> Slepian-Wolf pair passes individual bounds but fails sum bound. Conclusion?
>
> [!solution] {#sol:12-information-theory-synthesis-synthesis}
> Infeasible; all region inequalities must hold.
> [!exercise] Error Diagnosis {#exr:12-information-theory-synthesis-error-diagnosis}
> A solution uses cross-entropy to compute channel capacity. Diagnose.
>
> [!solution] {#sol:12-information-theory-synthesis-error-diagnosis}
> Capacity requires maximizing mutual information for a channel; cross-entropy compares model laws.

## Working Method

1. Name the operational problem: source description, channel transmission,
   lossy reconstruction, distributed coding, model comparison, or synthesis.
1. State the random variables, alphabets, distributions, and constraints.
1. Choose the formula whose hypotheses match the stated model.
1. Compute in fixed units, usually bits unless another base is stated.
1. Interpret the number as a rate, uncertainty, divergence, distortion
   tradeoff, or region membership statement.

## Common Failure Mode

The common failure is using a familiar symbol without its model. The repair is
to write the distribution, conditioning, units, and operational question before
substituting numbers.

## Replies

To the first objection: formulas are compact only after the model is stated. To
the second: examples teach when they include the distribution and check. To the
third: operational meaning is part of the theorem, not commentary added at the
end.
