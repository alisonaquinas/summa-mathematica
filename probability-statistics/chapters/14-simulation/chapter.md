---
title: Simulation
status: tested
sources:
  - probability-statistics-repo-derived ch.14
  - probabilitycourse-web simulation routing
  - evans-rosenthal-probability-statistics Monte Carlo boundary
kg_deps:
  def:probability-statistics-simulation: []
  def:probability-statistics-bootstrap-distribution:
    - def:probability-statistics-simulation
  thm:probability-statistics-simulation-test:
    - def:probability-statistics-simulation
    - def:probability-statistics-bootstrap-distribution
exports:
  - def:probability-statistics-simulation
  - def:probability-statistics-bootstrap-distribution
  - thm:probability-statistics-simulation-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use simulation to solve probability and
statistics problems without reducing the topic to a formula label?

## Objections

One objection says that the chapter title already identifies the method.
Another says that numerical examples are secondary to the rule. A third says
that assumptions can be checked after the calculation.

## On The Contrary

Probability and statistics are model-dependent. A calculation teaches only when
the random mechanism, assumptions, computation, and interpretation are visible.

## Main Answer

> [!def] Probability Statistics Simulation {#def:probability-statistics-simulation}
> Simulation approximates probabilities, expectations, sampling distributions, or posterior summaries by repeated random generation from a specified model or resampling scheme.

> [!def] Bootstrap Distribution {#def:probability-statistics-bootstrap-distribution}
> A bootstrap distribution is the distribution of a statistic recomputed across many resamples drawn with replacement from the observed sample.

> [!thm] Probability Statistics Simulation Test {#thm:probability-statistics-simulation-test}
> A simulation solution is complete when it states the generator, seed policy, statistic, number of replications, uncertainty estimate, and a check against theory or diagnostics when available.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

The load-bearing ideas are:

- random generation
- Monte Carlo
- seed
- replications
- Monte Carlo standard error
- bootstrap
- computational checks

Monte Carlo estimates an expectation by an average of simulated values. If Y_1,...,Y_m are outputs, the estimate is Ybar and its Monte Carlo standard error is s_Y/sqrt(m).

Simulation randomness is not a substitute for model specification. Say what is generated: Bernoulli trials, normal errors, bootstrap samples, posterior draws, or stochastic-process paths.

The bootstrap approximates a sampling distribution by resampling with replacement from observed data and recomputing the statistic. It inherits design defects of the original sample.

A simulation workflow should separate three errors: random Monte Carlo error from finite replications, statistical sampling error from limited data, and model bias from a wrong generator. More replications reduce the first error only. Bootstrap runs address sampling variability around the observed sample, not whether the sample came from the right population.

Basic pseudocode:

```text
set seed
for j in 1..m:
  generate data from model or resample observed data
  compute statistic T_j
report mean(T_j), spread(T_j), and MCSE or bootstrap interval
```

Useful formulas and checks:

- $Monte Carlo estimate = (1/m) sum_j Y_j$
- $MCSE = s_Y/sqrt(m)$
- $bootstrap sample: draw n observations with replacement from observed data$

A compact teaching table:

| Step | Monte Carlo probability estimate |
| --- | --- |
| 1 | choose model and seed |
| 2 | simulate m independent trials |
| 3 | record event indicator |
| 4 | report mean indicator and MCSE |

> [!example] Routine computation {#ex:14-simulation-routine}
> **Problem.** Estimate P(sum of two fair dice is 7) by simulation. If m=10000 gives phat=0.168, estimate MCSE.
>
> **Setup.** Generate two independent integers 1 to 6 and record Y=1 if the sum is 7.
>
> **Steps.**
>
> 1. The estimate is the average of 0/1 indicators.
> 2. For indicators, estimate variance by phat(1-phat).
> 3. MCSE=sqrt(0.168*0.832/10000).
>
> **Answer.** MCSE approx 0.0037.
>
> **Check.** The exact value 1/6 is inside ordinary Monte Carlo variation.
> [!example] Diagnostic check {#ex:14-simulation-diagnostic}
> **Problem.** Describe a bootstrap SE for the median of data 4, 5, 8, 10, 20.
>
> **Setup.** Resample five values with replacement, compute each median, and repeat many times.
>
> **Steps.**
>
> 1. Set a seed for reproducibility.
> 2. Generate B bootstrap samples of size 5.
> 3. Compute the median for each sample.
> 4. Use the standard deviation of bootstrap medians as the SE.
>
> **Answer.** The result is a bootstrap-estimated SE for the sample median.
>
> **Check.** Bootstrap addresses sampling variability, not bad sampling design.
> [!example] Bootstrap output table {#ex:14-simulation-bootstrap-table}
> **Problem.** Four bootstrap medians from a toy run are 5, 8, 8, 10. Compute their mean and sample standard deviation as a rough bootstrap SE.
>
> **Setup.** Treat the bootstrap medians as a small output table.
>
> **Steps.**
>
> 1. Mean=(5+8+8+10)/4=7.75.
> 2. Deviations are -2.75, 0.25, 0.25, 2.25.
> 3. Sum squared deviations is 12.75.
> 4. Sample variance is 12.75/3=4.25, so sd=sqrt(4.25)=2.06.
>
> **Answer.** The rough bootstrap SE is 2.06.
>
> **Check.** Four resamples are too few for a real analysis; this table only teaches the calculation.
> [!example] Monte Carlo and bootstrap workflow audit {#ex:14-simulation-workflow-audit}
> **Problem.** A report simulates 5000 normal samples using seed 314, estimates a tail probability, and then bootstraps a survey median. What workflow details should be recorded?
>
> **Setup.** Treat model simulation and bootstrap as two related but distinct computational experiments.
>
> **Steps.**
>
> 1. For Monte Carlo, record generator, parameters, seed, replications, statistic, estimate, and MCSE.
> 2. Compare the estimate with an analytic or higher-replication check when possible.
> 3. For bootstrap, record resample size, replacement rule, number of resamples, statistic, and interval method.
> 4. State whether survey design or nonresponse could bias the bootstrap target.
>
> **Answer.** The report needs reproducibility settings, uncertainty from finite computation, and a model/design-bias caveat.
>
> **Check.** A seed makes the run auditable; it does not validate the generator or survey design.

## Working Method

1. Define target probability, expectation, or statistic.
2. Specify random generator or resampling rule.
3. Choose replications and seed policy.
4. Compute estimate and MCSE or bootstrap spread.
5. Store enough output to inspect convergence and unusual simulated values.
6. Compare with analytic checks or sensitivity runs.

## Common Failure Mode

The common error is reporting a simulated number without Monte Carlo error. More digits do not mean more accuracy.

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.
