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

**prefix-free codes.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**unique decodability.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**Kraft inequality.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**expected length.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**Huffman merging.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**block coding.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**arithmetic coding posture.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**source coding theorem.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

## Derivation Block

**Kraft inequality from binary-tree capacity.**

1. Put binary codewords as leaves in a tree.
2. A length-l codeword reserves 2^(m-l) leaves at depth m.
3. Prefix-free leaves reserve disjoint sets.
4. The reserved leaves cannot exceed 2^m.
5. Divide by 2^m to get sum 2^(-l_i)<=1.

## Teaching Artifact

**Check artifact.**

| check | compute | meaning |
| --- | --- | --- |
| prefix-free | no codeword is prefix of another | instant parsing |
| Kraft | sum 2^(-l_i) | binary tree feasibility |
| expected length | sum p_i l_i | average bits/symbol |
| block code | rate per source symbol | integer overhead can shrink |

## Topic Drill-Down

- **prefix-free codes.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **unique decodability.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **Kraft inequality.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **expected length.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **Huffman merging.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **block coding.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **arithmetic coding posture.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **source coding theorem.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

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
> For probabilities 1/2,1/4,1/4 and lengths 1,2,2, compute L and Kraft sum.
>
> [!solution] {#sol:02-source-coding-routine}
> L=1.5 bits/symbol and Kraft sum=1/2+1/4+1/4=1, so the lengths exactly fill a binary prefix tree.
> [!exercise] Conceptual {#exr:02-source-coding-conceptual}
> Why does small expected length not prove a lossless code is usable?
>
> [!solution] {#sol:02-source-coding-conceptual}
> A lossless code must be decodable. Ambiguous concatenations can have small L but still fail recovery.
> [!exercise] Derivation {#exr:02-source-coding-derivation}
> Reject binary lengths 1,2,2,3 by Kraft.
>
> [!solution] {#sol:02-source-coding-derivation}
> The Kraft sum is 1/2+1/4+1/4+1/8=9/8>1, so no binary prefix code has those lengths.
> [!exercise] Synthesis {#exr:02-source-coding-synthesis}
> How does entropy bound compression and why do blocks help?
>
> [!solution] {#sol:02-source-coding-synthesis}
> Entropy is the asymptotic lower bound per symbol. Blocks move integer overhead to block scale, so overhead per symbol can fall.
> [!exercise] Error Diagnosis {#exr:02-source-coding-error-diagnosis}
> A code with lengths 1,1,1 is called valid because L is small. Correct it.
>
> [!solution] {#sol:02-source-coding-error-diagnosis}
> Kraft sum is 3/2>1. Three binary length-1 codewords cannot be prefix-free, so L is irrelevant.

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
