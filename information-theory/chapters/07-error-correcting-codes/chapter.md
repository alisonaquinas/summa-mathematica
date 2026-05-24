---
title: Error Correcting Codes
status: tested
sources:
  - information-theory-repo-derived §7
kg_deps:
  def:information-theory-error-correcting-codes: []
  thm:information-theory-error-correcting-codes-test:
    - def:information-theory-error-correcting-codes
exports:
  - def:information-theory-error-correcting-codes
  - thm:information-theory-error-correcting-codes-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does redundancy convert channel noise into correctable uncertainty?

## Objections

One objection says formulas can be used as recipes. A second says examples can
skip model assumptions because the notation is familiar. A third says
operational meaning can wait until after computation.

## On The Contrary

Rate alone does not determine correction; distance and decoder also matter.

## Main Answer

> [!def] Error Correcting Codes {#def:information-theory-error-correcting-codes}
> A block code C has M codewords of length n. Binary parameters (n,M,d) record blocklength, message count, and minimum Hamming distance. Rate is R=(1/n)log_2 M.

> [!thm] Error Correcting Codes Completion Test {#thm:information-theory-error-correcting-codes-test}
> An error-correcting answer must state parameters, compute distances, apply a decoding rule, and compare rate with the channel model when reliability limits matter.
> [!proof]
> Information-theory quantities are functions of stated probability models.
> Once the model, units, and operational question are fixed, the formula has a
> determinate meaning. If one is missing, the same symbols can answer a
> different problem.

Load-bearing ideas:

- block codes
- rate
- Hamming distance
- minimum distance
- detection
- correction
- nearest-neighbor decoding
- channel coding theorem

Core formulas:

- `d_H(x,y)=number of unequal coordinates`
- `d=min_{c!=c'} d_H(c,c')`
- `detect d-1 errors`
- `correct floor((d-1)/2) errors`
- `R=(1/n)log_2 M`

Coding adds structured redundancy before the channel. The receiver uses that structure to infer the most likely codeword.

Minimum distance controls worst-case correction because error balls must be disjoint.

The repetition code {000,111} has (3,2,3), rate 1/3, and corrects one error. Shannon's theorem says better long codes exist below capacity; it does not say repetition is optimal.

## Worked Computations

> [!example] Decode 101 with code {000,111}. {#ex:07-error-correcting-codes-repetition}
> **Setup.** Use nearest Hamming distance.
>
> **Steps.**
>
> 1. d(101,000)=2.
> 1. d(101,111)=1.
>
> **Answer.** Decode to 111.
>
> **Check.** One error from 111 is correctable.
> [!example] For C={0000,1110,0011}, find d and correction capability. {#ex:07-error-correcting-codes-distance}
> **Setup.** Compute pairwise distances.
>
> **Steps.**
>
> 1. Distances are 3, 2, and 3.
> 1. d=2, so floor((d-1)/2)=0.
>
> **Answer.** It detects one error but has no guaranteed one-error correction.
>
> **Check.** Distance 2 gives overlapping radius-1 balls.

## Practice Set

> [!exercise] Routine {#exr:07-error-correcting-codes-routine}
> For C={000,011,101,110}, compute n, M, R.
>
> [!solution] {#sol:07-error-correcting-codes-routine}
> n=3, M=4, R=2/3 bits/use.
> [!exercise] Conceptual {#exr:07-error-correcting-codes-conceptual}
> Why can a code detect more errors than it corrects?
>
> [!solution] {#sol:07-error-correcting-codes-conceptual}
> Detection only needs avoiding another codeword; correction needs unique recovery.
> [!exercise] Derivation {#exr:07-error-correcting-codes-derivation}
> Show d=5 corrects two errors.
>
> [!solution] {#sol:07-error-correcting-codes-derivation}
> Radius-2 balls are disjoint because distinct codewords are at least 5 apart.
> [!exercise] Synthesis {#exr:07-error-correcting-codes-synthesis}
> Compare rate 1/3 repetition with BSC(0.1) capacity.
>
> [!solution] {#sol:07-error-correcting-codes-synthesis}
> Capacity is about 0.531; rate 1/3 is below capacity but inefficient.
> [!exercise] Error Diagnosis {#exr:07-error-correcting-codes-error-diagnosis}
> A student says d=2 corrects one error. Correct it.
>
> [!solution] {#sol:07-error-correcting-codes-error-diagnosis}
> Correction capability is floor((d-1)/2)=0.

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
