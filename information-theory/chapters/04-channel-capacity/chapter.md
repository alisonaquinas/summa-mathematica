---
title: Channel Capacity
status: tested
sources:
  - information-theory-repo-derived §4
kg_deps:
  def:information-theory-channel-capacity: []
  thm:information-theory-channel-capacity-test:
    - def:information-theory-channel-capacity
exports:
  - def:information-theory-channel-capacity
  - thm:information-theory-channel-capacity-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Which rates can be made reliable over a stated channel?

## Objections

One objection says formulas can be used as recipes. A second says examples can
skip model assumptions because the notation is familiar. A third says
operational meaning can wait until after computation.

## On The Contrary

Capacity is an asymptotic reliability limit, not a promise that every short block code works.

## Main Answer

> [!def] Channel Capacity {#def:information-theory-channel-capacity}
> For a DMC W(y|x), capacity is C=max_{p(x)} I(X;Y) bits per channel use. A rate R is achievable if block codes of rate approaching R have error probability tending to zero.

> [!thm] Channel Capacity Completion Test {#thm:information-theory-channel-capacity-test}
> A capacity answer must state the channel and constraints, compute or bound I(X;Y), justify the input optimization or symmetry choice, and compare R with C.
> [!proof]
> Information-theory quantities are functions of stated probability models.
> Once the model, units, and operational question are fixed, the formula has a
> determinate meaning. If one is missing, the same symbols can answer a
> different problem.

Load-bearing ideas:

- achievable rate
- DMC capacity
- BSC capacity
- BEC capacity
- symmetric channels
- AWGN capacity
- converse
- rate comparison

Core formulas:

- `C=max_{p(x)} I(X;Y)`
- `BSC(p): C=1-H_2(p)`
- `BEC(e): C=1-e`
- `real AWGN: C=(1/2)log_2(1+P/N)`
- `R<C is allowed asymptotically; R>C is not`

Capacity uses mutual information because outputs must identify messages. This chapter previews I(X;Y)=H(Y)-H(Y|X); the next chapter expands the identities.

For a BSC, H(Y|X)=H_2(p), and uniform input makes H(Y)=1, so C=1-H_2(p). For a BEC, unerased outputs reveal one bit and erasures reveal none, so C=1-e.

Capacity is tied to growing blocklength and vanishing error probability. It is not raw throughput or a finite-block guarantee.

## Worked Computations

> [!example] Compute capacity of BSC(0.11). {#ex:04-channel-capacity-bsc}
> **Setup.** Use C=1-H_2(p).
>
> **Steps.**
>
> 1. H_2(0.11) is about 0.500 bits.
> 1. C is about 0.500 bits/use.
>
> **Answer.** C is about 0.500 bits/use.
>
> **Check.** Rates 0.4 and 0.7 fall below and above capacity respectively.
> [!example] A BEC erases 30 percent. Test R=0.6 and R=0.8. {#ex:04-channel-capacity-bec}
> **Setup.** BEC capacity is 1-e.
>
> **Steps.**
>
> 1. C=0.7 bits/use.
> 1. 0.6<C, but 0.8>C.
>
> **Answer.** 0.6 is capacity-allowed; 0.8 is not.
>
> **Check.** This classifies asymptotic rates, not a finite code.

## Practice Set

> [!exercise] Routine {#exr:04-channel-capacity-routine}
> Compute capacity for BEC(0.125).
>
> [!solution] {#sol:04-channel-capacity-routine}
> C=1-0.125=0.875 bits/use.
> [!exercise] Conceptual {#exr:04-channel-capacity-conceptual}
> Why maximize I(X;Y) over inputs?
>
> [!solution] {#sol:04-channel-capacity-conceptual}
> Capacity asks for the best input law the encoder can use under the stated constraints.
> [!exercise] Derivation {#exr:04-channel-capacity-derivation}
> Derive BSC capacity from I=H(Y)-H(Y|X).
>
> [!solution] {#sol:04-channel-capacity-derivation}
> Uniform input gives H(Y)=1 and H(Y|X)=H_2(p), so C=1-H_2(p).
> [!exercise] Synthesis {#exr:04-channel-capacity-synthesis}
> For AWGN with P/N=15, compute C.
>
> [!solution] {#sol:04-channel-capacity-synthesis}
> C=(1/2)log_2 16=2 bits/use.
> [!exercise] Error Diagnosis {#exr:04-channel-capacity-error-diagnosis}
> A student says R<C gives zero error at every blocklength. Correct it.
>
> [!solution] {#sol:04-channel-capacity-error-diagnosis}
> The theorem says there are code sequences whose error tends to zero as blocklength grows.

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
