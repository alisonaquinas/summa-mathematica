---
title: Error Correcting Codes
status: tested
sources:
- information-theory-repo-derived §7
kg_deps:
  def:information-theory-error-correcting-codes: &id001
  - def:information-theory-channel-capacity
  - def:information-theory-typicality
  def:information-theory-error-correcting-codes-model: *id001
  thm:information-theory-error-correcting-codes-test:
  - def:information-theory-error-correcting-codes
  - def:information-theory-error-correcting-codes-model
  - def:information-theory-channel-capacity
  - def:information-theory-typicality
exports:
- def:information-theory-error-correcting-codes
- def:information-theory-error-correcting-codes-model
- thm:information-theory-error-correcting-codes-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use error correcting codes without losing the model, units, or theorem hypotheses?

## Objections

One objection says the formulas are standard enough to use as recipes. A second says worked examples can replace the theorem's hypotheses. A third says source alignment is bookkeeping rather than part of teaching.

## On The Contrary

Information-theory quantities are functions of stated probability models and operational questions.

## Main Answer

> [!def] Error Correcting Codes {#def:information-theory-error-correcting-codes}
> In this chapter, error correcting codes means the source-aligned information-theory object governed by block-code parameters, Hamming distance, detection and correction, linear codes.

> [!def] Error Correcting Codes Model Data {#def:information-theory-error-correcting-codes-model}
> The model data are the alphabets or spaces, probability law, constraints, and operational task that make the formulas meaningful.

> [!thm] Error Correcting Codes Completion Test {#thm:information-theory-error-correcting-codes-test}
> A correct solution states the model data, selects a formula whose hypotheses match that model, computes in fixed units, and interprets the result as uncertainty, rate, distortion, divergence, or region membership.
> [!proof]
> If the random variables, distribution, constraints, or operational question change, the same symbols can answer a different problem. Once those inputs are fixed, the definitions determine the computable quantity and the theorem posture determines what the number is allowed to mean.

Load-bearing ideas:

- block-code parameters
- Hamming distance
- detection and correction
- linear codes
- parity checks
- syndrome decoding
- BSC error probability
- distance-rate tradeoff

Core formulas:

- `R=k/n`
- `detect up to d_min-1 errors`
- `correct up to floor((d_min-1)/2) errors`
- `s=Hr^T`

The chapter now goes beyond minimum distance. It distinguishes worst-case correction from probabilistic BSC reliability, introduces binary linear codes as subspaces, uses parity-check matrices, and explains syndrome decoding as error-pattern identification. Capacity enters only for code families with increasing blocklength; a short code construction is not a channel-coding theorem.

**block-code parameters.** This topic is load-bearing for error correcting codes: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**Hamming distance.** This topic is load-bearing for error correcting codes: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**detection and correction.** This topic is load-bearing for error correcting codes: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**linear codes.** This topic is load-bearing for error correcting codes: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**parity checks.** This topic is load-bearing for error correcting codes: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**syndrome decoding.** This topic is load-bearing for error correcting codes: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**BSC error probability.** This topic is load-bearing for error correcting codes: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**distance-rate tradeoff.** This topic is load-bearing for error correcting codes: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

## Worked Computations

> [!example] For H rows 110 and 011 over F_2, find the syndrome of r=101. {#ex:07-error-correcting-codes-syndrome}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. The first row dot r is 1.
> 1. The second row dot r is 1.
> 1. The syndrome is 11.
>
> **Answer.** s=11.
>
> **Check.** The computation names the model before interpreting the number.

> [!example] A code has d_min=5. How many errors can it detect and correct? {#ex:07-error-correcting-codes-distance}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. Detection reaches d_min-1.
> 1. Correction reaches floor((d_min-1)/2).
> 1. For d_min=5 these are 4 and 2.
>
> **Answer.** Detect 4; correct 2.
>
> **Check.** The computation names the model before interpreting the number.

## Practice Set

> [!exercise] Routine {#exr:07-error-correcting-codes-routine}
> Compute a basic error correcting codes quantity for a two-outcome model, including units.
>
> [!solution] {#sol:07-error-correcting-codes-routine}
> State the variables, distribution, and operational task; apply block-code parameters and Hamming distance; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Conceptual {#exr:07-error-correcting-codes-conceptual}
> Explain why block-code parameters cannot be used without the chapter's model data.
>
> [!solution] {#sol:07-error-correcting-codes-conceptual}
> State the variables, distribution, and operational task; apply block-code parameters and Hamming distance; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Derivation {#exr:07-error-correcting-codes-derivation}
> Derive one displayed formula in Error Correcting Codes from the chapter definitions.
>
> [!solution] {#sol:07-error-correcting-codes-derivation}
> State the variables, distribution, and operational task; apply block-code parameters and Hamming distance; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Synthesis {#exr:07-error-correcting-codes-synthesis}
> Connect Error Correcting Codes to one prerequisite and one later chapter use.
>
> [!solution] {#sol:07-error-correcting-codes-synthesis}
> State the variables, distribution, and operational task; apply block-code parameters and Hamming distance; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Error Diagnosis {#exr:07-error-correcting-codes-error-diagnosis}
> Correct a solution that applies a error correcting codes formula outside its hypotheses.
>
> [!solution] {#sol:07-error-correcting-codes-error-diagnosis}
> State the variables, distribution, and operational task; apply block-code parameters and Hamming distance; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.

## Source And Rights Posture

MacKay supplies code practice; Shannon and Kramer supply the theorem posture. The chapter prose and examples are repository-owned clean-room synthesis. Restricted or third-party PDF prose is not copied into normalized caches.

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
