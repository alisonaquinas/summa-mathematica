---
title: Real Analysis Synthesis
status: tested
sources:
  - real-analysis-repo-derived section 16
  - docs/real-analysis-source-notes.md, cross-index, and glossary.
kg_deps:
  def:real-analysis-real-analysis-synthesis: []
  def:real-analysis-real-analysis-synthesis-working-vocabulary:
    - def:real-analysis-real-analysis-synthesis
  thm:real-analysis-real-analysis-synthesis-test:
    - def:real-analysis-real-analysis-synthesis
  lemma:real-analysis-real-analysis-synthesis-boundary-example:
    - def:real-analysis-real-analysis-synthesis
exports:
  - def:real-analysis-real-analysis-synthesis
  - thm:real-analysis-real-analysis-synthesis-test
  - def:real-analysis-real-analysis-synthesis-working-vocabulary
  - lemma:real-analysis-real-analysis-synthesis-boundary-example
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use real analysis synthesis as real-analysis machinery rather than as a list of topic names?

## Objections

One objection says examples can carry the subject without exact hypotheses. A second says theorem names are enough. A third says edge cases can wait until after the main computation.

## On The Contrary

Real analysis is controlled by definitions, hypotheses, proof mechanisms, and counterexamples. The method is not reliable until those parts are explicit.

## Main Answer

> [!def] Theorem selection in real analysis {#def:real-analysis-real-analysis-synthesis}
> A real-analysis solution chooses the structure that matches the problem: completeness for suprema and Cauchy limits, compactness for finite subcovers and subsequences, uniform convergence for classical interchange, measurability for countable operations, and domination or monotonicity for Lebesgue interchange.

> [!def] Working Vocabulary {#def:real-analysis-real-analysis-synthesis-working-vocabulary}
> The chapter uses these terms as operational tests:
> - dependency map
> - theorem-selection guide
> - proof patterns
> - Riemann vs Lebesgue

> [!thm] Synthesis selection test {#thm:real-analysis-real-analysis-synthesis-test}
> Use the weakest theorem whose hypotheses match the object and conclusion: completeness, compactness, Darboux integrability, uniform convergence, MCT, Fatou, DCT, or L^p inequalities.
> [!proof]
> The chapters form a dependency chain from completeness to sequences, compactness, Riemann integration, uniform convergence, measure, Lebesgue integration, and L^p spaces.

The load-bearing ideas are:

- dependency map
- theorem-selection guide
- proof patterns
- Riemann vs Lebesgue
- L^p framework comparison
- capstone synthesis

Source alignment: docs/real-analysis-source-notes.md, cross-index, and glossary. The first-wave chapters follow the undergraduate real-analysis spine; measure, Lebesgue integration, convergence theorems, and L^p spaces use the Knapp-indexed advanced roadmap recorded in the repository source notes.

> [!example] Worked Example {#ex:16-real-analysis-synthesis-routine}
> **Problem.** Choose a theorem for lim int_0^1 x^n dx=0.
>
> **Solution.** Uniform convergence fails on [0,1], but DCT works because x^n->0 a.e. and |x^n|<=1. Direct Riemann computation also gives 1/(n+1)->0.
>
> **Check.** The answer verifies the definition or theorem hypotheses directly.

> [!example] Diagnostic Example {#ex:16-real-analysis-synthesis-diagnostic}
> **Problem.** Diagnose a tempting failure mode for this topic.
>
> **Solution.** Using EVT to prove every Cauchy sequence converges is a theorem-selection error; completeness is the relevant property.
>
> **Check.** The diagnosis names the missing definition, hypothesis, or convergence mode.

> [!lemma] Boundary Example {#lemma:real-analysis-real-analysis-synthesis-boundary-example}
> No single convergence mode solves everything: pointwise is weak, uniform is strong but unavailable often, and a.e. needs domination or monotonicity for integrals.

## Working Method

1. State the object and the exact definition being used.
2. List the hypotheses before invoking a theorem.
3. Convert the goal into estimates, set containments, or measurable preimages.
4. Use a worked example only after checking the same hypotheses.
5. Test the result against a counterexample where one hypothesis fails.

## Exercise Set

1. **routine.** Which theorem handles bounded monotone sequences?
   **Solution.** The monotone convergence theorem for sequences, using supremum or infimum of the range.
2. **conceptual.** When should compactness be tried?
   **Solution.** For extrema, finite subcovers, uniform continuity, and convergent subsequences.
3. **derivation.** Route proof that continuous functions on [0,1] are Riemann integrable.
   **Solution.** Continuity plus compactness gives uniform continuity, which controls Darboux oscillation.
4. **synthesis.** Compare 1_Q in Riemann and Lebesgue frameworks.
   **Solution.** Riemann rejects it because every interval oscillates; Lebesgue integrates it to 0 because Q is null.
5. **error-diagnosis.** Why does DCT not follow from a.e. convergence alone?
   **Solution.** It also requires an integrable dominator, as the spike example shows.

## Replies

To the first objection: examples teach only when definitions explain why the steps are legal. To the second: theorem names without hypotheses are ambiguous. To the third: edge cases are part of the method because they identify when a theorem is unavailable.
