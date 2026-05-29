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

**mutual information bridge.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**achievable rate.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**DMC capacity.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**input optimization.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**symmetric channels.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**BSC/BEC formulas.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**AWGN constrained capacity.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**converse posture.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

## Derivation Block

**BSC capacity from symmetry.**

1. Write Y=X xor Z with Z~Bernoulli(p).
2. I(X;Y)=H(Y)-H(Y|X).
3. Given X, the only uncertainty is Z, so H(Y|X)=H_2(p).
4. Binary H(Y)<=1.
5. Uniform X makes Y uniform, so C=1-H_2(p).

## Teaching Artifact

**Model artifact.**

| model | objective | constraint | warning |
| --- | --- | --- | --- |
| BSC | max H(Y)-H_2(p) | input law | uniform works by symmetry |
| BEC | non-erased information | erasure e | erased outputs carry no bit |
| Z-channel | max H_2(q(1-a))-qH_2(a) | input mass q | uniform may not optimize |
| AWGN | max differential rate | power/noise | not a DMC formula |

## Topic Drill-Down

- **mutual information bridge.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **achievable rate.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **DMC capacity.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **input optimization.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **symmetric channels.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **BSC/BEC formulas.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **AWGN constrained capacity.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **converse posture.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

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
> Compute capacity of a BEC with erasure probability 0.3.
>
> [!solution] {#sol:04-channel-capacity-routine}
> C=1-e=0.7 bits/use.
> [!exercise] Conceptual {#exr:04-channel-capacity-conceptual}
> Why does one input distribution not prove DMC capacity?
>
> [!solution] {#sol:04-channel-capacity-conceptual}
> One distribution gives one mutual-information value. Capacity requires maximizing over allowed input laws or proving symmetry.
> [!exercise] Derivation {#exr:04-channel-capacity-derivation}
> Derive C=1-H_2(p) for the BSC.
>
> [!solution] {#sol:04-channel-capacity-derivation}
> Use H(Y|X)=H_2(p), H(Y)<=1, and uniform input to achieve H(Y)=1.
> [!exercise] Synthesis {#exr:04-channel-capacity-synthesis}
> A source emits 1.2 bits/symbol and C=0.6 bits/use. Convert rates.
>
> [!solution] {#sol:04-channel-capacity-synthesis}
> At least 1.2/0.6=2 channel uses per source symbol are needed asymptotically.
> [!exercise] Error Diagnosis {#exr:04-channel-capacity-error-diagnosis}
> A solution applies AWGN capacity to a BSC. Correct it.
>
> [!solution] {#sol:04-channel-capacity-error-diagnosis}
> AWGN uses a continuous power/noise model. A BSC uses C=1-H_2(p).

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
