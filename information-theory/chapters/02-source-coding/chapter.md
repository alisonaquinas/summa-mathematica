---
title: Source Coding
status: tested
sources:
  - information-theory-repo-derived §2
kg_deps:
  def:information-theory-source-coding: []
  thm:information-theory-source-coding-test:
    - def:information-theory-source-coding
exports:
  - def:information-theory-source-coding
  - thm:information-theory-source-coding-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How close can a lossless binary description get to source entropy?

## Objections

One objection says formulas can be used as recipes. A second says examples can
skip model assumptions because the notation is familiar. A third says
operational meaning can wait until after computation.

## On The Contrary

A code is judged by decodability and expected length, not by short-looking strings alone.

## Main Answer

> [!def] Source Coding {#def:information-theory-source-coding}
> A lossless source code maps source symbols or blocks to binary strings. A prefix-free code has no codeword that is a prefix of another. Expected length is L=sum_x p(x)l(x). Kraft's inequality sum_i 2^{-l_i} <= 1 characterizes feasible binary prefix lengths.

> [!thm] Source Coding Completion Test {#thm:information-theory-source-coding-test}
> A source-coding answer must check decodability, compute expected length, compare L with H(X), and say whether the code is symbol, block, or stream based.
> [!proof]
> Information-theory quantities are functions of stated probability models.
> Once the model, units, and operational question are fixed, the formula has a
> determinate meaning. If one is missing, the same symbols can answer a
> different problem.

Load-bearing ideas:

- lossless source coding
- prefix-free codes
- unique decodability
- Kraft inequality
- expected length
- Huffman coding
- arithmetic coding
- source coding theorem

Core formulas:

- `sum_i 2^{-l_i} <= 1`
- `L=sum_i p_i l_i`
- `H(X) <= L for uniquely decodable binary codes`
- `block or stream rates can approach H(X)`

Prefix-free codes are instantly decodable because the decoder stops at a leaf. Unique decodability is weaker, but it still obeys Kraft's inequality.

Huffman coding repeatedly merges the two least probable items. It is optimal among prefix-free symbol codes for the stated distribution.

The source coding theorem is asymptotic: one-symbol integer lengths can waste less than one bit per symbol, while block and arithmetic codes push overhead per symbol toward zero.

## Worked Computations

> [!example] Build a Huffman code for A:0.4, B:0.3, C:0.2, D:0.1. {#ex:02-source-coding-huffman}
> **Setup.** Merge least probabilities.
>
> **Steps.**
>
> 1. Merge D and C to 0.3.
> 1. Merge that node with B to 0.6.
> 1. Merge with A. One code is A=0, B=10, C=111, D=110.
> 1. L=0.4*1+0.3*2+0.2*3+0.1*3=1.9 bits.
>
> **Answer.** A valid Huffman code has expected length 1.9 bits/symbol.
>
> **Check.** Entropy is about 1.846 bits, so H <= L < H+1.
> [!example] Can lengths (1,2,3,3) be binary prefix-free lengths? {#ex:02-source-coding-kraft}
> **Setup.** Apply Kraft.
>
> **Steps.**
>
> 1. Compute 2^{-1}+2^{-2}+2^{-3}+2^{-3}.
> 1. The sum is 1.
> 1. A complete binary prefix tree exists.
>
> **Answer.** Yes.
>
> **Check.** Saturating Kraft means complete, not invalid.

## Practice Set

> [!exercise] Routine {#exr:02-source-coding-routine}
> Check lengths (2,2,2,2) for a uniform four-symbol source.
>
> [!solution] {#sol:02-source-coding-routine}
> Kraft sum is 1, so feasible. L=2 bits, equal to H.
> [!exercise] Conceptual {#exr:02-source-coding-conceptual}
> Why does prefix-free imply uniquely decodable?
>
> [!solution] {#sol:02-source-coding-conceptual}
> No codeword can begin another, so symbol boundaries are forced while scanning.
> [!exercise] Derivation {#exr:02-source-coding-derivation}
> Give an optimal code for probabilities (1/2,1/4,1/4).
>
> [!solution] {#sol:02-source-coding-derivation}
> Use 0,10,11. L=1.5 bits, equal to entropy.
> [!exercise] Synthesis {#exr:02-source-coding-synthesis}
> Why can arithmetic coding beat one-symbol Huffman overhead?
>
> [!solution] {#sol:02-source-coding-synthesis}
> It encodes long streams as intervals, so integer rounding is paid per block, not per symbol.
> [!exercise] Error Diagnosis {#exr:02-source-coding-error-diagnosis}
> A code has words 0, 01, 11 and is called instantaneous. Diagnose.
>
> [!solution] {#sol:02-source-coding-error-diagnosis}
> It is not prefix-free because 0 is a prefix of 01.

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
