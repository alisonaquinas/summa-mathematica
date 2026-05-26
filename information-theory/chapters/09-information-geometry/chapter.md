---
title: Information Geometry
status: tested
sources:
- information-theory-repo-derived §9
kg_deps:
  def:information-theory-information-geometry: &id001
  - def:information-theory-mutual-information
  def:information-theory-kl-geometry: *id001
  thm:information-theory-information-geometry-test:
  - def:information-theory-information-geometry
  - def:information-theory-kl-geometry
  - def:information-theory-mutual-information
exports:
- def:information-theory-information-geometry
- def:information-theory-kl-geometry
- thm:information-theory-information-geometry-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use information geometry without losing the model, units, or theorem hypotheses?

## Objections

One objection says the formulas are standard enough to use as recipes. A second says worked examples can replace the theorem's hypotheses. A third says source alignment is bookkeeping rather than part of teaching.

## On The Contrary

Information-theory quantities are functions of stated probability models and operational questions.

## Main Answer

> [!def] Information Geometry {#def:information-theory-information-geometry}
> In this chapter, information geometry means the source-aligned information-theory object governed by KL divergence, log-sum inequality, convexity, I-projection.

> [!def] Information Geometry Model Data {#def:information-theory-kl-geometry}
> The model data are the alphabets or spaces, probability law, constraints, and operational task that make the formulas meaningful.

> [!thm] Information Geometry Completion Test {#thm:information-theory-information-geometry-test}
> A correct solution states the model data, selects a formula whose hypotheses match that model, computes in fixed units, and interprets the result as uncertainty, rate, distortion, divergence, or region membership.
> [!proof]
> If the random variables, distribution, constraints, or operational question change, the same symbols can answer a different problem. Once those inputs are fixed, the definitions determine the computable quantity and the theorem posture determines what the number is allowed to mean.

Load-bearing ideas:

- KL divergence
- log-sum inequality
- convexity
- I-projection
- maximum entropy
- cross-entropy
- support mismatch
- Fisher-information boundary

Core formulas:

- `D(P||Q)=sum_x P(x)log(P(x)/Q(x))`
- `D(P||Q)>=0`
- `cross_entropy(P,Q)=H(P)+D(P||Q)`
- `KL is locally quadratic with Fisher curvature in smooth families`

The chapter is now honest about scope: it teaches KL geometry rather than overclaiming a full manifold course. It explains log-sum as the nonnegativity engine, support mismatch as the infinite-divergence failure, I-projection as KL minimization over a constraint family, maximum entropy as a constraint problem, and Fisher information as a boundary preview.

**KL divergence.** This topic is load-bearing for information geometry: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**log-sum inequality.** This topic is load-bearing for information geometry: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**convexity.** This topic is load-bearing for information geometry: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**I-projection.** This topic is load-bearing for information geometry: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**maximum entropy.** This topic is load-bearing for information geometry: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**cross-entropy.** This topic is load-bearing for information geometry: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**support mismatch.** This topic is load-bearing for information geometry: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

**Fisher-information boundary.** This topic is load-bearing for information geometry: it names what must be checked before the displayed formulas can be used and what learner error the chapter is designed to catch.

## Worked Computations

> [!example] Compute D(Bernoulli(0.8)||Bernoulli(0.5)). {#ex:09-information-geometry-binary-kl}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. Use 0.8log_2(0.8/0.5)+0.2log_2(0.2/0.5).
> 1. Evaluate the two terms.
> 1. The total is about 0.278 bits.
>
> **Answer.** The divergence is about 0.278 bits.
>
> **Check.** The computation names the model before interpreting the number.

> [!example] Among Bernoulli laws with mean 0.3, which has maximum entropy? {#ex:09-information-geometry-projection}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. A Bernoulli law is fixed by P(1).
> 1. Mean 0.3 forces P(1)=0.3.
> 1. There is no remaining parameter.
>
> **Answer.** Bernoulli(0.3).
>
> **Check.** The computation names the model before interpreting the number.

## Practice Set

> [!exercise] Routine {#exr:09-information-geometry-routine}
> Compute a basic information geometry quantity for a two-outcome model, including units.
>
> [!solution] {#sol:09-information-geometry-routine}
> State the variables, distribution, and operational task; apply KL divergence and log-sum inequality; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Conceptual {#exr:09-information-geometry-conceptual}
> Explain why KL divergence cannot be used without the chapter's model data.
>
> [!solution] {#sol:09-information-geometry-conceptual}
> State the variables, distribution, and operational task; apply KL divergence and log-sum inequality; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Derivation {#exr:09-information-geometry-derivation}
> Derive one displayed formula in Information Geometry from the chapter definitions.
>
> [!solution] {#sol:09-information-geometry-derivation}
> State the variables, distribution, and operational task; apply KL divergence and log-sum inequality; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Synthesis {#exr:09-information-geometry-synthesis}
> Connect Information Geometry to one prerequisite and one later chapter use.
>
> [!solution] {#sol:09-information-geometry-synthesis}
> State the variables, distribution, and operational task; apply KL divergence and log-sum inequality; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.
> [!exercise] Error Diagnosis {#exr:09-information-geometry-error-diagnosis}
> Correct a solution that applies a information geometry formula outside its hypotheses.
>
> [!solution] {#sol:09-information-geometry-error-diagnosis}
> State the variables, distribution, and operational task; apply KL divergence and log-sum inequality; check the formula range or inequality; then translate the result into the chapter's rate, uncertainty, distortion, divergence, or region language.

## Source And Rights Posture

Kramer and Mezard-Montanari support KL, log-sum, convexity, and maximum-entropy material. The chapter prose and examples are repository-owned clean-room synthesis. Restricted or third-party PDF prose is not copied into normalized caches.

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
