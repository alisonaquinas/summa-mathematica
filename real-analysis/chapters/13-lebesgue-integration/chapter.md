---
title: Lebesgue Integration
status: tested
sources:
  - real-analysis-repo-derived section 13
  - Knapp V.3-V.4 indexed measure roadmap.
kg_deps:
  def:real-analysis-lebesgue-integration: []
  def:real-analysis-lebesgue-integration-working-vocabulary:
    - def:real-analysis-lebesgue-integration
  thm:real-analysis-lebesgue-integration-test:
    - def:real-analysis-lebesgue-integration
  lemma:real-analysis-lebesgue-integration-boundary-example:
    - def:real-analysis-lebesgue-integration
exports:
  - def:real-analysis-lebesgue-integration
  - thm:real-analysis-lebesgue-integration-test
  - def:real-analysis-lebesgue-integration-working-vocabulary
  - lemma:real-analysis-lebesgue-integration-boundary-example
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use lebesgue integration as real-analysis machinery rather than as a list of topic names?

## Objections

One objection says examples can carry the subject without exact hypotheses. A second says theorem names are enough. A third says edge cases can wait until after the main computation.

## On The Contrary

Real analysis is controlled by definitions, hypotheses, proof mechanisms, and counterexamples. The method is not reliable until those parts are explicit.

## Main Answer

> [!def] Lebesgue integral construction {#def:real-analysis-lebesgue-integration}
> For nonnegative simple s=sum a_k 1_{E_k} on disjoint measurable sets, int s dmu=sum a_k mu(E_k). For nonnegative measurable f, int f is the supremum over simple 0<=s<=f. For signed f, integrate positive and negative parts when not both are infinite.

> [!def] Working Vocabulary {#def:real-analysis-lebesgue-integration-working-vocabulary}
> The chapter uses these terms as operational tests:
> - simple function integral
> - nonnegative integral
> - positive and negative parts
> - integrability

> [!thm] Lebesgue integral test {#thm:real-analysis-lebesgue-integration-test}
> The Lebesgue integral is monotone, additive for nonnegative functions, linear when finite, and agrees with the Riemann integral for Riemann-integrable functions on compact intervals with Lebesgue measure.
> [!proof]
> Monotonicity is built into the supremum over simple minorants. Additivity is proved first for simple functions, then extended by approximation from below.

The load-bearing ideas are:

- simple function integral
- nonnegative integral
- positive and negative parts
- integrability
- Riemann comparison
- Lebesgue-not-Riemann examples

Source alignment: Knapp V.3-V.4 indexed measure roadmap. The first-wave chapters follow the undergraduate real-analysis spine; measure, Lebesgue integration, convergence theorems, and L^p spaces use the Knapp-indexed advanced roadmap recorded in the repository source notes.

> [!example] Worked Example {#ex:13-lebesgue-integration-routine}
> **Problem.** Compute int (3*1_[0,2]+5*1_[2,4]) dm.
>
> **Solution.** The shared endpoint has measure zero. The integral is 3*2+5*2=16.
>
> **Check.** The answer verifies the definition or theorem hypotheses directly.

> [!example] Diagnostic Example {#ex:13-lebesgue-integration-diagnostic}
> **Problem.** Diagnose a tempting failure mode for this topic.
>
> **Solution.** 1_Q on [0,1] has Lebesgue integral 0 because Q cap [0,1] has measure zero.
>
> **Check.** The diagnosis names the missing definition, hypothesis, or convergence mode.

> [!lemma] Boundary Example {#lemma:real-analysis-lebesgue-integration-boundary-example}
> A nonnegative measurable function may have infinite integral, for example 1/x on [1,infinity).

## Working Method

1. State the object and the exact definition being used.
2. List the hypotheses before invoking a theorem.
3. Convert the goal into estimates, set containments, or measurable preimages.
4. Use a worked example only after checking the same hypotheses.
5. Test the result against a counterexample where one hypothesis fails.

## Exercise Set

1. **routine.** Compute int 1_E dmu.
   **Solution.** It equals mu(E).
2. **conceptual.** When is a signed function integrable?
   **Solution.** Both int f+ and int f- are finite.
3. **derivation.** Prove monotonicity of nonnegative integrals.
   **Solution.** Every simple minorant of f is also a simple minorant of g when f<=g.
4. **synthesis.** Why do Lebesgue and Riemann integrals agree for continuous functions on [a,b]?
   **Solution.** Step/simple approximations from partitions converge to the same area.
5. **error-diagnosis.** Why is infinity minus infinity invalid for signed integrals?
   **Solution.** The signed integral is undefined unless the positive and negative parts avoid that ambiguity.

## Replies

To the first objection: examples teach only when definitions explain why the steps are legal. To the second: theorem names without hypotheses are ambiguous. To the third: edge cases are part of the method because they identify when a theorem is unavailable.
