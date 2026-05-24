---
title: Limits And Continuity
status: tested
sources:
  - real-analysis-repo-derived section 3
  - Lebl I 3.1-3.4; Trench 2.1-2.2; Knapp II compactness routing.
kg_deps:
  def:real-analysis-limits-and-continuity: []
  def:real-analysis-limits-and-continuity-working-vocabulary:
    - def:real-analysis-limits-and-continuity
  thm:real-analysis-limits-and-continuity-test:
    - def:real-analysis-limits-and-continuity
  lemma:real-analysis-limits-and-continuity-boundary-example:
    - def:real-analysis-limits-and-continuity
exports:
  - def:real-analysis-limits-and-continuity
  - thm:real-analysis-limits-and-continuity-test
  - def:real-analysis-limits-and-continuity-working-vocabulary
  - lemma:real-analysis-limits-and-continuity-boundary-example
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use limits and continuity as real-analysis machinery rather than as a list of topic names?

## Objections

One objection says examples can carry the subject without exact hypotheses. A second says theorem names are enough. A third says edge cases can wait until after the main computation.

## On The Contrary

Real analysis is controlled by definitions, hypotheses, proof mechanisms, and counterexamples. The method is not reliable until those parts are explicit.

## Main Answer

> [!def] Function limit and continuity {#def:real-analysis-limits-and-continuity}
> lim_{x->a} f(x)=L means every epsilon-neighborhood of L contains f(x) for all sufficiently close domain points x!=a. Continuity at a means this limit equals f(a). Sequentially, x_n->a implies f(x_n)->f(a).

> [!def] Working Vocabulary {#def:real-analysis-limits-and-continuity-working-vocabulary}
> The chapter uses these terms as operational tests:
> - epsilon-delta limits
> - sequential continuity
> - IVT
> - EVT

> [!thm] Compact continuity test {#thm:real-analysis-limits-and-continuity-test}
> A continuous real-valued function on a compact interval is bounded, attains max and min, is uniformly continuous, and maps intervals to intervals.
> [!proof]
> EVT uses compactness by extracting convergent subsequences from maximizing sequences. Heine-Cantor uses a finite subcover of local continuity neighborhoods. IVT uses connectedness of intervals.

The load-bearing ideas are:

- epsilon-delta limits
- sequential continuity
- IVT
- EVT
- uniform continuity
- compact-set continuity

Source alignment: Lebl I 3.1-3.4; Trench 2.1-2.2; Knapp II compactness routing. The first-wave chapters follow the undergraduate real-analysis spine; measure, Lebesgue integration, convergence theorems, and L^p spaces use the Knapp-indexed advanced roadmap recorded in the repository source notes.

> [!example] Worked Example {#ex:03-limits-and-continuity-routine}
> **Problem.** Prove x^2 is continuous at a.
>
> **Solution.** If |x-a|<1 then |x+a|<1+2|a|. Choose delta=min(1,epsilon/(1+2|a|)); then |x^2-a^2|=|x-a||x+a|<epsilon.
>
> **Check.** The answer verifies the definition or theorem hypotheses directly.

> [!example] Diagnostic Example {#ex:03-limits-and-continuity-diagnostic}
> **Problem.** Diagnose a tempting failure mode for this topic.
>
> **Solution.** 1/x is continuous on (0,1) but not uniformly continuous: x_n=1/n and y_n=1/(n+1) satisfy |x_n-y_n|->0 while |1/x_n-1/y_n|=1.
>
> **Check.** The diagnosis names the missing definition, hypothesis, or convergence mode.

> [!lemma] Boundary Example {#lemma:real-analysis-limits-and-continuity-boundary-example}
> f(x)=x on (0,1) is continuous and bounded but has no maximum, so EVT needs compactness.

## Working Method

1. State the object and the exact definition being used.
2. List the hypotheses before invoking a theorem.
3. Convert the goal into estimates, set containments, or measurable preimages.
4. Use a worked example only after checking the same hypotheses.
5. Test the result against a counterexample where one hypothesis fails.

## Exercise Set

1. **routine.** Prove 3x-2 is continuous at a.
   **Solution.** |3x-2-(3a-2)|=3|x-a|, so choose delta=epsilon/3.
2. **conceptual.** State IVT hypotheses.
   **Solution.** Continuity on an interval, or more generally on a connected domain, is required.
3. **derivation.** Prove sums of continuous functions are continuous sequentially.
   **Solution.** If x_n->a, then f(x_n)->f(a) and g(x_n)->g(a), so f(x_n)+g(x_n)->f(a)+g(a).
4. **synthesis.** Why is continuous f:[0,1]->R uniformly continuous?
   **Solution.** Compactness turns pointwise continuity neighborhoods into a finite subcover, giving one global delta.
5. **error-diagnosis.** Why is 'continuous functions attain maxima' false?
   **Solution.** They do on compact domains; f(x)=x on (0,1) does not.

## Replies

To the first objection: examples teach only when definitions explain why the steps are legal. To the second: theorem names without hypotheses are ambiguous. To the third: edge cases are part of the method because they identify when a theorem is unavailable.
