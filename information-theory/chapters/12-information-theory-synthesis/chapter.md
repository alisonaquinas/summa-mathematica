---
title: Information Theory Synthesis
status: tested
sources:
- information-theory-repo-derived §12
kg_deps:
  def:information-theory-information-theory-synthesis: &id001
  - def:information-theory-channel-capacity
  - def:information-theory-rate-distortion
  - def:information-theory-network-information
  def:information-theory-information-theory-synthesis-model: *id001
  thm:information-theory-information-theory-synthesis-test:
  - def:information-theory-information-theory-synthesis
  - def:information-theory-information-theory-synthesis-model
  - def:information-theory-channel-capacity
  - def:information-theory-rate-distortion
  - def:information-theory-network-information
exports:
- def:information-theory-information-theory-synthesis
- def:information-theory-information-theory-synthesis-model
- thm:information-theory-information-theory-synthesis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use information theory synthesis without losing the model, units, or theorem hypotheses?

## Objections

One objection says the formulas are standard enough to use as recipes. A second says worked examples can replace the theorem's hypotheses. A third says source alignment is bookkeeping rather than part of teaching.

## On The Contrary

Information-theory quantities are functions of stated probability models and operational questions.

## Main Answer

> [!def] Information Theory Synthesis {#def:information-theory-information-theory-synthesis}
> In this chapter, information theory synthesis means the source-aligned information-theory object governed by dependency graph, formula table, tool routing, unit conversion.

> [!def] Information Theory Synthesis Model Data {#def:information-theory-information-theory-synthesis-model}
> The model data are the alphabets or spaces, probability law, constraints, and operational task that make the formulas meaningful.

> [!thm] Information Theory Synthesis Completion Test {#thm:information-theory-information-theory-synthesis-test}
> A correct solution states the model data, selects a formula whose hypotheses match that model, computes in fixed units, and interprets the result as uncertainty, rate, distortion, divergence, or region membership.
> [!proof]
> If the random variables, distribution, constraints, or operational question change, the same symbols can answer a different problem. Once those inputs are fixed, the definitions determine the computable quantity and the theorem posture determines what the number is allowed to mean.

Load-bearing ideas:

- dependency graph
- formula table
- tool routing
- unit conversion
- source/channel separation
- lossy versus lossless
- network regions
- learning boundary

Core formulas:

- `lossless source rate near H(X)`
- `reliable channel rate bounded by C`
- `lossy source rate bounded by R(D)`
- `separated test: source bits/sample <= channel uses/sample times C`

The synthesis chapter now gives the promised routing map. Exact source description uses entropy and source coding; channel transmission uses capacity; lossy reconstruction uses R(D); multiple encoders or senders require a region; learning losses translate through cross-entropy, KL, or MI before handing off. The chapter emphasizes unit conversion and theorem hypotheses.

**dependency graph.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**formula table.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**tool routing.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**unit conversion.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**source/channel separation.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**lossy versus lossless.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**network regions.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

**learning boundary.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

## Derivation Block

**Routing inequality for source over channel.**

1. A length-n source with entropy H needs about nH lossless bits.
2. A channel with capacity C carries at most C reliable bits/use.
3. m channel uses carry at most mC bits.
4. Reliable separated transmission requires mC>=nH.
5. For lossy coding replace H by R(D); for network coding use region inequalities.

## Teaching Artifact

**Problem Signal artifact.**

| problem signal | route | required data | output |
| --- | --- | --- | --- |
| compression | entropy/source coding | P_X and decodability | bits/symbol |
| transmission | channel capacity | W and constraints | bits/use |
| dependence | MI/KL | joint law | bits/divergence |
| lossy | rate-distortion | distortion and D | bits/symbol |
| multi-user | network regions | rate tuple and law | feasibility |
| learning | log loss/MDL/evidence | data/model convention | risk or codelength |

## Topic Drill-Down

- **dependency graph.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **formula table.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **tool routing.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **unit conversion.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **source/channel separation.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **lossy versus lossless.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **network regions.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.
- **learning boundary.** Checked through the chapter model data, derivation block, artifact table, and worked exercises below.

## Worked Computations

> [!example] A source has H=0.72 bits/sample and a channel has C=0.45 bits/use. How many uses per sample? {#ex:12-information-theory-synthesis-source-channel}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. Let m be uses per sample.
> 1. Require 0.72<=0.45m.
> 1. m>=1.6, so an integer plan needs at least 2.
>
> **Answer.** At least two channel uses per source sample.
>
> **Check.** The computation names the model before interpreting the number.

> [!example] A Gaussian source has variance 4 and target D=1. A channel has C=0.8. Is one use per symbol enough? {#ex:12-information-theory-synthesis-lossy-channel}
> **Setup.** State the model and use the chapter's declared units.
>
> **Steps.**
>
> 1. R(D)=0.5log_2(4/1)=1.
> 1. One use supplies 0.8 bits.
> 1. 1>0.8.
>
> **Answer.** One channel use per source symbol is not enough.
>
> **Check.** The computation names the model before interpreting the number.

## Practice Set

> [!exercise] Routine {#exr:12-information-theory-synthesis-routine}
> H=2 bits/symbol and C=0.5 bits/use. Bound channel uses per symbol.
>
> [!solution] {#sol:12-information-theory-synthesis-routine}
> m/n>=H/C=2/0.5=4 channel uses per source symbol.
> [!exercise] Conceptual {#exr:12-information-theory-synthesis-conceptual}
> Why is capacity alone insufficient for lossy reconstruction?
>
> [!solution] {#sol:12-information-theory-synthesis-conceptual}
> Lossy reconstruction also needs source law, distortion, and D to compute R(D).
> [!exercise] Derivation {#exr:12-information-theory-synthesis-derivation}
> Derive mC>=nR(D).
>
> [!solution] {#sol:12-information-theory-synthesis-derivation}
> n samples need at least nR(D) bits at distortion D, while m channel uses carry at most mC reliable bits.
> [!exercise] Synthesis {#exr:12-information-theory-synthesis-synthesis}
> Two correlated encoders and one joint decoder: where route first?
>
> [!solution] {#sol:12-information-theory-synthesis-synthesis}
> Use network information/Slepian-Wolf: check H(X|Y), H(Y|X), and H(X,Y) inequalities.
> [!exercise] Error Diagnosis {#exr:12-information-theory-synthesis-error-diagnosis}
> A solution compares KL bits directly with channel capacity. Correct it.
>
> [!solution] {#sol:12-information-theory-synthesis-error-diagnosis}
> KL is not a transmission rate unless an operational coding problem converts it to H, R(D), or message bits.

## Source And Rights Posture

The synthesis uses the clean-room spine and checks boundaries against Shannon, MacKay, and Kramer notes. The chapter prose and examples are repository-owned clean-room synthesis. Restricted or third-party PDF prose is not copied into normalized caches.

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
