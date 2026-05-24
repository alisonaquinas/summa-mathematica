---
title: Channel Models
status: tested
sources:
  - information-theory-repo-derived §3
kg_deps:
  def:information-theory-channel-models: []
  thm:information-theory-channel-models-test:
    - def:information-theory-channel-models
exports:
  - def:information-theory-channel-models
  - thm:information-theory-channel-models-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What data define a noisy channel before capacity is discussed?

## Objections

One objection says formulas can be used as recipes. A second says examples can
skip model assumptions because the notation is familiar. A third says
operational meaning can wait until after computation.

## On The Contrary

A channel is a conditional distribution. It becomes a joint distribution only after an input law is supplied.

## Main Answer

> [!def] Channel Models {#def:information-theory-channel-models}
> A discrete memoryless channel is a conditional law W(y|x). With input law p(x), it induces p(x,y)=p(x)W(y|x), p(y)=sum_x p(x)W(y|x), and posteriors p(x|y) when p(y)>0.

> [!thm] Channel Models Completion Test {#thm:information-theory-channel-models-test}
> A channel-model answer must state alphabets, transition probabilities, input law when needed, and the performance event being measured.
> [!proof]
> Information-theory quantities are functions of stated probability models.
> Once the model, units, and operational question are fixed, the formula has a
> determinate meaning. If one is missing, the same symbols can answer a
> different problem.

Load-bearing ideas:

- communication system model
- DMC matrix
- BSC
- BEC
- Z channel
- output law
- posterior law
- AWGN boundary

Core formulas:

- `p(x,y)=p(x)W(y|x)`
- `p(y)=sum_x p(x)W(y|x)`
- `BSC(p): flip with probability p`
- `BEC(e): erase with probability e`
- `AWGN: Y=X+Z with power constraint`

Shannon separates source, transmitter, channel, receiver, and destination. Confusing those layers causes wrong probability and capacity calculations.

A BSC flips bits; a BEC either reports the correct bit or an erasure mark. These are different receiver information patterns.

Mutual information and error probability depend on both W and p(x). Capacity later optimizes over admissible p(x).

## Worked Computations

> [!example] A BSC has flip probability 0.1 and P(X=1)=0.7. Compute P(Y=1). {#ex:03-channel-models-bsc-output}
> **Setup.** Y=1 comes from unflipped 1 or flipped 0.
>
> **Steps.**
>
> 1. P(Y=1)=0.7*0.9+0.3*0.1.
> 1. The value is 0.66.
>
> **Answer.** P(Y=1)=0.66.
>
> **Check.** The output bias is closer to fair than the input bias.
> [!example] A BEC has erasure probability 0.2 and fair input. What is P(X=1|Y=?)? {#ex:03-channel-models-bec-posterior}
> **Setup.** An erasure gives no bit preference under fair input.
>
> **Steps.**
>
> 1. P(X=1,Y=?)=0.5*0.2=0.1.
> 1. P(Y=?)=0.2.
> 1. Bayes gives 0.5.
>
> **Answer.** P(X=1|Y=?)=0.5.
>
> **Check.** A non-erased output would determine X exactly.

## Practice Set

> [!exercise] Routine {#exr:03-channel-models-routine}
> For BSC(0.2) with P(X=1)=0.4, compute P(Y=1).
>
> [!solution] {#sol:03-channel-models-routine}
> P(Y=1)=0.4*0.8+0.6*0.2=0.44.
> [!exercise] Conceptual {#exr:03-channel-models-conceptual}
> Contrast an erasure with a flip.
>
> [!solution] {#sol:03-channel-models-conceptual}
> A flip produces a plausible wrong bit; an erasure identifies the unknown positions.
> [!exercise] Derivation {#exr:03-channel-models-derivation}
> Write the fair-input BSC(p) joint table.
>
> [!solution] {#sol:03-channel-models-derivation}
> Entries are (1-p)/2, p/2, p/2, (1-p)/2.
> [!exercise] Synthesis {#exr:03-channel-models-synthesis}
> Why does AWGN capacity need a power constraint?
>
> [!solution] {#sol:03-channel-models-synthesis}
> Without constraining E[X^2], arbitrarily large signals can overwhelm fixed noise.
> [!exercise] Error Diagnosis {#exr:03-channel-models-error-diagnosis}
> A student computes p(y)=W(y|0)+W(y|1). Diagnose.
>
> [!solution] {#sol:03-channel-models-error-diagnosis}
> They omitted p(x). Correct: p(y)=sum_x p(x)W(y|x).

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
