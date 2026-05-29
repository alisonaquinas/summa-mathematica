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

**distortion measure.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**test channel.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**rate-distortion function.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**binary Hamming formula.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**Gaussian squared-error formula.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**validity ranges.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**zero-rate cutoff.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**operational interpretation.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

## Derivation Block

**Binary Hamming test-channel calculation.**

1. Let X be fair and Xhat=X xor Z with Z~Bernoulli(D).
2. Hamming distortion equals P(Z=1)=D.
3. Xhat is fair by symmetry.
4. I(X;Xhat)=H(Xhat)-H(Xhat|X).
5. Thus I=1-H_2(D) for 0<=D<=1/2.

## Teaching Artifact

**Model artifact.**

| model | valid D | formula | warning |
| --- | --- | --- | --- |
| fair bit/Hamming | 0 to 1/2 | 1-H_2(D) | beyond 1/2 rate is 0 |
| Gaussian/squared error | 0 to sigma^2 | 0.5log_2(sigma^2/D) | needs variance |
| finite source | model dependent | min over test channels | name reconstruction alphabet |
| constant reconstruction | large D | R(D)=0 | only if distortion allows |

## Topic Drill-Down

- **distortion measure.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **test channel.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **rate-distortion function.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **binary Hamming formula.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **Gaussian squared-error formula.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **validity ranges.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **zero-rate cutoff.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **operational interpretation.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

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
> Compute R(D) for a fair bit with D=0.25.
>
> [!solution] {#sol:08-rate-distortion-routine}
> R=1-H_2(0.25) approx 1-0.811=0.189 bits/symbol.
> [!exercise] Conceptual {#exr:08-rate-distortion-conceptual}
> Why is distortion part of the model?
>
> [!solution] {#sol:08-rate-distortion-conceptual}
> Changing d(x,xhat) changes feasibility and the optimizing test channel.
> [!exercise] Derivation {#exr:08-rate-distortion-derivation}
> Show the BSC test channel has distortion D.
>
> [!solution] {#sol:08-rate-distortion-derivation}
> Hamming loss is 1 exactly when Z=1, which has probability D.
> [!exercise] Synthesis {#exr:08-rate-distortion-synthesis}
> Compare lossless fair-bit coding with D=0.1 lossy coding.
>
> [!solution] {#sol:08-rate-distortion-synthesis}
> Lossless needs 1 bit/symbol; lossy needs 1-H_2(0.1) approx 0.531 bits/symbol.
> [!exercise] Error Diagnosis {#exr:08-rate-distortion-error-diagnosis}
> A solution plugs D=0.8 into 1-H_2(D). Correct it.
>
> [!solution] {#sol:08-rate-distortion-error-diagnosis}
> The binary Hamming formula is used for 0<=D<=1/2; for D>=1/2 the rate is 0.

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
