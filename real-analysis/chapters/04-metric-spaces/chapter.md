---
title: Metric Spaces
status: tested
sources:
  - real-analysis-repo-derived section 4
  - Lebl I 7; Trench 8; Knapp II.
kg_deps:
  def:real-analysis-metric-spaces: []
  def:real-analysis-metric-spaces-working-vocabulary:
    - def:real-analysis-metric-spaces
  thm:real-analysis-metric-spaces-test:
    - def:real-analysis-metric-spaces
  lemma:real-analysis-metric-spaces-boundary-example:
    - def:real-analysis-metric-spaces
exports:
  - def:real-analysis-metric-spaces
  - thm:real-analysis-metric-spaces-test
  - def:real-analysis-metric-spaces-working-vocabulary
  - lemma:real-analysis-metric-spaces-boundary-example
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use metric spaces as real-analysis machinery rather than as a list of topic names?

## Objections

One objection says examples can carry the subject without exact hypotheses. A second says theorem names are enough. A third says edge cases can wait until after the main computation.

## On The Contrary

Real analysis is controlled by definitions, hypotheses, proof mechanisms, and counterexamples. The method is not reliable until those parts are explicit.

## Main Answer

> [!def] Metric, open ball, completeness {#def:real-analysis-metric-spaces}
> A metric d on X satisfies positivity, symmetry, and the triangle inequality. Balls B(x,r) define open sets. A sequence converges to x when d(x_n,x)->0. The space is complete if every Cauchy sequence converges inside X.

> [!def] Working Vocabulary {#def:real-analysis-metric-spaces-working-vocabulary}
> The chapter uses these terms as operational tests:
> - metric axioms
> - open and closed sets
> - metric convergence
> - completeness

> [!thm] Metric compactness test {#thm:real-analysis-metric-spaces-test}
> In metric spaces, compactness is equivalent to sequential compactness. A compact metric space is complete and totally bounded; complete plus totally bounded implies compact.
> [!proof]
> Compactness gives finite epsilon-nets and convergent subsequences. Completeness keeps Cauchy limits in the space. Total boundedness supplies the finite choices needed to construct Cauchy subsequences.

The load-bearing ideas are:

- metric axioms
- open and closed sets
- metric convergence
- completeness
- compactness
- total boundedness
- contractions

Source alignment: Lebl I 7; Trench 8; Knapp II. The first-wave chapters follow the undergraduate real-analysis spine; measure, Lebesgue integration, convergence theorems, and L^p spaces use the Knapp-indexed advanced roadmap recorded in the repository source notes.

> [!example] Worked Example {#ex:04-metric-spaces-routine}
> **Problem.** Show (0,1) is not complete.
>
> **Solution.** The sequence x_n=1/n is Cauchy in the usual metric, but its real limit is 0, which is not in (0,1).
>
> **Check.** The answer verifies the definition or theorem hypotheses directly.

> [!example] Diagnostic Example {#ex:04-metric-spaces-diagnostic}
> **Problem.** Diagnose a tempting failure mode for this topic.
>
> **Solution.** Banach contraction on R for T(x)=(x+2)/3: R is complete, |T(x)-T(y)|=|x-y|/3, and the unique fixed point solves x=1.
>
> **Check.** The diagnosis names the missing definition, hypothesis, or convergence mode.

> [!lemma] Boundary Example {#lemma:real-analysis-metric-spaces-boundary-example}
> T(x)=x/2 is a contraction on (0,1), but its fixed point 0 is outside the space; completeness matters.

## Working Method

1. State the object and the exact definition being used.
2. List the hypotheses before invoking a theorem.
3. Convert the goal into estimates, set containments, or measurable preimages.
4. Use a worked example only after checking the same hypotheses.
5. Test the result against a counterexample where one hypothesis fails.

## Exercise Set

1. **routine.** Verify the discrete metric is a metric.
   **Solution.** If x!=z, at least one of x!=y or y!=z holds, so the triangle inequality gives 1<=1+0 or 1<=0+1 or 1<=1+1.
2. **conceptual.** Why is every subset open in a discrete metric?
   **Solution.** B(x,1/2)={x}, so every point of every subset is interior.
3. **derivation.** Prove convergent metric sequences are Cauchy.
   **Solution.** Use d(x_m,x_n)<=d(x_m,x)+d(x,x_n) and make both terms <epsilon/2.
4. **synthesis.** Why is [0,1] compact as a metric space?
   **Solution.** It is complete as a closed subset of R and totally bounded by finite epsilon-interval covers.
5. **error-diagnosis.** Why does bounded not imply compact?
   **Solution.** An infinite discrete metric space is bounded by 1 but not totally bounded and not compact.

## Replies

To the first objection: examples teach only when definitions explain why the steps are legal. To the second: theorem names without hypotheses are ambiguous. To the third: edge cases are part of the method because they identify when a theorem is unavailable.
