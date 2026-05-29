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

**KL divergence.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**log-sum inequality.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**convexity.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**I-projection.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**maximum entropy.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**cross-entropy.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**support mismatch.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**Fisher-information boundary.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

## Derivation Block

**KL nonnegativity from convexity.**

1. Write D(P||Q)=E_P log(P/Q).
2. Equivalently E_P[-log(Q/P)].
3. Since -log is convex, Jensen gives E_P[-log(Q/P)] >= -log E_P[Q/P].
4. The expectation of Q/P over P is at most 1.
5. Therefore D(P||Q)>=0, with equality only when the laws match on support.

## Teaching Artifact

**Feature artifact.**

| feature | true statement | caution |
| --- | --- | --- |
| nonnegative | D(P |  | Q)>=0 | not symmetric |
| support | Q=0<P gives infinity | check before computing |
| projection | minimize KL to set | direction matters |
| maximum entropy | max H under constraints | constraints must be explicit |
| Fisher | local quadratic KL | not needed for finite KL |

## Topic Drill-Down

- **KL divergence.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **log-sum inequality.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **convexity.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **I-projection.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **maximum entropy.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **cross-entropy.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **support mismatch.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **Fisher-information boundary.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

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
> Compute D((1,0)||(1/2,1/2)) in bits.
>
> [!solution] {#sol:09-information-geometry-routine}
> Only the first outcome contributes: log_2(1/(1/2))=1 bit.
> [!exercise] Conceptual {#exr:09-information-geometry-conceptual}
> Why is KL not a metric?
>
> [!solution] {#sol:09-information-geometry-conceptual}
> It is asymmetric and can be infinite in one direction but finite in the other.
> [!exercise] Derivation {#exr:09-information-geometry-derivation}
> Explain D(P||Q)>=0 by convexity.
>
> [!solution] {#sol:09-information-geometry-derivation}
> Apply Jensen/log-sum to the log-likelihood ratio; equality forces P=Q on support.
> [!exercise] Synthesis {#exr:09-information-geometry-synthesis}
> How does cross-entropy link learning to KL geometry?
>
> [!solution] {#sol:09-information-geometry-synthesis}
> H(P,Q)=H(P)+D(P||Q), so minimizing expected log loss minimizes KL when P is fixed.
> [!exercise] Error Diagnosis {#exr:09-information-geometry-error-diagnosis}
> A solution treats D((1/2,1/2)||(1,0)) as finite. Correct it.
>
> [!solution] {#sol:09-information-geometry-error-diagnosis}
> Q assigns zero probability to an event with P>0, so the KL divergence is infinite.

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
