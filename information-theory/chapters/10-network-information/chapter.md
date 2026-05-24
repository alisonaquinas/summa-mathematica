---
title: Network Information
status: tested
sources:
  - information-theory-repo-derived §10
kg_deps:
  def:information-theory-network-information: []
  thm:information-theory-network-information-test:
    - def:information-theory-network-information
exports:
  - def:information-theory-network-information
  - thm:information-theory-network-information-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do information limits change when encoders or senders are distributed?

## Objections

One objection says formulas can be used as recipes. A second says examples can
skip model assumptions because the notation is familiar. A third says
operational meaning can wait until after computation.

## On The Contrary

Network information theory gives regions, not usually one scalar rate.

## Main Answer

> [!def] Network Information {#def:information-theory-network-information}
> Network information theory often gives rate regions. Slepian-Wolf requires R1>=H(X|Y), R2>=H(Y|X), and R1+R2>=H(X,Y). A two-user MAC has R1<=I(X1;Y|X2), R2<=I(X2;Y|X1), and R1+R2<=I(X1,X2;Y) for a fixed input law.

> [!thm] Network Information Completion Test {#thm:information-theory-network-information-test}
> A network answer must name the model, list every rate inequality, compute the required quantities, and check the whole tuple.
> [!proof]
> Information-theory quantities are functions of stated probability models.
> Once the model, units, and operational question are fixed, the formula has a
> determinate meaning. If one is missing, the same symbols can answer a
> different problem.

Load-bearing ideas:

- Slepian-Wolf
- distributed source coding
- MAC region
- rate tuples
- sum-rate constraints
- Gaussian MAC
- time sharing
- joint decoding

Core formulas:

- `R1>=H(X|Y)`
- `R2>=H(Y|X)`
- `R1+R2>=H(X,Y)`
- `R1+R2<=I(X1,X2;Y)`
- `Gaussian MAC sum <= (1/2)log_2(1+(P1+P2)/N)`

Separate encoders can exploit correlation at a joint decoder, but the sum rate must still cover joint entropy.

Multiple-access channels can fail by sum-rate overload even when individual rates pass.

Time sharing convexifies regions by alternating strategies.

## Worked Computations

> [!example] Given H(X|Y)=0.4, H(Y|X)=0.7, H(X,Y)=1.5, test (0.5,0.9). {#ex:10-network-information-slepian}
> **Setup.** Check all inequalities.
>
> **Steps.**
>
> 1. Individual bounds pass.
> 1. Sum is 1.4<1.5.
>
> **Answer.** Not feasible.
>
> **Check.** The sum-rate constraint is independent.
> [!example] MAC bounds R1<=1, R2<=0.8, R1+R2<=1.2. Test (0.6,0.7). {#ex:10-network-information-mac}
> **Setup.** Check individual and sum constraints.
>
> **Steps.**
>
> 1. Individual bounds pass.
> 1. Sum is 1.3>1.2.
>
> **Answer.** Outside the region.
>
> **Check.** Individual feasibility is insufficient.

## Practice Set

> [!exercise] Routine {#exr:10-network-information-routine}
> Slepian-Wolf bounds 0.2, 0.3, 1.1. Test (0.4,0.8).
>
> [!solution] {#sol:10-network-information-routine}
> Sum is 1.2 and individual bounds pass, so feasible.
> [!exercise] Conceptual {#exr:10-network-information-conceptual}
> Why can R1 be below H(X)?
>
> [!solution] {#sol:10-network-information-conceptual}
> The decoder also has correlated Y information through the other description.
> [!exercise] Derivation {#exr:10-network-information-derivation}
> Explain MAC sum-rate constraint.
>
> [!solution] {#sol:10-network-information-derivation}
> The receiver must distinguish message pairs, so total rate is bounded by joint information to Y.
> [!exercise] Synthesis {#exr:10-network-information-synthesis}
> Gaussian MAC P1=3, P2=1, N=1. Compute sum bound.
>
> [!solution] {#sol:10-network-information-synthesis}
> 0.5 log_2 5, about 1.161 bits/use.
> [!exercise] Error Diagnosis {#exr:10-network-information-error-diagnosis}
> A solution checks only individual MAC bounds. Diagnose.
>
> [!solution] {#sol:10-network-information-error-diagnosis}
> It omitted the sum-rate inequality.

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
