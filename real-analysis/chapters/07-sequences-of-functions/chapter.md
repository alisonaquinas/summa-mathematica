---
title: Sequences Of Functions
status: tested
sources:
  - real-analysis-repo-derived section 7
  - Lebl I 6.1; Trench 4.4; Knapp I.2-I.3.
kg_deps:
  def:real-analysis-sequences-of-functions: []
  def:real-analysis-sequences-of-functions-working-vocabulary:
    - def:real-analysis-sequences-of-functions
  thm:real-analysis-sequences-of-functions-test:
    - def:real-analysis-sequences-of-functions
  lemma:real-analysis-sequences-of-functions-boundary-example:
    - def:real-analysis-sequences-of-functions
exports:
  - def:real-analysis-sequences-of-functions
  - thm:real-analysis-sequences-of-functions-test
  - def:real-analysis-sequences-of-functions-working-vocabulary
  - lemma:real-analysis-sequences-of-functions-boundary-example
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use sequences of functions as real-analysis machinery rather than as a list of topic names?

## Objections

One objection says examples can carry the subject without exact hypotheses. A second says theorem names are enough. A third says edge cases can wait until after the main computation.

## On The Contrary

Real analysis is controlled by definitions, hypotheses, proof mechanisms, and counterexamples. The method is not reliable until those parts are explicit.

## Main Answer

> [!def] Pointwise and uniform convergence {#def:real-analysis-sequences-of-functions}
> f_n converges pointwise to f on E if f_n(x)->f(x) for each fixed x. It converges uniformly if one N works for every x in E for a given epsilon, equivalently sup_E |f_n-f|->0.

> [!def] Working Vocabulary {#def:real-analysis-sequences-of-functions-working-vocabulary}
> The chapter uses these terms as operational tests:
> - pointwise convergence
> - uniform convergence
> - sup norm
> - uniform Cauchy criterion

> [!thm] Uniform Cauchy test {#thm:real-analysis-sequences-of-functions-test}
> A sequence of real-valued functions converges uniformly iff for every epsilon>0 there is N such that m,n>=N implies sup_E |f_m-f_n|<epsilon.
> [!proof]
> Uniform convergence gives uniform Cauchy by the triangle inequality. Conversely, pointwise completeness defines f(x), and the uniform Cauchy estimate passes to the limit.

The load-bearing ideas are:

- pointwise convergence
- uniform convergence
- sup norm
- uniform Cauchy criterion
- x^n example
- continuity preservation

Source alignment: Lebl I 6.1; Trench 4.4; Knapp I.2-I.3.. The first-wave chapters follow the undergraduate real-analysis spine; measure, Lebesgue integration, convergence theorems, and L^p spaces use the Knapp-indexed advanced roadmap recorded in the repository source notes.

> [!example] Worked Example {#ex:07-sequences-of-functions-routine}
> **Problem.** Analyze f_n(x)=x^n on [0,1].
>
> **Solution.** The pointwise limit is 0 for x<1 and 1 at x=1. The limit is discontinuous while every f_n is continuous, so convergence is not uniform.
>
> **Check.** The answer verifies the definition or theorem hypotheses directly.

> [!example] Diagnostic Example {#ex:07-sequences-of-functions-diagnostic}
> **Problem.** Diagnose a tempting failure mode for this topic.
>
> **Solution.** On [0,a] with a<1, x^n converges uniformly to 0 because 0<=x^n<=a^n and a^n->0.
>
> **Check.** The diagnosis names the missing definition, hypothesis, or convergence mode.

> [!lemma] Boundary Example {#lemma:real-analysis-sequences-of-functions-boundary-example}
> Pointwise limits of continuous functions can be discontinuous; uniform convergence is the missing strength.

## Working Method

1. State the object and the exact definition being used.
2. List the hypotheses before invoking a theorem.
3. Convert the goal into estimates, set containments, or measurable preimages.
4. Use a worked example only after checking the same hypotheses.
5. Test the result against a counterexample where one hypothesis fails.

## Exercise Set

1. **routine.** State the quantifier difference between pointwise and uniform convergence.
   **Solution.** Pointwise allows N to depend on x; uniform chooses N before x.
2. **conceptual.** Why does discontinuous limit prove non-uniform convergence here?
   **Solution.** Uniform limits of continuous functions are continuous.
3. **derivation.** Prove x/n ->0 uniformly on [0,10].
   **Solution.** sup |x/n|=10/n, so choose N>10/epsilon.
4. **synthesis.** Use uniform Cauchy for sum x^n/n^2 on [0,1].
   **Solution.** Tails are bounded by tails of sum 1/n^2, which go to 0.
5. **error-diagnosis.** Why is 'x^n->0 for x<1' not uniform on [0,1]?
   **Solution.** Points near 1 move with n and keep x^n away from 0.

## Replies

To the first objection: examples teach only when definitions explain why the steps are legal. To the second: theorem names without hypotheses are ambiguous. To the third: edge cases are part of the method because they identify when a theorem is unavailable.
