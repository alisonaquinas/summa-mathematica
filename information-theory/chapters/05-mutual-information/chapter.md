---
title: Mutual Information
status: tested
sources:
  - information-theory-repo-derived §5
kg_deps:
  def:information-theory-mutual-information: []
  thm:information-theory-mutual-information-test:
    - def:information-theory-mutual-information
exports:
  - def:information-theory-mutual-information
  - thm:information-theory-mutual-information-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does mutual information measure dependence without becoming correlation?

## Objections

One objection says formulas can be used as recipes. A second says examples can
skip model assumptions because the notation is familiar. A third says
operational meaning can wait until after computation.

## On The Contrary

Mutual information is zero exactly at independence for discrete variables; it is not restricted to linear association.

## Main Answer

> [!def] Mutual Information {#def:information-theory-mutual-information}
> Mutual information is I(X;Y)=sum_{x,y} p(x,y)log[p(x,y)/(p(x)p(y))]. Equivalently, I(X;Y)=H(X)-H(X|Y)=H(Y)-H(Y|X)=D(p_{XY}||p_X p_Y).

> [!thm] Mutual Information Completion Test {#thm:information-theory-mutual-information-test}
> A mutual-information answer must state the joint law, choose a suitable identity, handle zero cells correctly, and check nonnegativity and independence behavior.
> [!proof]
> Information-theory quantities are functions of stated probability models.
> Once the model, units, and operational question are fixed, the formula has a
> determinate meaning. If one is missing, the same symbols can answer a
> different problem.

Load-bearing ideas:

- MI formulas
- KL form
- entropy identities
- conditional MI
- independence
- data processing
- Fano
- Pinsker

Core formulas:

- `I(X;Y)=H(X)+H(Y)-H(X,Y)`
- `I(X;Y)=D(p_{XY}||p_X p_Y)`
- `I(X;Y|Z)=H(X|Z)-H(X|Y,Z)`
- `X->Y->Z implies I(X;Z)<=I(X;Y)`

The KL form compares the actual joint law to the product law that would hold under independence. This gives I(X;Y)>=0 and equality exactly at independence.

Entropy identities make channel computations fast: fair-input BSC gives I=1-H_2(p), and fair-input BEC gives I=1-e.

Conditional MI measures dependence remaining after side information. Data processing checks that local postprocessing cannot create information about the original variable.

## Worked Computations

> [!example] Compute I(X;Y) for p(0,0)=0.4, p(0,1)=0.1, p(1,0)=0.1, p(1,1)=0.4. {#ex:05-mutual-information-table}
> **Setup.** Both marginals are fair.
>
> **Steps.**
>
> 1. Use sum p log_2(p/0.25).
> 1. Two 0.4 cells and two 0.1 cells give about 0.278 bits.
>
> **Answer.** I(X;Y) is about 0.278 bits.
>
> **Check.** Positive association gives positive MI below one bit.
> [!example] A fair bit goes through BEC(0.25). Compute I(X;Y). {#ex:05-mutual-information-bec}
> **Setup.** Use I=H(X)-H(X|Y).
>
> **Steps.**
>
> 1. H(X)=1.
> 1. Erasure leaves 1 bit with probability 0.25.
> 1. H(X|Y)=0.25.
>
> **Answer.** I(X;Y)=0.75 bit.
>
> **Check.** This equals BEC capacity for fair input.

## Practice Set

> [!exercise] Routine {#exr:05-mutual-information-routine}
> If H(X)=2 and H(X|Y)=0.6, compute I(X;Y).
>
> [!solution] {#sol:05-mutual-information-routine}
> I=1.4 bits.
> [!exercise] Conceptual {#exr:05-mutual-information-conceptual}
> Why can MI detect zero-correlation dependence?
>
> [!solution] {#sol:05-mutual-information-conceptual}
> MI compares full joint law with product law, not only a linear second moment.
> [!exercise] Derivation {#exr:05-mutual-information-derivation}
> Derive I=H(X)+H(Y)-H(X,Y).
>
> [!solution] {#sol:05-mutual-information-derivation}
> Use H(X|Y)=H(X,Y)-H(Y).
> [!exercise] Synthesis {#exr:05-mutual-information-synthesis}
> For fair-input BSC(0.25), compute I.
>
> [!solution] {#sol:05-mutual-information-synthesis}
> I=1-H_2(0.25), about 0.189 bits.
> [!exercise] Error Diagnosis {#exr:05-mutual-information-error-diagnosis}
> A table computation gives negative MI. Name likely errors.
>
> [!solution] {#sol:05-mutual-information-error-diagnosis}
> Wrong marginals, reversed log ratio, or invalid rounded probabilities.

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
