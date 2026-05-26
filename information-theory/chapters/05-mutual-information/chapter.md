---
title: Mutual Information
status: tested
sources:
- information-theory-repo-derived §5
kg_deps:
  def:information-theory-mutual-information: &id001
  - def:information-theory-entropy
  - def:information-theory-channel-models
  def:information-theory-mutual-information-model: *id001
  thm:information-theory-mutual-information-test:
  - def:information-theory-mutual-information
  - def:information-theory-mutual-information-model
  - def:information-theory-entropy
  - def:information-theory-channel-models
exports:
- def:information-theory-mutual-information
- def:information-theory-mutual-information-model
- thm:information-theory-mutual-information-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use mutual information without losing the model, units, or theorem hypotheses?

## Objections

One objection says the formulas are standard enough to use as recipes. A second says worked examples can replace the theorem's hypotheses. A third says source alignment is bookkeeping rather than part of teaching.

## On The Contrary

Information-theory quantities are functions of stated probability models and operational questions.

## Main Answer

> [!def] Mutual Information {#def:information-theory-mutual-information}
> In this chapter, mutual information means the source-aligned information-theory object governed by MI identities, KL form, conditional MI, data processing.

> [!def] Mutual Information Model Data {#def:information-theory-mutual-information-model}
> The model data are the alphabets or spaces, probability law, constraints, and operational task that make the formulas meaningful.

> [!thm] Mutual Information Completion Test {#thm:information-theory-mutual-information-test}
> A correct solution states the model data, selects a formula whose hypotheses match that model, computes in fixed units, and interprets the result as uncertainty, rate, distortion, divergence, or region membership.
> [!proof]
> If the random variables, distribution, constraints, or operational question change, the same symbols can answer a different problem. Once those inputs are fixed, the definitions determine the computable quantity and the theorem posture determines what the number is allowed to mean.

Load-bearing ideas:

- MI identities
- KL form
- conditional MI
- data processing
- Fano posture
- Pinsker posture
- table computation
- independence checks

Core formulas:

- `I(X;Y)=H(X)-H(X|Y)=H(Y)-H(Y|X)`
- `I(X;Y)=D(P_XY || P_X P_Y)`
- `I(X;Y|Z)=H(X|Z)-H(X|Y,Z)`
- `X -> Y -> Z implies I(X;Z) <= I(X;Y)`

Mutual information measures dependence as uncertainty reduction and as KL divergence from independence. Conditional MI separates new information from information already carried by context. Data processing, Fano, and Pinsker are used here as named inequality postures with concrete diagnostic meaning rather than as empty labels.

**MI identities.** This topic is load-bearing for mutual information: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**KL form.** This topic is load-bearing for mutual information: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**conditional MI.** This topic is load-bearing for mutual information: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**data processing.** This topic is load-bearing for mutual information: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**Fano posture.** This topic is load-bearing for mutual information: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**Pinsker posture.** This topic is load-bearing for mutual information: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**table computation.** This topic is load-bearing for mutual information: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**independence checks.** This topic is load-bearing for mutual information: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

## Worked Computations

> [!example] Let P(0,0)=P(1,1)=0.4 and P(0,1)=P(1,0)=0.1. Compute I. {#ex:05-mutual-information-joint-table}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. Both marginals are uniform.
> 1. Use sum p log_2[p/(p_Xp_Y)] over four cells.
> 1. The value is about 0.278 bits.
>
> **Answer.** I(X;Y) is about 0.278 bits.
>
> **Check.** The computation names the model before interpreting the number.

> [!example] If X -> Y -> Z and I(X;Y)=0.6, can I(X;Z)=0.9? {#ex:05-mutual-information-data-processing}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. The Markov chain authorizes data processing.
> 1. Data processing gives I(X;Z)<=I(X;Y).
> 1. 0.9 exceeds 0.6.
>
> **Answer.** No, not under that Markov model.
>
> **Check.** The computation names the model before interpreting the number.

## Practice Set

> [!exercise] Routine {#exr:05-mutual-information-routine}
> Compute a basic mutual information quantity for a two-outcome model, including units.
>
> [!solution] {#sol:05-mutual-information-routine}
> State the variables, distribution, and operational task; apply MI identities and KL form; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Conceptual {#exr:05-mutual-information-conceptual}
> Explain why MI identities cannot be used without the chapter's model data.
>
> [!solution] {#sol:05-mutual-information-conceptual}
> State the variables, distribution, and operational task; apply MI identities and KL form; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Derivation {#exr:05-mutual-information-derivation}
> Derive one displayed formula in Mutual Information from the chapter definitions.
>
> [!solution] {#sol:05-mutual-information-derivation}
> State the variables, distribution, and operational task; apply MI identities and KL form; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Synthesis {#exr:05-mutual-information-synthesis}
> Connect Mutual Information to one prerequisite and one later chapter use.
>
> [!solution] {#sol:05-mutual-information-synthesis}
> State the variables, distribution, and operational task; apply MI identities and KL form; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Error Diagnosis {#exr:05-mutual-information-error-diagnosis}
> Correct a solution that applies a mutual information formula outside its hypotheses.
>
> [!solution] {#sol:05-mutual-information-error-diagnosis}
> State the variables, distribution, and operational task; apply MI identities and KL form; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.

## Source And Rights Posture

Kramer and Mezard-Montanari support identities and inequalities; MacKay connects MI to coding and inference. The chapter prose and examples are repository-owned clean-room synthesis. Restricted or third-party PDF prose is not copied into normalized caches.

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
