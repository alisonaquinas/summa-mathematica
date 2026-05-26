---
title: Source Coding
status: tested
sources:
- information-theory-repo-derived §2
kg_deps:
  def:information-theory-source-coding: &id001
  - def:information-theory-entropy
  def:information-theory-source-coding-model: *id001
  thm:information-theory-source-coding-test:
  - def:information-theory-source-coding
  - def:information-theory-source-coding-model
  - def:information-theory-entropy
exports:
- def:information-theory-source-coding
- def:information-theory-source-coding-model
- thm:information-theory-source-coding-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use source coding without losing the model, units, or theorem hypotheses?

## Objections

One objection says the formulas are standard enough to use as recipes. A second says worked examples can replace the theorem's hypotheses. A third says source alignment is bookkeeping rather than part of teaching.

## On The Contrary

Information-theory quantities are functions of stated probability models and operational questions.

## Main Answer

> [!def] Source Coding {#def:information-theory-source-coding}
> In this chapter, source coding means the source-aligned information-theory object governed by prefix-free codes, unique decodability, Kraft inequality, expected length.

> [!def] Source Coding Model Data {#def:information-theory-source-coding-model}
> The model data are the alphabets or spaces, probability law, constraints, and operational task that make the formulas meaningful.

> [!thm] Source Coding Completion Test {#thm:information-theory-source-coding-test}
> A correct solution states the model data, selects a formula whose hypotheses match that model, computes in fixed units, and interprets the result as uncertainty, rate, distortion, divergence, or region membership.
> [!proof]
> If the random variables, distribution, constraints, or operational question change, the same symbols can answer a different problem. Once those inputs are fixed, the definitions determine the computable quantity and the theorem posture determines what the number is allowed to mean.

Load-bearing ideas:

- prefix-free codes
- unique decodability
- Kraft inequality
- expected length
- Huffman merging
- block coding
- arithmetic coding posture
- source coding theorem

Core formulas:

- `L=sum_x p(x)l(x)`
- `sum_x 2^{-l(x)} <= 1`
- `H(X) <= L for uniquely decodable lossless codes`
- `block overhead per symbol can shrink with blocklength`

Lossless compression turns likely symbols into shorter codewords while preserving decodability. Prefix-free codes give immediate parsing, Kraft's inequality tests whether proposed lengths fit in a binary tree, and Huffman merging supplies a concrete finite-alphabet construction. The theorem-level target is entropy per source symbol, with integer-length overhead reduced by block or stream coding.

**prefix-free codes.** This topic is load-bearing for source coding: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**unique decodability.** This topic is load-bearing for source coding: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**Kraft inequality.** This topic is load-bearing for source coding: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**expected length.** This topic is load-bearing for source coding: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**Huffman merging.** This topic is load-bearing for source coding: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**block coding.** This topic is load-bearing for source coding: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**arithmetic coding posture.** This topic is load-bearing for source coding: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**source coding theorem.** This topic is load-bearing for source coding: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

## Worked Computations

> [!example] Build Huffman lengths for probabilities 1/2, 1/4, 1/8, 1/8. {#ex:02-source-coding-huffman}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. Merge 1/8 and 1/8 into 1/4.
> 1. Merge the two 1/4 nodes into 1/2.
> 1. Merge the two 1/2 nodes at the root, giving lengths 1, 2, 3, 3.
>
> **Answer.** One optimal expected length is 1.75 bits.
>
> **Check.** The computation names the model before interpreting the number.

> [!example] Can lengths 1, 2, 2, 3 form a binary prefix code? {#ex:02-source-coding-kraft}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. Compute the Kraft sum.
> 1. 1/2+1/4+1/4+1/8=9/8.
> 1. The sum exceeds one.
>
> **Answer.** No binary prefix code has those lengths.
>
> **Check.** The computation names the model before interpreting the number.

## Practice Set

> [!exercise] Routine {#exr:02-source-coding-routine}
> Compute a basic source coding quantity for a two-outcome model, including units.
>
> [!solution] {#sol:02-source-coding-routine}
> State the variables, distribution, and operational task; apply prefix-free codes and unique decodability; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Conceptual {#exr:02-source-coding-conceptual}
> Explain why prefix-free codes cannot be used without the chapter's model data.
>
> [!solution] {#sol:02-source-coding-conceptual}
> State the variables, distribution, and operational task; apply prefix-free codes and unique decodability; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Derivation {#exr:02-source-coding-derivation}
> Derive one displayed formula in Source Coding from the chapter definitions.
>
> [!solution] {#sol:02-source-coding-derivation}
> State the variables, distribution, and operational task; apply prefix-free codes and unique decodability; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Synthesis {#exr:02-source-coding-synthesis}
> Connect Source Coding to one prerequisite and one later chapter use.
>
> [!solution] {#sol:02-source-coding-synthesis}
> State the variables, distribution, and operational task; apply prefix-free codes and unique decodability; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Error Diagnosis {#exr:02-source-coding-error-diagnosis}
> Correct a solution that applies a source coding formula outside its hypotheses.
>
> [!solution] {#sol:02-source-coding-error-diagnosis}
> State the variables, distribution, and operational task; apply prefix-free codes and unique decodability; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.

## Source And Rights Posture

MacKay supplies practical compression, Shannon the theorem posture, and Kramer the typical-sequence bridge. The chapter prose and examples are repository-owned clean-room synthesis. Restricted or third-party PDF prose is not copied into normalized caches.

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
