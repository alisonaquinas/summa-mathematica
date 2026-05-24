---
title: Information Geometry
status: tested
sources:
  - information-theory-repo-derived §9
kg_deps:
  def:information-theory-information-geometry: []
  thm:information-theory-information-geometry-test:
    - def:information-theory-information-geometry
exports:
  - def:information-theory-information-geometry
  - thm:information-theory-information-geometry-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do KL divergence, cross-entropy, and maximum entropy create geometry on probability models?

## Objections

One objection says formulas can be used as recipes. A second says examples can
skip model assumptions because the notation is familiar. A third says
operational meaning can wait until after computation.

## On The Contrary

KL is a directional discrepancy, not a symmetric distance.

## Main Answer

> [!def] Information Geometry {#def:information-theory-information-geometry}
> For distributions p and q on the same finite alphabet, D(p||q)=sum_x p(x)log[p(x)/q(x)] when q is positive wherever p is positive. Cross-entropy is H(p,q)=-sum_x p(x)log q(x)=H(p)+D(p||q).

> [!thm] Information Geometry Completion Test {#thm:information-theory-information-geometry-test}
> An information-geometry answer must state the probability simplex or model family, check supports, compute KL directionally, and name the constraint or projection.
> [!proof]
> Information-theory quantities are functions of stated probability models.
> Once the model, units, and operational question are fixed, the formula has a
> determinate meaning. If one is missing, the same symbols can answer a
> different problem.

Load-bearing ideas:

- KL divergence
- cross-entropy
- support mismatch
- log-sum inequality
- convexity
- maximum entropy
- projection posture
- Fisher boundary

Core formulas:

- `D(p||q)>=0`
- `H(p,q)=H(p)+D(p||q)`
- `coarse-graining cannot increase KL`
- `maximum entropy depends on stated constraints`

Information geometry compares distributions and model families using divergence. Direction matters: D(p||q) and D(q||p) answer different coding questions.

Cross-entropy is expected log loss under q for data from p. Minimizing it over q is equivalent to minimizing D(p||q).

Maximum entropy selects the least-committal law under stated constraints.

## Worked Computations

> [!example] Compute D((1/2,1/2)||(3/4,1/4)) in bits. {#ex:09-information-geometry-kl}
> **Setup.** Use sum p log_2(p/q).
>
> **Steps.**
>
> 1. 0.5 log_2(2/3)+0.5 log_2 2.
> 1. Value is about 0.208 bits.
>
> **Answer.** D is about 0.208 bits.
>
> **Check.** The reverse divergence is different.
> [!example] For p=(0.8,0.2), q=(0.6,0.4), compute cross-entropy. {#ex:09-information-geometry-crossentropy}
> **Setup.** Use -sum p log_2 q.
>
> **Steps.**
>
> 1. -0.8 log_2 0.6 -0.2 log_2 0.4.
> 1. Value is about 0.854 bits.
>
> **Answer.** Cross-entropy is about 0.854 bits.
>
> **Check.** It exceeds H(p) by D(p||q).

## Practice Set

> [!exercise] Routine {#exr:09-information-geometry-routine}
> Compute D((0.9,0.1)||(0.5,0.5)) in bits.
>
> [!solution] {#sol:09-information-geometry-routine}
> About 0.299 bits.
> [!exercise] Conceptual {#exr:09-information-geometry-conceptual}
> Why is D(p||q) infinite if p(x)>0 and q(x)=0?
>
> [!solution] {#sol:09-information-geometry-conceptual}
> q assigns impossible status to an event p can generate, causing infinite log loss.
> [!exercise] Derivation {#exr:09-information-geometry-derivation}
> Show minimizing H(p,q) over q equals minimizing D(p||q).
>
> [!solution] {#sol:09-information-geometry-derivation}
> H(p) is fixed in H(p,q)=H(p)+D(p||q).
> [!exercise] Synthesis {#exr:09-information-geometry-synthesis}
> Binary alphabet with P(X=1)=m: maximum entropy distribution?
>
> [!solution] {#sol:09-information-geometry-synthesis}
> The constraint fixes p=(1-m,m); entropy is H_2(m).
> [!exercise] Error Diagnosis {#exr:09-information-geometry-error-diagnosis}
> A student symmetrizes KL and calls it KL. Diagnose.
>
> [!solution] {#sol:09-information-geometry-error-diagnosis}
> The symmetrized value is not KL; KL is directional.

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
