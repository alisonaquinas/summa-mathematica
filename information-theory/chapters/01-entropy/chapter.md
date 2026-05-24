---
title: Entropy
status: tested
sources:
  - information-theory-repo-derived §1
kg_deps:
  def:information-theory-entropy: []
  thm:information-theory-entropy-test:
    - def:information-theory-entropy
exports:
  - def:information-theory-entropy
  - thm:information-theory-entropy-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What does entropy measure, and how do computations keep units and conditioning straight?

## Objections

One objection says formulas can be used as recipes. A second says examples can
skip model assumptions because the notation is familiar. A third says
operational meaning can wait until after computation.

## On The Contrary

Entropy is a functional of a probability law. It is not a free-standing label for disorder.

## Main Answer

> [!def] Entropy {#def:information-theory-entropy}
> For a finite random variable X with mass p(x), self-information is i(x) = -log p(x), and Shannon entropy is H(X) = E i(X) = -sum_x p(x)log p(x). Base 2 gives bits; base e gives nats. Joint entropy uses p(x,y), and conditional entropy is H(X|Y)=sum_y p(y)H(X|Y=y).

> [!thm] Entropy Completion Test {#thm:information-theory-entropy-test}
> An entropy answer must state the distribution, log base, zero-probability convention 0 log 0 = 0, and whether the target is marginal, joint, conditional, or per-symbol rate.
> [!proof]
> Information-theory quantities are functions of stated probability models.
> Once the model, units, and operational question are fixed, the formula has a
> determinate meaning. If one is missing, the same symbols can answer a
> different problem.

Load-bearing ideas:

- self-information
- Shannon entropy
- binary entropy H_2(p)
- joint entropy
- conditional entropy
- chain rule
- entropy rate
- units

Core formulas:

- `i(x)=-log p(x)`
- `H(X)=-sum_x p(x)log p(x)`
- `H_2(p)=-p log p-(1-p)log(1-p)`
- `H(X,Y)=H(X)+H(Y|X)`
- `H(X|Y)=H(X,Y)-H(Y)`
- `H_rate=lim_n H(X_1,...,X_n)/n`

Entropy is expected ideal code length under the stated distribution. Rare outcomes carry more self-information, but entropy averages before the outcome is known.

For probabilities (1/2,1/4,1/4), H(X)=1/2*1+1/4*2+1/4*2=1.5 bits, below log_2 3 because the source is not uniform.

Conditioning cannot increase average uncertainty for finite variables. It leaves entropy unchanged under independence and gives H(X|Y)=0 when Y determines X.

For a stationary binary Markov source that flips with probability 0.1, the entropy rate is H_2(0.1), about 0.469 bits per symbol, not one bit per symbol.

## Worked Computations

> [!example] A die has p(1)=1/2 and p(2)=...=p(6)=1/10. Compute H(X) in bits. {#ex:01-entropy-loaded-die}
> **Setup.** Use H(X)=-sum p log_2 p.
>
> **Steps.**
>
> 1. Face 1 contributes 0.5.
> 1. Each other face contributes 0.1 log_2 10, about 0.3322.
> 1. Total is 0.5+5(0.3322)=2.161 bits.
>
> **Answer.** H(X) is about 2.161 bits.
>
> **Check.** It is below log_2 6 because the distribution is uneven.
> [!example] Let Y be a fair bit and X=Y with probability 3/4, flipped with probability 1/4. Find H(X|Y). {#ex:01-entropy-conditional}
> **Setup.** Given Y, X has error probability 1/4.
>
> **Steps.**
>
> 1. For each y, X has masses 3/4 and 1/4.
> 1. H(X|Y=y)=H_2(1/4).
> 1. H_2(1/4) is about 0.811 bits.
>
> **Answer.** H(X|Y) is about 0.811 bits.
>
> **Check.** Since X is fair, H(X)=1 bit, so conditioning reduced uncertainty.

## Practice Set

> [!exercise] Routine {#exr:01-entropy-routine}
> Compute entropy in bits for probabilities (1/2,1/4,1/8,1/8).
>
> [!solution] {#sol:01-entropy-routine}
> H=0.5*1+0.25*2+0.125*3+0.125*3=1.75 bits.
> [!exercise] Conceptual {#exr:01-entropy-conceptual}
> Explain why base e logs change units but not entropy orderings.
>
> [!solution] {#sol:01-entropy-conceptual}
> Natural-log entropy equals bit entropy times ln 2, a positive constant.
> [!exercise] Derivation {#exr:01-entropy-derivation}
> Show H(X|Y)=0 when X is a function of Y.
>
> [!solution] {#sol:01-entropy-derivation}
> Each conditional law X|Y=y is a point mass, so each conditional entropy is zero.
> [!exercise] Synthesis {#exr:01-entropy-synthesis}
> A binary Markov source flips with probability 0.2. Give its entropy rate.
>
> [!solution] {#sol:01-entropy-synthesis}
> Given the previous symbol, the next symbol has distribution (0.8,0.2), so the rate is H_2(0.2), about 0.722 bits/symbol.
> [!exercise] Error Diagnosis {#exr:01-entropy-error-diagnosis}
> A solution says H(X,Y)=H(X)+H(Y) always. Diagnose.
>
> [!solution] {#sol:01-entropy-error-diagnosis}
> That equality needs independence. In general H(X,Y)=H(X)+H(Y|X).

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
