---
title: Sequences
status: tested
sources:
  - real-analysis-repo-derived section 2
  - Lebl I 2.1-2.4; Trench 4; Knapp I-II.
kg_deps:
  def:real-analysis-sequences: []
  def:real-analysis-sequences-working-vocabulary:
    - def:real-analysis-sequences
  thm:real-analysis-sequences-test:
    - def:real-analysis-sequences
  lemma:real-analysis-sequences-boundary-example:
    - def:real-analysis-sequences
exports:
  - def:real-analysis-sequences
  - thm:real-analysis-sequences-test
  - def:real-analysis-sequences-working-vocabulary
  - lemma:real-analysis-sequences-boundary-example
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use sequences as real-analysis machinery rather than as a list of topic names?

## Objections

One objection says examples can carry the subject without exact hypotheses. A second says theorem names are enough. A third says edge cases can wait until after the main computation.

## On The Contrary

Real analysis is controlled by definitions, hypotheses, proof mechanisms, and counterexamples. The method is not reliable until those parts are explicit.

## Main Answer

> [!def] Convergence and Cauchy sequence {#def:real-analysis-sequences}
> A sequence a_n converges to L if for every epsilon>0 there is N such that n>=N implies |a_n-L|<epsilon. It is Cauchy if for every epsilon>0 there is N such that m,n>=N implies |a_m-a_n|<epsilon.

> [!def] Working Vocabulary {#def:real-analysis-sequences-working-vocabulary}
> The chapter uses these terms as operational tests:
> - epsilon-N proofs
> - limit laws
> - monotone convergence
> - subsequences

> [!thm] Real sequence completeness test {#thm:real-analysis-sequences-test}
> In R, a sequence converges iff it is Cauchy. Every monotone bounded real sequence converges, and every bounded real sequence has a convergent subsequence.
> [!proof]
> Convergent sequences are Cauchy by the triangle inequality. Completeness of R gives the converse. Monotone bounded sequences converge to sup or inf of their range. Bolzano-Weierstrass follows from nested interval bisection.

The load-bearing ideas are:

- epsilon-N proofs
- limit laws
- monotone convergence
- subsequences
- Bolzano-Weierstrass
- Cauchy criterion
- limsup and liminf

Source alignment: Lebl I 2.1-2.4; Trench 4; Knapp I-II. The first-wave chapters follow the undergraduate real-analysis spine; measure, Lebesgue integration, convergence theorems, and L^p spaces use the Knapp-indexed advanced roadmap recorded in the repository source notes.

> [!example] Worked Example {#ex:02-sequences-routine}
> **Problem.** Prove 1/n converges to 0.
>
> **Solution.** Given epsilon>0, choose N>1/epsilon. If n>=N then |1/n-0|<=1/N<epsilon.
>
> **Check.** The answer verifies the definition or theorem hypotheses directly.

> [!example] Diagnostic Example {#ex:02-sequences-diagnostic}
> **Problem.** Diagnose a tempting failure mode for this topic.
>
> **Solution.** For a_n=(-1)^n+1/n, even terms tend to 1 and odd terms tend to -1, so limsup=1, liminf=-1, and the sequence diverges.
>
> **Check.** The diagnosis names the missing definition, hypothesis, or convergence mode.

> [!lemma] Boundary Example {#lemma:real-analysis-sequences-boundary-example}
> The bounded sequence (-1)^n does not converge, so boundedness alone is not convergence.

## Working Method

1. State the object and the exact definition being used.
2. List the hypotheses before invoking a theorem.
3. Convert the goal into estimates, set containments, or measurable preimages.
4. Use a worked example only after checking the same hypotheses.
5. Test the result against a counterexample where one hypothesis fails.

## Exercise Set

1. **routine.** Prove (3n+1)/n -> 3.
   **Solution.** The difference from 3 is 1/n. Choose N>1/epsilon.
2. **conceptual.** Why is a limit unique?
   **Solution.** If L and M are two limits, use epsilon=|L-M|/3 and the triangle inequality to force |L-M|<2epsilon, impossible.
3. **derivation.** Prove bounded increasing sequences converge.
   **Solution.** Let s be the supremum of the range. For epsilon>0 some a_N>s-epsilon, and monotonicity keeps all later terms between s-epsilon and s.
4. **synthesis.** Show 1/n is Cauchy directly.
   **Solution.** Choose N>2/epsilon. Then |1/m-1/n|<=1/m+1/n<epsilon for m,n>=N.
5. **error-diagnosis.** A divergent sequence can have a convergent subsequence. Give one.
   **Solution.** (-1)^n diverges, but its even subsequence is constantly 1.

## Replies

To the first objection: examples teach only when definitions explain why the steps are legal. To the second: theorem names without hypotheses are ambiguous. To the third: edge cases are part of the method because they identify when a theorem is unavailable.
