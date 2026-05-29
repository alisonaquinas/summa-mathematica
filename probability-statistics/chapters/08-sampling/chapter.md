---
title: Sampling
status: tested
sources:
  - probability-statistics-repo-derived ch.8
kg_deps:
  def:probability-statistics-sampling: []
  thm:probability-statistics-sampling-test:
    - def:probability-statistics-sampling
exports:
  - def:probability-statistics-sampling
  - thm:probability-statistics-sampling-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use sampling to solve probability and
statistics problems without reducing the topic to a formula label?

## Objections

One objection says that the chapter title already identifies the method.
Another says that numerical examples are secondary to the rule. A third says
that assumptions can be checked after the calculation.

## On The Contrary

Probability and statistics are model-dependent. A calculation teaches only when
the random mechanism, assumptions, computation, and interpretation are visible.

## Main Answer

> [!def] Probability Statistics Sampling {#def:probability-statistics-sampling}
> Sampling design describes how data are obtained from a population or process. The design determines whether probability calculations for inference are credible.

> [!thm] Probability Statistics Sampling Test {#thm:probability-statistics-sampling-test}
> A sampling analysis is complete when it identifies target population, frame, selection mechanism, measurement process, possible biases, and whether causal claims require random assignment.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

The load-bearing ideas are:

- population
- sampling frame
- random sample
- bias
- survey design
- experiments
- blocking

A population is the group or process the question targets. A sampling frame is the list or mechanism actually sampled. Frame mismatch creates coverage bias.

Random sampling supports generalization; random assignment supports causal comparison. An observational study can estimate associations, but treatment choice may be confounded.

Blocking and stratification use known sources of variation. Randomize within blocks in experiments; sample within strata and weight if sampling fractions differ in surveys.

Design analysis should name the failure mode. Coverage bias comes from missing population members in the frame. Nonresponse bias comes from selected units not supplying data. Measurement bias comes from the instrument. Confounding comes from treatment groups differing before treatment. Randomization addresses some of these, but not all.

Useful formulas and checks:

- $sample proportion phat=x/n$
- $estimated SE for simple random sample proportion sqrt(phat(1-phat)/n)$
- $weighted mean sum_h w_h xbar_h$

A compact teaching table:

| Design feature | Protects against | Does not fix |
| --- | --- | --- |
| random sample | convenience selection | bad measurement |
| random assignment | treatment confounding | noncompliance |
| blocking | noise from known groups | hidden bias |

> [!example] Routine computation {#ex:08-sampling-routine}
> **Problem.** A city wants voter opinions but samples only people at a downtown train station from 8 to 10 a.m. Identify the target, frame, and main bias.
>
> **Setup.** The target is all eligible city voters. The frame is morning train-station commuters at one location.
>
> **Steps.**
>
> 1. Compare target and frame.
> 2. List excluded groups such as drivers, night workers, and noncommuters.
> 3. Ask whether exclusions relate to voter opinion.
>
> **Answer.** The design has coverage and time-of-day bias; it cannot support a clean citywide estimate without redesign or justified weighting.
>
> **Check.** A larger station sample reduces random error but not coverage bias.
> [!example] Diagnostic check {#ex:08-sampling-diagnostic}
> **Problem.** A clinic compares patients who chose a new therapy with those who declined it. Can it claim the therapy caused faster recovery?
>
> **Setup.** Treatment was self-selected, not randomly assigned.
>
> **Steps.**
>
> 1. Identify confounders such as severity, income, motivation, and access.
> 2. Separate association from causation.
> 3. Suggest random assignment or careful adjustment.
>
> **Answer.** The study may show association, but a causal claim is not warranted from self-selection alone.
>
> **Check.** The flaw is design-based, not a missing p-value.
> [!example] Stratified design with nonresponse {#ex:08-sampling-stratified-nonresponse}
> **Problem.** A college samples 100 first-year students and 100 seniors to estimate average weekly study hours. Only 40 first-years respond. What must the report say before giving an estimate?
>
> **Setup.** The design intentionally stratifies by class year, but response differs by stratum.
>
> **Steps.**
>
> 1. State the target population: enrolled students in the college.
> 2. State the frame: current enrollment lists split by class year.
> 3. Use stratum weights if the college has unequal numbers of first-years and seniors.
> 4. Flag possible nonresponse bias in the first-year stratum.
>
> **Answer.** The estimate needs design weights and a nonresponse caveat; it should not be reported as a simple unqualified average of respondents.
>
> **Check.** Stratification helps representation only if weights and response behavior are handled.

## Working Method

1. State the inferential target.
2. Compare target population with sampling frame.
3. Identify selection, nonresponse, response, and measurement biases.
4. Separate random sampling from random assignment.
5. Record design limits before estimating or testing.

## Common Failure Mode

The common error is treating sample size as a cure for bias. Large biased samples can estimate the wrong target very precisely.

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.
