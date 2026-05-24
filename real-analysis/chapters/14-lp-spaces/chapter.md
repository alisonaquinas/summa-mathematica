---
title: Lp Spaces
status: tested
sources:
  - real-analysis-repo-derived section 14
  - Knapp V.9 and IX indexed L^p roadmap.
kg_deps:
  def:real-analysis-lp-spaces: []
  def:real-analysis-lp-spaces-working-vocabulary:
    - def:real-analysis-lp-spaces
  thm:real-analysis-lp-spaces-test:
    - def:real-analysis-lp-spaces
  lemma:real-analysis-lp-spaces-boundary-example:
    - def:real-analysis-lp-spaces
exports:
  - def:real-analysis-lp-spaces
  - thm:real-analysis-lp-spaces-test
  - def:real-analysis-lp-spaces-working-vocabulary
  - lemma:real-analysis-lp-spaces-boundary-example
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use lp spaces as real-analysis machinery rather than as a list of topic names?

## Objections

One objection says examples can carry the subject without exact hypotheses. A second says theorem names are enough. A third says edge cases can wait until after the main computation.

## On The Contrary

Real analysis is controlled by definitions, hypotheses, proof mechanisms, and counterexamples. The method is not reliable until those parts are explicit.

## Main Answer

> [!def] Lp norm and a.e. equivalence {#def:real-analysis-lp-spaces}
> For 1<=p<infinity, L^p consists of measurable functions with finite norm ||f||_p=(int |f|^p)^(1/p), identified when equal almost everywhere. L^infinity uses essential supremum.

> [!def] Working Vocabulary {#def:real-analysis-lp-spaces-working-vocabulary}
> The chapter uses these terms as operational tests:
> - equivalence classes
> - Lp norm
> - essential supremum
> - Holder inequality

> [!thm] Lp inequality test {#thm:real-analysis-lp-spaces-test}
> Holder: ||fg||_1<=||f||_p||g||_q when 1/p+1/q=1. Minkowski: ||f+g||_p<=||f||_p+||g||_p. L^p is complete for 1<=p<=infinity.
> [!proof]
> Holder follows from Young's inequality after normalization. Minkowski follows by applying Holder to |f+g|^(p-1). Completeness uses Cauchy subsequences and a.e. limits controlled in norm.

The load-bearing ideas are:

- equivalence classes
- Lp norm
- essential supremum
- Holder inequality
- Minkowski inequality
- completeness
- finite-measure inclusions

Source alignment: Knapp V.9 and IX indexed L^p roadmap. The first-wave chapters follow the undergraduate real-analysis spine; measure, Lebesgue integration, convergence theorems, and L^p spaces use the Knapp-indexed advanced roadmap recorded in the repository source notes.

> [!example] Worked Example {#ex:14-lp-spaces-routine}
> **Problem.** Compute ||1_[0,2]||_p.
>
> **Solution.** Since |1_[0,2]|^p=1_[0,2], the integral is 2, so the norm is 2^(1/p).
>
> **Check.** The answer verifies the definition or theorem hypotheses directly.

> [!example] Diagnostic Example {#ex:14-lp-spaces-diagnostic}
> **Problem.** Diagnose a tempting failure mode for this topic.
>
> **Solution.** Changing a function at one point does not change its L^p class because a point has measure zero.
>
> **Check.** The diagnosis names the missing definition, hypothesis, or convergence mode.

> [!lemma] Boundary Example {#lemma:real-analysis-lp-spaces-boundary-example}
> On infinite measure spaces, L^q is not automatically contained in L^p; inclusions depend on measure size.

## Working Method

1. State the object and the exact definition being used.
2. List the hypotheses before invoking a theorem.
3. Convert the goal into estimates, set containments, or measurable preimages.
4. Use a worked example only after checking the same hypotheses.
5. Test the result against a counterexample where one hypothesis fails.

## Exercise Set

1. **routine.** State Holder inequality.
   **Solution.** If 1/p+1/q=1, then ||fg||_1<=||f||_p||g||_q.
2. **conceptual.** Why use equivalence classes?
   **Solution.** The norm cannot detect changes on null sets; otherwise norm zero would not mean zero element.
3. **derivation.** Compute ||c 1_E||_p.
   **Solution.** The norm is |c| mu(E)^(1/p) for finite-measure E.
4. **synthesis.** Use Holder for f,g in L^2.
   **Solution.** With p=q=2, ||fg||_1<=||f||_2||g||_2.
5. **error-diagnosis.** Why does f=0 a.e. not mean f is pointwise zero?
   **Solution.** It may be nonzero on a null set, but that is the zero L^p element.

## Replies

To the first objection: examples teach only when definitions explain why the steps are legal. To the second: theorem names without hypotheses are ambiguous. To the third: edge cases are part of the method because they identify when a theorem is unavailable.
