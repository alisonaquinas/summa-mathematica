---
title: Convergence Theorems
status: tested
sources:
  - real-analysis-repo-derived section 15
  - Knapp V convergence theorem roadmap.
kg_deps:
  def:real-analysis-convergence-theorems: []
  def:real-analysis-convergence-theorems-working-vocabulary:
    - def:real-analysis-convergence-theorems
  thm:real-analysis-convergence-theorems-test:
    - def:real-analysis-convergence-theorems
  lemma:real-analysis-convergence-theorems-boundary-example:
    - def:real-analysis-convergence-theorems
exports:
  - def:real-analysis-convergence-theorems
  - thm:real-analysis-convergence-theorems-test
  - def:real-analysis-convergence-theorems-working-vocabulary
  - lemma:real-analysis-convergence-theorems-boundary-example
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use convergence theorems as real-analysis machinery rather than as a list of topic names?

## Objections

One objection says examples can carry the subject without exact hypotheses. A second says theorem names are enough. A third says edge cases can wait until after the main computation.

## On The Contrary

Real analysis is controlled by definitions, hypotheses, proof mechanisms, and counterexamples. The method is not reliable until those parts are explicit.

## Main Answer

> [!def] A.e. convergence and convergence in measure {#def:real-analysis-convergence-theorems}
> f_n converges almost everywhere to f if pointwise convergence fails only on a null set. It converges in measure if for every epsilon>0, mu({|f_n-f|>=epsilon}) tends to 0.

> [!def] Working Vocabulary {#def:real-analysis-convergence-theorems-working-vocabulary}
> The chapter uses these terms as operational tests:
> - MCT
> - Fatou lemma
> - DCT
> - a.e. convergence

> [!thm] Lebesgue convergence test {#thm:real-analysis-convergence-theorems-test}
> MCT: if 0<=f_n increases to f, then int f_n -> int f. Fatou: int liminf f_n <= liminf int f_n for nonnegative f_n. DCT: if f_n->f a.e. and |f_n|<=g with g integrable, then int f_n->int f.
> [!proof]
> MCT follows by simple approximation from below. Fatou applies MCT to inf_{n>=k} f_n. DCT uses the integrable bound to control all tails and upgrades a.e. convergence to L^1 convergence.

The load-bearing ideas are:

- MCT
- Fatou lemma
- DCT
- a.e. convergence
- convergence in measure
- counterexamples

Source alignment: Knapp V convergence theorem roadmap. The first-wave chapters follow the undergraduate real-analysis spine; measure, Lebesgue integration, convergence theorems, and L^p spaces use the Knapp-indexed advanced roadmap recorded in the repository source notes.

> [!example] Worked Example {#ex:15-convergence-theorems-routine}
> **Problem.** Apply DCT to x^n on [0,1].
>
> **Solution.** x^n->0 a.e.; the exceptional point 1 is null. Also |x^n|<=1 and 1 is integrable, so int_0^1 x^n dx ->0.
>
> **Check.** The answer verifies the definition or theorem hypotheses directly.

> [!example] Diagnostic Example {#ex:15-convergence-theorems-diagnostic}
> **Problem.** Diagnose a tempting failure mode for this topic.
>
> **Solution.** The spikes f_n=n 1_(0,1/n) converge a.e. and in measure to 0, but their integrals equal 1.
>
> **Check.** The diagnosis names the missing definition, hypothesis, or convergence mode.

> [!lemma] Boundary Example {#lemma:real-analysis-convergence-theorems-boundary-example}
> A.e. convergence alone does not justify passing limits through integrals.

## Working Method

1. State the object and the exact definition being used.
2. List the hypotheses before invoking a theorem.
3. Convert the goal into estimates, set containments, or measurable preimages.
4. Use a worked example only after checking the same hypotheses.
5. Test the result against a counterexample where one hypothesis fails.

## Exercise Set

1. **routine.** State MCT.
   **Solution.** If 0<=f_1<=f_2<=... and f_n->f pointwise, then int f_n increases to int f.
2. **conceptual.** How does Fatou differ from DCT?
   **Solution.** Fatou needs only nonnegativity and gives an inequality; DCT needs domination and gives convergence.
3. **derivation.** Use DCT for sin(nx)/n on [0,1].
   **Solution.** It converges pointwise to 0 and is dominated by 1, so integrals tend to 0.
4. **synthesis.** Show n 1_(0,1/n) converges in measure to 0.
   **Solution.** For n>epsilon, the bad set is (0,1/n), whose measure tends to 0.
5. **error-diagnosis.** Why is 'Fatou gives equality' wrong?
   **Solution.** Fatou gives int liminf <= liminf int; equality needs extra hypotheses.

## Replies

To the first objection: examples teach only when definitions explain why the steps are legal. To the second: theorem names without hypotheses are ambiguous. To the third: edge cases are part of the method because they identify when a theorem is unavailable.
