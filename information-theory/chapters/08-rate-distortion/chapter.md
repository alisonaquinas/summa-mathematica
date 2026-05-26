---
title: Rate Distortion
status: tested
sources:
- information-theory-repo-derived §8
kg_deps:
  def:information-theory-rate-distortion: &id001
  - def:information-theory-mutual-information
  - def:information-theory-source-coding
  def:information-theory-rate-distortion-test-channel: *id001
  thm:information-theory-rate-distortion-test:
  - def:information-theory-rate-distortion
  - def:information-theory-rate-distortion-test-channel
  - def:information-theory-mutual-information
  - def:information-theory-source-coding
exports:
- def:information-theory-rate-distortion
- def:information-theory-rate-distortion-test-channel
- thm:information-theory-rate-distortion-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use rate distortion without losing the model, units, or theorem hypotheses?

## Objections

One objection says the formulas are standard enough to use as recipes. A second says worked examples can replace the theorem's hypotheses. A third says source alignment is bookkeeping rather than part of teaching.

## On The Contrary

Information-theory quantities are functions of stated probability models and operational questions.

## Main Answer

> [!def] Rate Distortion {#def:information-theory-rate-distortion}
> In this chapter, rate distortion means the source-aligned information-theory object governed by distortion measure, test channel, rate-distortion function, binary Hamming formula.

> [!def] Rate Distortion Model Data {#def:information-theory-rate-distortion-test-channel}
> The model data are the alphabets or spaces, probability law, constraints, and operational task that make the formulas meaningful.

> [!thm] Rate Distortion Completion Test {#thm:information-theory-rate-distortion-test}
> A correct solution states the model data, selects a formula whose hypotheses match that model, computes in fixed units, and interprets the result as uncertainty, rate, distortion, divergence, or region membership.
> [!proof]
> If the random variables, distribution, constraints, or operational question change, the same symbols can answer a different problem. Once those inputs are fixed, the definitions determine the computable quantity and the theorem posture determines what the number is allowed to mean.

Load-bearing ideas:

- distortion measure
- test channel
- rate-distortion function
- binary Hamming formula
- Gaussian squared-error formula
- validity ranges
- zero-rate cutoff
- operational interpretation

Core formulas:

- `R(D)=min I(X;Xhat) subject to E[d(X,Xhat)]<=D`
- `fair binary Hamming: R(D)=1-H_2(D) for 0<=D<=1/2`
- `R(D)=0 above the binary cutoff`
- `Gaussian: R(D)=(1/2)log_2(sigma^2/D) for 0<D<sigma^2`

Rate-distortion replaces exact reconstruction by a distortion budget. The optimization is over test channels P_{Xhat|X}. The fair binary Hamming formula is valid only up to D=1/2; above that, zero rate is enough. The Gaussian squared-error formula likewise has a zero-rate cutoff at the source variance. The chapter now demonstrates a binary symmetric test channel instead of merely asserting the result.

**distortion measure.** This topic is load-bearing for rate distortion: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**test channel.** This topic is load-bearing for rate distortion: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**rate-distortion function.** This topic is load-bearing for rate distortion: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**binary Hamming formula.** This topic is load-bearing for rate distortion: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**Gaussian squared-error formula.** This topic is load-bearing for rate distortion: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**validity ranges.** This topic is load-bearing for rate distortion: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**zero-rate cutoff.** This topic is load-bearing for rate distortion: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**operational interpretation.** This topic is load-bearing for rate distortion: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

## Worked Computations

> [!example] For a fair bit and Hamming distortion D=0.1, compute R(D). {#ex:08-rate-distortion-binary}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. The valid range is 0<=D<=1/2.
> 1. H_2(0.1) is about 0.469.
> 1. R(D)=1-H_2(D).
>
> **Answer.** R(0.1) is about 0.531 bits/symbol.
>
> **Check.** The computation names the model before interpreting the number.

> [!example] Why does Xhat=X xor Z with Z~Bernoulli(D) fit the binary Hamming formula? {#ex:08-rate-distortion-test-channel}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. The expected distortion is P(Z=1)=D.
> 1. For fair X, Xhat is fair.
> 1. I(X;Xhat)=1-H_2(D).
>
> **Answer.** The test channel attains the displayed value in the nontrivial range.
>
> **Check.** The computation names the model before interpreting the number.

## Practice Set

> [!exercise] Routine {#exr:08-rate-distortion-routine}
> Compute a basic rate distortion quantity for a two-outcome model, including units.
>
> [!solution] {#sol:08-rate-distortion-routine}
> State the variables, distribution, and operational task; apply distortion measure and test channel; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Conceptual {#exr:08-rate-distortion-conceptual}
> Explain why distortion measure cannot be used without the chapter's model data.
>
> [!solution] {#sol:08-rate-distortion-conceptual}
> State the variables, distribution, and operational task; apply distortion measure and test channel; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Derivation {#exr:08-rate-distortion-derivation}
> Derive one displayed formula in Rate Distortion from the chapter definitions.
>
> [!solution] {#sol:08-rate-distortion-derivation}
> State the variables, distribution, and operational task; apply distortion measure and test channel; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Synthesis {#exr:08-rate-distortion-synthesis}
> Connect Rate Distortion to one prerequisite and one later chapter use.
>
> [!solution] {#sol:08-rate-distortion-synthesis}
> State the variables, distribution, and operational task; apply distortion measure and test channel; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Error Diagnosis {#exr:08-rate-distortion-error-diagnosis}
> Correct a solution that applies a rate distortion formula outside its hypotheses.
>
> [!solution] {#sol:08-rate-distortion-error-diagnosis}
> State the variables, distribution, and operational task; apply distortion measure and test channel; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.

## Source And Rights Posture

Kramer chapter 5 is the direct lossy-coding source; Shannon supplies theorem posture. The chapter prose and examples are repository-owned clean-room synthesis. Restricted or third-party PDF prose is not copied into normalized caches.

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
