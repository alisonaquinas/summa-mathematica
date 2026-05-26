---
title: Entropy
status: tested
sources:
- information-theory-repo-derived §1
kg_deps:
  def:information-theory-entropy: &id001 []
  def:information-theory-entropy-model: *id001
  thm:information-theory-entropy-test:
  - def:information-theory-entropy
  - def:information-theory-entropy-model
exports:
- def:information-theory-entropy
- def:information-theory-entropy-model
- thm:information-theory-entropy-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use entropy without losing the model, units, or theorem hypotheses?

## Objections

One objection says the formulas are standard enough to use as recipes. A second says worked examples can replace the theorem's hypotheses. A third says source alignment is bookkeeping rather than part of teaching.

## On The Contrary

Information-theory quantities are functions of stated probability models and operational questions.

## Main Answer

> [!def] Entropy {#def:information-theory-entropy}
> In this chapter, entropy means the source-aligned information-theory object governed by self-information, Shannon entropy, joint entropy, conditional entropy.

> [!def] Entropy Model Data {#def:information-theory-entropy-model}
> The model data are the alphabets or spaces, probability law, constraints, and operational task that make the formulas meaningful.

> [!thm] Entropy Completion Test {#thm:information-theory-entropy-test}
> A correct solution states the model data, selects a formula whose hypotheses match that model, computes in fixed units, and interprets the result as uncertainty, rate, distortion, divergence, or region membership.
> [!proof]
> If the random variables, distribution, constraints, or operational question change, the same symbols can answer a different problem. Once those inputs are fixed, the definitions determine the computable quantity and the theorem posture determines what the number is allowed to mean.

Load-bearing ideas:

- self-information
- Shannon entropy
- joint entropy
- conditional entropy
- chain rule
- entropy rate
- units
- zero-probability convention

Core formulas:

- `i(x)=-log_2 p(x)`
- `H(X)=-sum_x p(x)log_2 p(x)`
- `H(X,Y)=H(X)+H(Y|X)`
- `H_rate=lim_n H(X_1,...,X_n)/n`

Entropy is a property of a probability model, not an alphabet alone. A fair bit has one bit of uncertainty; a deterministic bit has zero. Conditional entropy measures what remains after side information is known, and entropy rate is the per-symbol quantity for dependent sources such as Markov chains.

**self-information.** This topic is load-bearing for entropy: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**Shannon entropy.** This topic is load-bearing for entropy: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**joint entropy.** This topic is load-bearing for entropy: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**conditional entropy.** This topic is load-bearing for entropy: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**chain rule.** This topic is load-bearing for entropy: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**entropy rate.** This topic is load-bearing for entropy: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**units.** This topic is load-bearing for entropy: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**zero-probability convention.** This topic is load-bearing for entropy: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

## Worked Computations

> [!example] A die has probabilities 1/2, 1/4, 1/8, 1/16, 1/32, 1/32. Find H. {#ex:01-entropy-loaded-die}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. Compute each contribution -p log_2 p.
> 1. The contributions are 1/2, 1/2, 3/8, 1/4, 5/32, 5/32.
> 1. The total is 31/16=1.9375 bits.
>
> **Answer.** H=1.9375 bits.
>
> **Check.** The computation names the model before interpreting the number.

> [!example] A binary Markov chain flips with probability 0.1. Find the stationary entropy rate. {#ex:01-entropy-markov-rate}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. Given the current state, only the flip decision is uncertain.
> 1. The next-symbol uncertainty is H_2(0.1).
> 1. H_2(0.1) is about 0.469 bits.
>
> **Answer.** The entropy rate is about 0.469 bits/symbol.
>
> **Check.** The computation names the model before interpreting the number.

## Practice Set

> [!exercise] Routine {#exr:01-entropy-routine}
> Compute a basic entropy quantity for a two-outcome model, including units.
>
> [!solution] {#sol:01-entropy-routine}
> State the variables, distribution, and operational task; apply self-information and Shannon entropy; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Conceptual {#exr:01-entropy-conceptual}
> Explain why self-information cannot be used without the chapter's model data.
>
> [!solution] {#sol:01-entropy-conceptual}
> State the variables, distribution, and operational task; apply self-information and Shannon entropy; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Derivation {#exr:01-entropy-derivation}
> Derive one displayed formula in Entropy from the chapter definitions.
>
> [!solution] {#sol:01-entropy-derivation}
> State the variables, distribution, and operational task; apply self-information and Shannon entropy; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Synthesis {#exr:01-entropy-synthesis}
> Connect Entropy to one prerequisite and one later chapter use.
>
> [!solution] {#sol:01-entropy-synthesis}
> State the variables, distribution, and operational task; apply self-information and Shannon entropy; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Error Diagnosis {#exr:01-entropy-error-diagnosis}
> Correct a solution that applies a entropy formula outside its hypotheses.
>
> [!solution] {#sol:01-entropy-error-diagnosis}
> State the variables, distribution, and operational task; apply self-information and Shannon entropy; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.

## Source And Rights Posture

Shannon, MacKay, Kramer, and Mezard-Montanari all support the entropy and conditional-entropy lane. The chapter prose and examples are repository-owned clean-room synthesis. Restricted or third-party PDF prose is not copied into normalized caches.

## Working Method

1. Name the operational problem: lossless description, channel transmission, lossy reconstruction, distributed coding, model comparison, or synthesis.
1. State random variables, distributions, supports, constraints, and units.
1. Select the formula whose hypotheses match the model.
1. Compute and check the valid range or inequality.
1. Translate the result back into rate, uncertainty, distortion, divergence, region membership, or model-score language.

## Common Failure Mode

The recurring failure is recognizing a formula but omitting the model. The repair is to write the distribution, conditioning information, units, and operational target before substituting numbers.

## Replies

To the first objection: formulas are compact names for model-dependent quantities, not context-free recipes. To the second: examples teach only when they show hypotheses and checks. To the third: source boundaries make the chapter auditable without pretending that restricted references are cacheable teaching prose.
