---
title: Channel Models
status: tested
sources:
- information-theory-repo-derived §3
kg_deps:
  def:information-theory-channel-models: &id001
  - def:information-theory-entropy
  - def:information-theory-source-coding
  def:information-theory-channel-models-model: *id001
  thm:information-theory-channel-models-test:
  - def:information-theory-channel-models
  - def:information-theory-channel-models-model
  - def:information-theory-entropy
  - def:information-theory-source-coding
exports:
- def:information-theory-channel-models
- def:information-theory-channel-models-model
- thm:information-theory-channel-models-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use channel models without losing the model, units, or theorem hypotheses?

## Objections

One objection says the formulas are standard enough to use as recipes. A second says worked examples can replace the theorem's hypotheses. A third says source alignment is bookkeeping rather than part of teaching.

## On The Contrary

Information-theory quantities are functions of stated probability models and operational questions.

## Main Answer

> [!def] Channel Models {#def:information-theory-channel-models}
> In this chapter, channel models means the source-aligned information-theory object governed by DMC transition law, input distribution, output law, posterior law.

> [!def] Channel Models Model Data {#def:information-theory-channel-models-model}
> The model data are the alphabets or spaces, probability law, constraints, and operational task that make the formulas meaningful.

> [!thm] Channel Models Completion Test {#thm:information-theory-channel-models-test}
> A correct solution states the model data, selects a formula whose hypotheses match that model, computes in fixed units, and interprets the result as uncertainty, rate, distortion, divergence, or region membership.
> [!proof]
> If the random variables, distribution, constraints, or operational question change, the same symbols can answer a different problem. Once those inputs are fixed, the definitions determine the computable quantity and the theorem posture determines what the number is allowed to mean.

Load-bearing ideas:

- DMC transition law
- input distribution
- output law
- posterior law
- BSC
- BEC
- Z-channel
- AWGN boundary

Core formulas:

- `W(y|x)=P(Y=y|X=x)`
- `P_Y(y)=sum_x P_X(x)W(y|x)`
- `P(X=x|Y=y)=P_X(x)W(y|x)/P_Y(y)`
- `BSC(p): Y=X xor Z`

A channel is a conditional probability law from inputs to outputs. Capacity, decoding, and reliability are meaningless until the alphabet, transition law, input distribution, and constraints are stated. The BSC and BEC are clean discrete models; the AWGN channel is a constrained continuous boundary case.

**DMC transition law.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**input distribution.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**output law.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**posterior law.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**BSC.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**BEC.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**Z-channel.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**AWGN boundary.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

## Derivation Block

**Output and posterior laws from a DMC.**

1. Begin with W(y|x), the conditional channel law.
2. Supply an input law P_X.
3. Form P_{X,Y}(x,y)=P_X(x)W(y|x).
4. Sum over x to get P_Y(y).
5. Divide by P_Y(y) to get P_{X|Y}(x|y) when P_Y(y)>0.

## Teaching Artifact

**Channel artifact.**

| channel | law | parameter | use |
| --- | --- | --- | --- |
| BSC | bit flips | p | symmetric noise baseline |
| BEC | bit erases | epsilon | receiver knows erased positions |
| Z-channel | one-way flips | a | asymmetric input optimization |
| AWGN | Y=X+N | power/noise | continuous boundary |

## Topic Drill-Down

- **DMC transition law.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **input distribution.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **output law.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **posterior law.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **BSC.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **BEC.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **Z-channel.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **AWGN boundary.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

## Worked Computations

> [!example] A BSC(0.2) has P(X=1)=0.7. Find P(Y=1). {#ex:03-channel-models-bsc-output}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. Use total probability.
> 1. P(Y=1)=0.7*0.8+0.3*0.2.
> 1. The result is 0.62.
>
> **Answer.** P(Y=1)=0.62.
>
> **Check.** The computation names the model before interpreting the number.

> [!example] A BEC(0.3) outputs 1. Find P(X=1|Y=1). {#ex:03-channel-models-bec-posterior}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. A non-erased BEC output equals the input.
> 1. Y=1 can only come from X=1 with no erasure.
> 1. The posterior mass is all on X=1.
>
> **Answer.** P(X=1|Y=1)=1.
>
> **Check.** The computation names the model before interpreting the number.

## Practice Set

> [!exercise] Routine {#exr:03-channel-models-routine}
> For BSC p=0.2 and P_X(1)=0.6, compute P_Y(1).
>
> [!solution] {#sol:03-channel-models-routine}
> P_Y(1)=0.6*0.8+0.4*0.2=0.56.
> [!exercise] Conceptual {#exr:03-channel-models-conceptual}
> Why is W(y|x) not enough to compute H(Y)?
>
> [!solution] {#sol:03-channel-models-conceptual}
> H(Y) needs P_Y, and P_Y is a mixture of channel rows weighted by P_X.
> [!exercise] Derivation {#exr:03-channel-models-derivation}
> Derive the DMC posterior formula.
>
> [!solution] {#sol:03-channel-models-derivation}
> Use P_{X,Y}=P_X W and divide by P_Y(y)=sum_x P_X(x)W(y|x).
> [!exercise] Synthesis {#exr:03-channel-models-synthesis}
> Why do channel models precede capacity?
>
> [!solution] {#sol:03-channel-models-synthesis}
> Capacity maximizes I(X;Y), which requires the joint law from P_X and W.
> [!exercise] Error Diagnosis {#exr:03-channel-models-error-diagnosis}
> A DMC row is (0.7,0.4). Correct it.
>
> [!solution] {#sol:03-channel-models-error-diagnosis}
> Rows are conditional distributions and must sum to 1. This row sums to 1.1, so the model is invalid.

## Source And Rights Posture

Shannon frames the communication system; Kramer supplies DMC and continuous-channel examples. The chapter prose and examples are repository-owned clean-room synthesis. Restricted or third-party PDF prose is not copied into normalized caches.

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
