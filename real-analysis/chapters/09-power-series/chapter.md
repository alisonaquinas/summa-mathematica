---
title: Power Series
status: tested
sources:
  - real-analysis-repo-derived section 9
  - Trench 4.5; Knapp I.7; Lebl II 11.3.
kg_deps:
  def:real-analysis-power-series: []
  def:real-analysis-power-series-working-vocabulary:
    - def:real-analysis-power-series
  thm:real-analysis-power-series-test:
    - def:real-analysis-power-series
  lemma:real-analysis-power-series-boundary-example:
    - def:real-analysis-power-series
exports:
  - def:real-analysis-power-series
  - thm:real-analysis-power-series-test
  - def:real-analysis-power-series-working-vocabulary
  - lemma:real-analysis-power-series-boundary-example
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use power series as real-analysis machinery rather than as a list of topic names?

## Objections

One objection says examples can carry the subject without exact hypotheses. A second says theorem names are enough. A third says edge cases can wait until after the main computation.

## On The Contrary

Real analysis is controlled by definitions, hypotheses, proof mechanisms, and counterexamples. The method is not reliable until those parts are explicit.

## Main Answer

> [!def] Power series and radius of convergence {#def:real-analysis-power-series}
> A power series centered at c has form sum a_n(x-c)^n. Its radius R separates absolute convergence for |x-c|<R from divergence for |x-c|>R; endpoints require separate tests.

> [!def] Working Vocabulary {#def:real-analysis-power-series-working-vocabulary}
> The chapter uses these terms as operational tests:
> - power series form
> - radius of convergence
> - ratio/root tests
> - endpoint tests

> [!thm] Power series operation test {#thm:real-analysis-power-series-test}
> Inside the radius of convergence, a power series converges absolutely and uniformly on compact subintervals. It can be integrated and differentiated term by term inside the radius, and the derived series has the same radius.
> [!proof]
> Root or ratio tests give R. On |x-c|<=r<R, terms are dominated by a convergent geometric-type majorant, so the M-test gives uniform convergence. Termwise operations follow from uniform convergence theorems.

The load-bearing ideas are:

- power series form
- radius of convergence
- ratio/root tests
- endpoint tests
- uniform convergence on compact subintervals
- termwise operations

Source alignment: Trench 4.5; Knapp I.7; Lebl II 11.3. The first-wave chapters follow the undergraduate real-analysis spine; measure, Lebesgue integration, convergence theorems, and L^p spaces use the Knapp-indexed advanced roadmap recorded in the repository source notes.

> [!example] Worked Example {#ex:09-power-series-routine}
> **Problem.** Find the interval of convergence of sum x^n/n.
>
> **Solution.** Root test gives radius 1. At x=1 the harmonic series diverges. At x=-1 the alternating harmonic series converges. Interval: [-1,1).
>
> **Check.** The answer verifies the definition or theorem hypotheses directly.

> [!example] Diagnostic Example {#ex:09-power-series-diagnostic}
> **Problem.** Diagnose a tempting failure mode for this topic.
>
> **Solution.** Differentiating sum x^n/n is justified only for |x|<1 and gives sum x^(n-1)=1/(1-x).
>
> **Check.** The diagnosis names the missing definition, hypothesis, or convergence mode.

> [!lemma] Boundary Example {#lemma:real-analysis-power-series-boundary-example}
> Endpoint convergence need not survive differentiation.

## Working Method

1. State the object and the exact definition being used.
2. List the hypotheses before invoking a theorem.
3. Convert the goal into estimates, set containments, or measurable preimages.
4. Use a worked example only after checking the same hypotheses.
5. Test the result against a counterexample where one hypothesis fails.

## Exercise Set

1. **routine.** Find the radius of sum n x^n.
   **Solution.** Root test gives lim n^(1/n)=1, so R=1.
2. **conceptual.** Why must endpoints be checked separately?
   **Solution.** The radius test is inconclusive at |x-c|=R; coefficient details decide.
3. **derivation.** Find convergence interval of sum (x-2)^n/n^2.
   **Solution.** R=1; both endpoints converge absolutely, so [1,3].
4. **synthesis.** Differentiate the geometric series.
   **Solution.** For |x|<1, sum x^n=1/(1-x), so sum_{n>=1} n x^(n-1)=1/(1-x)^2.
5. **error-diagnosis.** Why does endpoint convergence not imply uniform convergence on the full closed interval?
   **Solution.** Compact-subinterval uniform convergence is automatic only strictly inside the radius; endpoints require extra tests.

## Replies

To the first objection: examples teach only when definitions explain why the steps are legal. To the second: theorem names without hypotheses are ambiguous. To the third: edge cases are part of the method because they identify when a theorem is unavailable.
