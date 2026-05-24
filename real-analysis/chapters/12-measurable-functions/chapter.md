---
title: Measurable Functions
status: tested
sources:
  - real-analysis-repo-derived section 12
  - Knapp V.2 indexed measure roadmap.
kg_deps:
  def:real-analysis-measurable-functions: []
  def:real-analysis-measurable-functions-working-vocabulary:
    - def:real-analysis-measurable-functions
  thm:real-analysis-measurable-functions-test:
    - def:real-analysis-measurable-functions
  lemma:real-analysis-measurable-functions-boundary-example:
    - def:real-analysis-measurable-functions
exports:
  - def:real-analysis-measurable-functions
  - thm:real-analysis-measurable-functions-test
  - def:real-analysis-measurable-functions-working-vocabulary
  - lemma:real-analysis-measurable-functions-boundary-example
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use measurable functions as real-analysis machinery rather than as a list of topic names?

## Objections

One objection says examples can carry the subject without exact hypotheses. A second says theorem names are enough. A third says edge cases can wait until after the main computation.

## On The Contrary

Real analysis is controlled by definitions, hypotheses, proof mechanisms, and counterexamples. The method is not reliable until those parts are explicit.

## Main Answer

> [!def] Measurable and simple functions {#def:real-analysis-measurable-functions}
> A real-valued function f on a measurable space is measurable if preimages of Borel sets are measurable; it is enough to check sets {x:f(x)>a}. A simple function is a finite linear combination of indicators of measurable sets.

> [!def] Working Vocabulary {#def:real-analysis-measurable-functions-working-vocabulary}
> The chapter uses these terms as operational tests:
> - preimage criterion
> - indicator functions
> - simple functions
> - a.e. equality

> [!thm] Measurable closure test {#thm:real-analysis-measurable-functions-test}
> Measurable functions are closed under sums, products, Borel composition, pointwise limits, countable suprema, and countable infima where defined.
> [!proof]
> Preimage identities reduce operations to countable unions and intersections. Pointwise limits are expressed through limsup/liminf formulas using countable suprema and infima.

The load-bearing ideas are:

- preimage criterion
- indicator functions
- simple functions
- a.e. equality
- closure under algebra
- limits of measurable functions

Source alignment: Knapp V.2 indexed measure roadmap. The first-wave chapters follow the undergraduate real-analysis spine; measure, Lebesgue integration, convergence theorems, and L^p spaces use the Knapp-indexed advanced roadmap recorded in the repository source notes.

> [!example] Worked Example {#ex:12-measurable-functions-routine}
> **Problem.** Show 1_E is measurable iff E is measurable.
>
> **Solution.** {x:1_E(x)>1/2}=E, so measurability of the indicator implies measurability of E. Conversely, if E is measurable then every Borel preimage is one of empty, X, E, or X\E.
>
> **Check.** The answer verifies the definition or theorem hypotheses directly.

> [!example] Diagnostic Example {#ex:12-measurable-functions-diagnostic}
> **Problem.** Diagnose a tempting failure mode for this topic.
>
> **Solution.** A simple function such as 2*1_A+5*1_B is measurable when A and B are measurable.
>
> **Check.** The diagnosis names the missing definition, hypothesis, or convergence mode.

> [!lemma] Boundary Example {#lemma:real-analysis-measurable-functions-boundary-example}
> Changing a function on a nonmeasurable set can destroy measurability; changing on a null set preserves Lebesgue measurability.

## Working Method

1. State the object and the exact definition being used.
2. List the hypotheses before invoking a theorem.
3. Convert the goal into estimates, set containments, or measurable preimages.
4. Use a worked example only after checking the same hypotheses.
5. Test the result against a counterexample where one hypothesis fails.

## Exercise Set

1. **routine.** State a half-line measurability criterion.
   **Solution.** f is measurable iff {x:f(x)>a} is measurable for every real a.
2. **conceptual.** Why are simple functions central?
   **Solution.** Their integrals reduce to finite sums of value times measure.
3. **derivation.** Prove max(f,g) is measurable.
   **Solution.** max(f,g)=(f+g+|f-g|)/2, and measurable functions are closed under these operations.
4. **synthesis.** Why are pointwise limits measurable?
   **Solution.** lim f_n can be written using countable suprema and infima of measurable functions.
5. **error-diagnosis.** Why is not every function measurable?
   **Solution.** Arbitrary functions can have nonmeasurable preimages of Borel sets.

## Replies

To the first objection: examples teach only when definitions explain why the steps are legal. To the second: theorem names without hypotheses are ambiguous. To the third: edge cases are part of the method because they identify when a theorem is unavailable.
