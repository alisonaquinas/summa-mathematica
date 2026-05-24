---
title: Rate Distortion
status: tested
sources:
  - information-theory-repo-derived §8
kg_deps:
  def:information-theory-rate-distortion: []
  thm:information-theory-rate-distortion-test:
    - def:information-theory-rate-distortion
exports:
  - def:information-theory-rate-distortion
  - thm:information-theory-rate-distortion-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How many bits are needed when exact reconstruction is not required?

## Objections

One objection says formulas can be used as recipes. A second says examples can
skip model assumptions because the notation is familiar. A third says
operational meaning can wait until after computation.

## On The Contrary

Lossy compression is measured by expected distortion, not decoding success alone.

## Main Answer

> [!def] Rate Distortion {#def:information-theory-rate-distortion}
> For source X, reproduction Xhat, distortion d(x,xhat), and budget D, R(D)=min I(X;Xhat) over p(xhat|x) with E d(X,Xhat)<=D.

> [!thm] Rate Distortion Completion Test {#thm:information-theory-rate-distortion-test}
> A rate-distortion answer must state source law, reproduction alphabet, distortion function, test channel, constraint, and resulting rate.
> [!proof]
> Information-theory quantities are functions of stated probability models.
> Once the model, units, and operational question are fixed, the formula has a
> determinate meaning. If one is missing, the same symbols can answer a
> different problem.

Load-bearing ideas:

- lossy source coding
- distortion
- test channel
- expected distortion
- R(D)
- binary Hamming
- Gaussian squared error
- operational meaning

Core formulas:

- `R(D)=min I(X;Xhat)`
- `constraint E d(X,Xhat)<=D`
- `fair bit Hamming: R(D)=1-H_2(D)`
- `Gaussian: R(D)=(1/2)log_2(sigma^2/D)`

Rate-distortion trades exact recovery for fidelity. The optimization variable is a conditional distribution from source symbols to reproduction symbols.

For a fair bit under Hamming distortion, R(0)=1 and R(1/2)=0. For a Gaussian under squared error, each extra bit roughly halves distortion at high resolution.

## Worked Computations

> [!example] Find R(0.11) for a fair bit under Hamming distortion. {#ex:08-rate-distortion-binary}
> **Setup.** Use 1-H_2(D).
>
> **Steps.**
>
> 1. H_2(0.11) about 0.500.
> 1. R about 0.500 bits/symbol.
>
> **Answer.** R(0.11) is about 0.500 bits/symbol.
>
> **Check.** Same algebra as BSC capacity, different operational problem.
> [!example] Gaussian variance 9, squared-error D=1. Compute R(D). {#ex:08-rate-distortion-gaussian}
> **Setup.** Use (1/2)log_2(9/1).
>
> **Steps.**
>
> 1. log_2 9 about 3.170.
> 1. Half is 1.585.
>
> **Answer.** R(1) about 1.585 bits/sample.
>
> **Check.** At D=9, rate drops to zero.

## Practice Set

> [!exercise] Routine {#exr:08-rate-distortion-routine}
> Fair bit, Hamming D=0.25. Compute R(D).
>
> [!solution] {#sol:08-rate-distortion-routine}
> R=1-H_2(0.25), about 0.189 bits/symbol.
> [!exercise] Conceptual {#exr:08-rate-distortion-conceptual}
> Why specify a distortion function?
>
> [!solution] {#sol:08-rate-distortion-conceptual}
> Without d(x,xhat), acceptable reconstruction is undefined.
> [!exercise] Derivation {#exr:08-rate-distortion-derivation}
> Why does R(0)=H(X) for lossless discrete reconstruction?
>
> [!solution] {#sol:08-rate-distortion-derivation}
> Zero distortion forces Xhat=X, so I(X;Xhat)=H(X).
> [!exercise] Synthesis {#exr:08-rate-distortion-synthesis}
> Gaussian variance 4, D=1/4. Compute R.
>
> [!solution] {#sol:08-rate-distortion-synthesis}
> R=(1/2)log_2(16)=2 bits/sample.
> [!exercise] Error Diagnosis {#exr:08-rate-distortion-error-diagnosis}
> A solution minimizes H(Xhat). Diagnose.
>
> [!solution] {#sol:08-rate-distortion-error-diagnosis}
> The objective is I(X;Xhat), with distortion constraint.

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
