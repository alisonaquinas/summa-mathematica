---
title: Statistical Learning Links
status: tested
sources:
  - information-theory-repo-derived §11
kg_deps:
  def:information-theory-statistical-learning-links: []
  thm:information-theory-statistical-learning-links-test:
    - def:information-theory-statistical-learning-links
exports:
  - def:information-theory-statistical-learning-links
  - thm:information-theory-statistical-learning-links-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Which learning quantities are information-theoretic, and when should the problem hand off to statistics or machine learning?

## Objections

One objection says formulas can be used as recipes. A second says examples can
skip model assumptions because the notation is familiar. A third says
operational meaning can wait until after computation.

## On The Contrary

Information theory explains loss and dependence; it does not train or validate models by itself.

## Main Answer

> [!def] Statistical Learning Links {#def:information-theory-statistical-learning-links}
> For data from p and predictive model q, log loss is -log q(X), and expected log loss is cross-entropy H(p,q)=H(p)+D(p||q). Mutual information measures dependence; information bottleneck balances compression I(X;T) against retained label information I(T;Y).

> [!thm] Statistical Learning Links Completion Test {#thm:information-theory-statistical-learning-links-test}
> A learning-link answer must state probabilistic objects, compute log-loss, cross-entropy, KL, or MI, and separate information-theory interpretation from empirical model training.
> [!proof]
> Information-theory quantities are functions of stated probability models.
> Once the model, units, and operational question are fixed, the formula has a
> determinate meaning. If one is missing, the same symbols can answer a
> different problem.

Load-bearing ideas:

- log loss
- cross-entropy
- KL model comparison
- MI dependence
- information bottleneck
- MDL
- Bayesian evidence bridge
- handoff boundaries

Core formulas:

- `E_p[-log q(X)]=H(p,q)`
- `excess log loss = D(p||q)`
- `bottleneck trades I(X;T) and I(T;Y)`
- `MDL balances fit and complexity`

MacKay's bridge to inference uses coding interpretations of probability. Higher probability for observed data means shorter log-loss code length.

Cross-entropy training estimates expected log loss; optimization and generalization are learning questions.

MI can describe feature dependence, but sample estimation requires statistical assumptions.

## Worked Computations

> [!example] Empirical p(1)=0.8. Compare q_A(1)=0.7 and q_B(1)=0.9. {#ex:11-statistical-learning-links-logloss}
> **Setup.** Compute H(p,q).
>
> **Steps.**
>
> 1. A gives about 0.881 bits.
> 1. B gives about 0.785 bits.
>
> **Answer.** B has lower expected log loss.
>
> **Check.** This is a population cross-entropy comparison.
> [!example] Compare T1 with I(X;T)=4, I(T;Y)=1.5 and T2 with 2, 1.3 under I(X;T)-2I(T;Y). {#ex:11-statistical-learning-links-bottleneck}
> **Setup.** Lower is better.
>
> **Steps.**
>
> 1. T1 objective is 1.
> 1. T2 objective is -0.6.
>
> **Answer.** T2 is preferred.
>
> **Check.** Different beta can change the answer.

## Practice Set

> [!exercise] Routine {#exr:11-statistical-learning-links-routine}
> For p=(0.6,0.4), q=(0.5,0.5), compute cross-entropy.
>
> [!solution] {#sol:11-statistical-learning-links-routine}
> It is 1 bit.
> [!exercise] Conceptual {#exr:11-statistical-learning-links-conceptual}
> Why is low training cross-entropy not a generalization theorem?
>
> [!solution] {#sol:11-statistical-learning-links-conceptual}
> It is empirical; generalization needs assumptions on samples, model class, and validation.
> [!exercise] Derivation {#exr:11-statistical-learning-links-derivation}
> Show excess expected log loss equals D(p||q).
>
> [!solution] {#sol:11-statistical-learning-links-derivation}
> H(p,q)-H(p)=D(p||q).
> [!exercise] Synthesis {#exr:11-statistical-learning-links-synthesis}
> When should an MI feature-ranking task hand off to ML?
>
> [!solution] {#sol:11-statistical-learning-links-synthesis}
> Computation from a stated joint law stays here; estimation and performance validation hand off.
> [!exercise] Error Diagnosis {#exr:11-statistical-learning-links-error-diagnosis}
> A student maximizes I(X;T) only for bottleneck. Correct it.
>
> [!solution] {#sol:11-statistical-learning-links-error-diagnosis}
> Bottleneck balances compression of X and prediction of Y.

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
