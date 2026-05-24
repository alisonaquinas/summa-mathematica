---
title: Uniform Convergence
status: tested
sources:
  - real-analysis-repo-derived section 8
  - Lebl I 6.2; Trench 4.4; Knapp I uniform convergence.
kg_deps:
  def:real-analysis-uniform-convergence: []
  def:real-analysis-uniform-convergence-working-vocabulary:
    - def:real-analysis-uniform-convergence
  thm:real-analysis-uniform-convergence-test:
    - def:real-analysis-uniform-convergence
  lemma:real-analysis-uniform-convergence-boundary-example:
    - def:real-analysis-uniform-convergence
exports:
  - def:real-analysis-uniform-convergence
  - thm:real-analysis-uniform-convergence-test
  - def:real-analysis-uniform-convergence-working-vocabulary
  - lemma:real-analysis-uniform-convergence-boundary-example
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use uniform convergence as real-analysis machinery rather than as a list of topic names?

## Objections

One objection says examples can carry the subject without exact hypotheses. A second says theorem names are enough. A third says edge cases can wait until after the main computation.

## On The Contrary

Real analysis is controlled by definitions, hypotheses, proof mechanisms, and counterexamples. The method is not reliable until those parts are explicit.

## Main Answer

> [!def] Uniform limit interchange {#def:real-analysis-uniform-convergence}
> Uniform convergence means sup_E |f_n-f|->0. It supplies a global error estimate strong enough for several classical limit interchanges on fixed compact intervals.

> [!def] Working Vocabulary {#def:real-analysis-uniform-convergence-working-vocabulary}
> The chapter uses these terms as operational tests:
> - Weierstrass M-test
> - uniform limit of continuous functions
> - integral interchange
> - derivative interchange

> [!thm] Limit interchange test {#thm:real-analysis-uniform-convergence-test}
> Uniform limits of continuous functions are continuous. Uniform limits of Riemann integrable functions on [a,b] may be integrated termwise. If f_n' converges uniformly and f_n converges at one point, then derivatives may be interchanged.
> [!proof]
> Continuity uses a three-term epsilon estimate. Integration uses |int(f_n-f)|<=(b-a)sup|f_n-f|. Derivative interchange uses uniform convergence of derivatives plus one-point convergence to control constants.

The load-bearing ideas are:

- Weierstrass M-test
- uniform limit of continuous functions
- integral interchange
- derivative interchange
- sup-norm estimates
- invalid interchange examples

Source alignment: Lebl I 6.2; Trench 4.4; Knapp I uniform convergence.. The first-wave chapters follow the undergraduate real-analysis spine; measure, Lebesgue integration, convergence theorems, and L^p spaces use the Knapp-indexed advanced roadmap recorded in the repository source notes.

> [!example] Worked Example {#ex:08-uniform-convergence-routine}
> **Problem.** Apply the M-test to sum x^n/n^2 on [0,1].
>
> **Solution.** Since |x^n/n^2|<=1/n^2 and sum 1/n^2 converges, the series converges uniformly by the Weierstrass M-test.
>
> **Check.** The answer verifies the definition or theorem hypotheses directly.

> [!example] Diagnostic Example {#ex:08-uniform-convergence-diagnostic}
> **Problem.** Diagnose a tempting failure mode for this topic.
>
> **Solution.** x^n on [0,1] does not permit continuity interchange because the pointwise limit is discontinuous.
>
> **Check.** The diagnosis names the missing definition, hypothesis, or convergence mode.

> [!lemma] Boundary Example {#lemma:real-analysis-uniform-convergence-boundary-example}
> Uniform convergence of functions alone does not justify differentiating limits; derivative convergence needs extra hypotheses.

## Working Method

1. State the object and the exact definition being used.
2. List the hypotheses before invoking a theorem.
3. Convert the goal into estimates, set containments, or measurable preimages.
4. Use a worked example only after checking the same hypotheses.
5. Test the result against a counterexample where one hypothesis fails.

## Exercise Set

1. **routine.** State the M-test.
   **Solution.** If |f_n(x)|<=M_n for all x and sum M_n converges, then sum f_n converges uniformly.
2. **conceptual.** Why can integrals be interchanged under uniform convergence?
   **Solution.** The integral error is bounded by interval length times the sup norm error.
3. **derivation.** Prove continuity of a uniform limit.
   **Solution.** Pick N with |f_N-f|<epsilon/3 everywhere and use continuity of f_N for the middle term.
4. **synthesis.** State derivative-interchange hypotheses.
   **Solution.** Require differentiable f_n, convergence at one point, and uniform convergence of f_n' on the interval.
5. **error-diagnosis.** Why is pointwise convergence not enough for integral interchange?
   **Solution.** Mass can concentrate on shrinking sets, as in spike examples.

## Replies

To the first objection: examples teach only when definitions explain why the steps are legal. To the second: theorem names without hypotheses are ambiguous. To the third: edge cases are part of the method because they identify when a theorem is unavailable.
