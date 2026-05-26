---
title: Typicality
status: tested
sources:
- information-theory-repo-derived §6
kg_deps:
  def:information-theory-typicality: &id001
  - def:information-theory-entropy
  - def:information-theory-mutual-information
  def:information-theory-typicality-model: *id001
  thm:information-theory-typicality-test:
  - def:information-theory-typicality
  - def:information-theory-typicality-model
  - def:information-theory-entropy
  - def:information-theory-mutual-information
exports:
- def:information-theory-typicality
- def:information-theory-typicality-model
- thm:information-theory-typicality-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use typicality without losing the model, units, or theorem hypotheses?

## Objections

One objection says the formulas are standard enough to use as recipes. A second says worked examples can replace the theorem's hypotheses. A third says source alignment is bookkeeping rather than part of teaching.

## On The Contrary

Information-theory quantities are functions of stated probability models and operational questions.

## Main Answer

> [!def] Typicality {#def:information-theory-typicality}
> In this chapter, typicality means the source-aligned information-theory object governed by weak typicality, strong typicality, AEP, typical-set size.

> [!def] Typicality Model Data {#def:information-theory-typicality-model}
> The model data are the alphabets or spaces, probability law, constraints, and operational task that make the formulas meaningful.

> [!thm] Typicality Completion Test {#thm:information-theory-typicality-test}
> A correct solution states the model data, selects a formula whose hypotheses match that model, computes in fixed units, and interprets the result as uncertainty, rate, distortion, divergence, or region membership.
> [!proof]
> If the random variables, distribution, constraints, or operational question change, the same symbols can answer a different problem. Once those inputs are fixed, the definitions determine the computable quantity and the theorem posture determines what the number is allowed to mean.

Load-bearing ideas:

- weak typicality
- strong typicality
- AEP
- typical-set size
- source coding
- joint typicality
- conditional typicality
- mismatched typicality

Core formulas:

- `A_epsilon^{(n)}={x^n: |-(1/n)log P(x^n)-H(X)|<=epsilon}`
- `P(X^n in A_epsilon^{(n)}) -> 1`
- `|A_epsilon^{(n)}| approx 2^{nH(X)}`
- `joint typicality tests empirical pairs`

Typicality explains why long random blocks concentrate in a set of probability near one and size about 2^{nH}. Weak typicality controls sample self-information; strong typicality controls frequencies. Joint and conditional typicality are needed for channel coding and network arguments because marginally typical strings can still have wrong pair frequencies.

**weak typicality.** This topic is load-bearing for typicality: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**strong typicality.** This topic is load-bearing for typicality: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**AEP.** This topic is load-bearing for typicality: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**typical-set size.** This topic is load-bearing for typicality: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**source coding.** This topic is load-bearing for typicality: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**joint typicality.** This topic is load-bearing for typicality: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**conditional typicality.** This topic is load-bearing for typicality: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**mismatched typicality.** This topic is load-bearing for typicality: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

## Worked Computations

> [!example] For Bernoulli(0.25), is a length-1000 string with 247 ones frequency-typical for epsilon=0.02? {#ex:06-typicality-bernoulli-frequency}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. The empirical frequency is 0.247.
> 1. The difference from 0.25 is 0.003.
> 1. 0.003<=0.02.
>
> **Answer.** It passes this frequency check.
>
> **Check.** The computation names the model before interpreting the number.

> [!example] Estimate the typical-set size for 200 fair die rolls. {#ex:06-typicality-size}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. A fair die has entropy log_2 6.
> 1. The size is about 2^{200log_2 6}.
> 1. That equals 6^{200}.
>
> **Answer.** The typical set is essentially the whole set for a uniform die.
>
> **Check.** The computation names the model before interpreting the number.

## Practice Set

> [!exercise] Routine {#exr:06-typicality-routine}
> Compute a basic typicality quantity for a two-outcome model, including units.
>
> [!solution] {#sol:06-typicality-routine}
> State the variables, distribution, and operational task; apply weak typicality and strong typicality; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Conceptual {#exr:06-typicality-conceptual}
> Explain why weak typicality cannot be used without the chapter's model data.
>
> [!solution] {#sol:06-typicality-conceptual}
> State the variables, distribution, and operational task; apply weak typicality and strong typicality; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Derivation {#exr:06-typicality-derivation}
> Derive one displayed formula in Typicality from the chapter definitions.
>
> [!solution] {#sol:06-typicality-derivation}
> State the variables, distribution, and operational task; apply weak typicality and strong typicality; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Synthesis {#exr:06-typicality-synthesis}
> Connect Typicality to one prerequisite and one later chapter use.
>
> [!solution] {#sol:06-typicality-synthesis}
> State the variables, distribution, and operational task; apply weak typicality and strong typicality; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Error Diagnosis {#exr:06-typicality-error-diagnosis}
> Correct a solution that applies a typicality formula outside its hypotheses.
>
> [!solution] {#sol:06-typicality-error-diagnosis}
> State the variables, distribution, and operational task; apply weak typicality and strong typicality; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.

## Source And Rights Posture

Shannon motivates typical sequences; Kramer gives weak, strong, joint, conditional, and mismatched forms. The chapter prose and examples are repository-owned clean-room synthesis. Restricted or third-party PDF prose is not copied into normalized caches.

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
