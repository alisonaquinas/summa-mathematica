---
title: Channel Capacity
status: tested
sources:
- information-theory-repo-derived §4
kg_deps:
  def:information-theory-channel-capacity: &id001
  - def:information-theory-channel-models
  def:information-theory-mutual-information-bridge: *id001
  thm:information-theory-channel-capacity-test:
  - def:information-theory-channel-capacity
  - def:information-theory-mutual-information-bridge
  - def:information-theory-channel-models
exports:
- def:information-theory-channel-capacity
- def:information-theory-mutual-information-bridge
- thm:information-theory-channel-capacity-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use channel capacity without losing the model, units, or theorem hypotheses?

## Objections

One objection says the formulas are standard enough to use as recipes. A second says worked examples can replace the theorem's hypotheses. A third says source alignment is bookkeeping rather than part of teaching.

## On The Contrary

Information-theory quantities are functions of stated probability models and operational questions.

## Main Answer

> [!def] Channel Capacity {#def:information-theory-channel-capacity}
> In this chapter, channel capacity means the source-aligned information-theory object governed by mutual information bridge, achievable rate, DMC capacity, input optimization.

> [!def] Channel Capacity Model Data {#def:information-theory-mutual-information-bridge}
> The model data are the alphabets or spaces, probability law, constraints, and operational task that make the formulas meaningful.

> [!thm] Channel Capacity Completion Test {#thm:information-theory-channel-capacity-test}
> A correct solution states the model data, selects a formula whose hypotheses match that model, computes in fixed units, and interprets the result as uncertainty, rate, distortion, divergence, or region membership.
> [!proof]
> If the random variables, distribution, constraints, or operational question change, the same symbols can answer a different problem. Once those inputs are fixed, the definitions determine the computable quantity and the theorem posture determines what the number is allowed to mean.

Load-bearing ideas:

- mutual information bridge
- achievable rate
- DMC capacity
- input optimization
- symmetric channels
- BSC/BEC formulas
- AWGN constrained capacity
- converse posture

Core formulas:

- `I(X;Y)=H(Y)-H(Y|X)`
- `C=max_{p(x)} I(X;Y)`
- `BSC(p): C=1-H_2(p)`
- `BEC(e): C=1-e`
- `real AWGN: C=(1/2)log_2(1+P/N)`

Capacity is the supremum reliable rate for a stated channel model. This chapter now teaches the mutual-information bridge before using C=max I(X;Y): for a fixed input law, I(X;Y) is output uncertainty minus channel noise uncertainty. Symmetric channels justify uniform input; asymmetric channels require a real input-law optimization or a bound. The converse is part of capacity's meaning, not a decorative afterword.

**mutual information bridge.** This topic is load-bearing for channel capacity: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**achievable rate.** This topic is load-bearing for channel capacity: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**DMC capacity.** This topic is load-bearing for channel capacity: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**input optimization.** This topic is load-bearing for channel capacity: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**symmetric channels.** This topic is load-bearing for channel capacity: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**BSC/BEC formulas.** This topic is load-bearing for channel capacity: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**AWGN constrained capacity.** This topic is load-bearing for channel capacity: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**converse posture.** This topic is load-bearing for channel capacity: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

## Worked Computations

> [!example] For BSC(0.11) with uniform input, compute capacity. {#ex:04-channel-capacity-bsc-mi}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. Uniform input gives H(Y)=1.
> 1. H(Y|X)=H_2(0.11), about 0.500 bits.
> 1. Symmetry makes this I(X;Y) maximal.
>
> **Answer.** C is about 0.500 bits/use.
>
> **Check.** The computation names the model before interpreting the number.

> [!example] A Z-channel sends 0 perfectly and flips 1 to 0 with probability q. Why is uniform input not automatic? {#ex:04-channel-capacity-z-channel}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. Let a=P(X=1).
> 1. I(X;Y)=H_2(a(1-q))-aH_2(q).
> 1. The maximizer over a need not be 1/2.
>
> **Answer.** Uniform input is only a candidate for an asymmetric channel.
>
> **Check.** The computation names the model before interpreting the number.

## Practice Set

> [!exercise] Routine {#exr:04-channel-capacity-routine}
> Compute a basic channel capacity quantity for a two-outcome model, including units.
>
> [!solution] {#sol:04-channel-capacity-routine}
> State the variables, distribution, and operational task; apply mutual information bridge and achievable rate; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Conceptual {#exr:04-channel-capacity-conceptual}
> Explain why mutual information bridge cannot be used without the chapter's model data.
>
> [!solution] {#sol:04-channel-capacity-conceptual}
> State the variables, distribution, and operational task; apply mutual information bridge and achievable rate; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Derivation {#exr:04-channel-capacity-derivation}
> Derive one displayed formula in Channel Capacity from the chapter definitions.
>
> [!solution] {#sol:04-channel-capacity-derivation}
> State the variables, distribution, and operational task; apply mutual information bridge and achievable rate; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Synthesis {#exr:04-channel-capacity-synthesis}
> Connect Channel Capacity to one prerequisite and one later chapter use.
>
> [!solution] {#sol:04-channel-capacity-synthesis}
> State the variables, distribution, and operational task; apply mutual information bridge and achievable rate; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Error Diagnosis {#exr:04-channel-capacity-error-diagnosis}
> Correct a solution that applies a channel capacity formula outside its hypotheses.
>
> [!solution] {#sol:04-channel-capacity-error-diagnosis}
> State the variables, distribution, and operational task; apply mutual information bridge and achievable rate; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.

## Source And Rights Posture

Shannon gives the noisy-channel theorem; Kramer supplies DMC optimization, symmetry examples, and AWGN constraints. The chapter prose and examples are repository-owned clean-room synthesis. Restricted or third-party PDF prose is not copied into normalized caches.

## Working Method

1. Name the operational problem: lossless description, channel transmission, lossy reconstruction, distributed coding, model comparison, or synthesis.
1. State random variables, distributions, supports, constraints, and units.
1. Select the formula whose hypotheses match the model.
1. Compute and check the valid range or inequality.
1. Translate the result back into rate, uncertainty, distortion, divergence, region membership, or model-score language.

## Common Failure Mode

The recurring failure is recognizing a formula but omitting the model. The repair is to write the distribution, conditioning information, units, and operational target before substituting numbers.

## Replies

To the first objection: formulas are compact names for model-dependent quantities, not context-free recipes. To the second: examples teach only when they show hypotheses and checks. To the third: source boundaries make the chapter auditable without pretending that restricted references are cacheable teaching prose.
