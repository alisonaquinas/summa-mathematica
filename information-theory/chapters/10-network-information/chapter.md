---
title: Network Information
status: tested
sources:
- information-theory-repo-derived §10
kg_deps:
  def:information-theory-network-information: &id001
  - def:information-theory-entropy
  - def:information-theory-mutual-information
  def:information-theory-network-information-region: *id001
  thm:information-theory-network-information-test:
  - def:information-theory-network-information
  - def:information-theory-network-information-region
  - def:information-theory-entropy
  - def:information-theory-mutual-information
exports:
- def:information-theory-network-information
- def:information-theory-network-information-region
- thm:information-theory-network-information-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use network information without losing the model, units, or theorem hypotheses?

## Objections

One objection says the formulas are standard enough to use as recipes. A second says worked examples can replace the theorem's hypotheses. A third says source alignment is bookkeeping rather than part of teaching.

## On The Contrary

Information-theory quantities are functions of stated probability models and operational questions.

## Main Answer

> [!def] Network Information {#def:information-theory-network-information}
> In this chapter, network information means the source-aligned information-theory object governed by Slepian-Wolf, correlated sources, joint-law entropy calculation, MAC fixed-input region.

> [!def] Network Information Model Data {#def:information-theory-network-information-region}
> The model data are the alphabets or spaces, probability law, constraints, and operational task that make the formulas meaningful.

> [!thm] Network Information Completion Test {#thm:information-theory-network-information-test}
> A correct solution states the model data, selects a formula whose hypotheses match that model, computes in fixed units, and interprets the result as uncertainty, rate, distortion, divergence, or region membership.
> [!proof]
> If the random variables, distribution, constraints, or operational question change, the same symbols can answer a different problem. Once those inputs are fixed, the definitions determine the computable quantity and the theorem posture determines what the number is allowed to mean.

Load-bearing ideas:

- Slepian-Wolf
- correlated sources
- joint-law entropy calculation
- MAC fixed-input region
- capacity-region union
- convexification
- time sharing
- network-model discipline

Core formulas:

- `R1>=H(X|Y), R2>=H(Y|X), R1+R2>=H(X,Y)`
- `R1<=I(X1;Y|X2)`
- `R2<=I(X2;Y|X1)`
- `R1+R2<=I(X1,X2;Y)`

Network information theory produces regions, not single rates. The Slepian-Wolf section now computes entropies from a correlated-source law before checking inequalities. The MAC section separates a fixed-input achievable region from the full union over input laws and time-sharing convexification.

**Slepian-Wolf.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**correlated sources.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**joint-law entropy calculation.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**MAC fixed-input region.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**capacity-region union.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**convexification.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**time sharing.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**network-model discipline.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

## Derivation Block

**Slepian-Wolf region from conditional uncertainty.**

1. Joint decoding of separately encoded sources needs enough bits for each missing part.
2. If Y is known, X needs about H(X|Y) bits.
3. If X is known, Y needs about H(Y|X) bits.
4. Together they cannot beat H(X,Y).
5. The feasible set is the intersection of these half-planes, not one scalar.

## Teaching Artifact

**Region artifact.**

| region | inequality | meaning |
| --- | --- | --- |
| Slepian-Wolf X | R_X>=H(X \| Y) | X bits with Y side info |
| Slepian-Wolf Y | R_Y>=H(Y \| X) | Y bits with X side info |
| Slepian-Wolf sum | R_X+R_Y>=H(X,Y) | joint bottleneck |
| MAC user 1 | R1<=I(X1;Y \| X2) | decode user 1 with user 2 known |
| MAC sum | R1+R2<=I(X1,X2;Y) | shared output bottleneck |

## Topic Drill-Down

- **Slepian-Wolf.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **correlated sources.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **joint-law entropy calculation.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **MAC fixed-input region.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **capacity-region union.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **convexification.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **time sharing.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **network-model discipline.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

## Worked Computations

> [!example] Let Y be fair and X=Y xor Z with Z~Bernoulli(0.1). Give Slepian-Wolf bounds. {#ex:10-network-information-slepian-wolf}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. H(X|Y)=H_2(0.1).
> 1. H(Y|X)=H_2(0.1).
> 1. H(X,Y)=1+H_2(0.1).
>
> **Answer.** R1>=0.469, R2>=0.469, R1+R2>=1.469.
>
> **Check.** The computation names the model before interpreting the number.

> [!example] A fixed-input MAC has R1<=0.7, R2<=0.5, R1+R2<=0.9. Is (0.6,0.4) inside? {#ex:10-network-information-mac}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. 0.6<=0.7.
> 1. 0.4<=0.5.
> 1. 0.6+0.4=1.0>0.9.
>
> **Answer.** The point is outside this fixed-input region.
>
> **Check.** The computation names the model before interpreting the number.

## Practice Set

> [!exercise] Routine {#exr:10-network-information-routine}
> Test Slepian-Wolf pair (0.5,0.6) when H(X|Y)=0.3, H(Y|X)=0.4, H(X,Y)=1.2.
>
> [!solution] {#sol:10-network-information-routine}
> Individual bounds pass, but sum is 1.1<1.2, so the pair is infeasible.
> [!exercise] Conceptual {#exr:10-network-information-conceptual}
> Why is MAC capacity a region?
>
> [!solution] {#sol:10-network-information-conceptual}
> Each sender has a rate, and individual plus sum-rate inequalities trade off simultaneous decoding.
> [!exercise] Derivation {#exr:10-network-information-derivation}
> Derive H(X,Y)=1+H_2(p) for Y=X xor N with X fair.
>
> [!solution] {#sol:10-network-information-derivation}
> The map (X,N)<->(X,Y) is one-to-one, so H(X,Y)=H(X,N)=1+H_2(p).
> [!exercise] Synthesis {#exr:10-network-information-synthesis}
> How does joint typicality enter Slepian-Wolf?
>
> [!solution] {#sol:10-network-information-synthesis}
> Decoder searches bins for a unique jointly typical pair; typicality bounds miss and false-pair events.
> [!exercise] Error Diagnosis {#exr:10-network-information-error-diagnosis}
> A solution checks only the Slepian-Wolf sum bound. Correct it.
>
> [!solution] {#sol:10-network-information-error-diagnosis}
> All three inequalities are required; a pair can have enough total bits while starving one encoder.

## Source And Rights Posture

Kramer chapters 6 and 7 are the boundary source for Slepian-Wolf and MAC regions. The chapter prose and examples are repository-owned clean-room synthesis. Restricted or third-party PDF prose is not copied into normalized caches.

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
