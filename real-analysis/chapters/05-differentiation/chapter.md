---
title: Differentiation
status: tested
sources:
  - real-analysis-repo-derived section 5
  - Lebl I 4; Trench 2.3 and 2.5; Knapp I Taylor review.
kg_deps:
  def:real-analysis-differentiation: []
  def:real-analysis-differentiation-working-vocabulary:
    - def:real-analysis-differentiation
  thm:real-analysis-differentiation-test:
    - def:real-analysis-differentiation
  lemma:real-analysis-differentiation-boundary-example:
    - def:real-analysis-differentiation
exports:
  - def:real-analysis-differentiation
  - thm:real-analysis-differentiation-test
  - def:real-analysis-differentiation-working-vocabulary
  - lemma:real-analysis-differentiation-boundary-example
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use differentiation as real-analysis machinery rather than as a list of topic names?

## Objections

One objection says examples can carry the subject without exact hypotheses. A second says theorem names are enough. A third says edge cases can wait until after the main computation.

## On The Contrary

Real analysis is controlled by definitions, hypotheses, proof mechanisms, and counterexamples. The method is not reliable until those parts are explicit.

## Main Answer

> [!def] Derivative as first-order approximation {#def:real-analysis-differentiation}
> f is differentiable at a when (f(a+h)-f(a))/h has a finite limit as h->0. Equivalently, f(a+h)=f(a)+f'(a)h+o(h), so the function has a linear first-order approximation.

> [!def] Working Vocabulary {#def:real-analysis-differentiation-working-vocabulary}
> The chapter uses these terms as operational tests:
> - derivative definition
> - differentiability implies continuity
> - Rolle theorem
> - MVT

> [!thm] Mean value test {#thm:real-analysis-differentiation-test}
> If f is continuous on [a,b] and differentiable on (a,b), then some c in (a,b) satisfies f(b)-f(a)=f'(c)(b-a).
> [!proof]
> Rolle's theorem follows from EVT. Subtracting the secant line reduces MVT to Rolle. Consequences include monotonicity, constant-function criteria, and derivative-bound estimates.

The load-bearing ideas are:

- derivative definition
- differentiability implies continuity
- Rolle theorem
- MVT
- monotonicity
- Taylor theorem
- inverse function basics

Source alignment: Lebl I 4; Trench 2.3 and 2.5; Knapp I Taylor review. The first-wave chapters follow the undergraduate real-analysis spine; measure, Lebesgue integration, convergence theorems, and L^p spaces use the Knapp-indexed advanced roadmap recorded in the repository source notes.

> [!example] Worked Example {#ex:05-differentiation-routine}
> **Problem.** Use MVT to prove |sin b - sin a|<=|b-a|.
>
> **Solution.** MVT gives sin b - sin a = cos(c)(b-a) for c between a and b. Since |cos c|<=1, the estimate follows.
>
> **Check.** The answer verifies the definition or theorem hypotheses directly.

> [!example] Diagnostic Example {#ex:05-differentiation-diagnostic}
> **Problem.** Diagnose a tempting failure mode for this topic.
>
> **Solution.** |x| is continuous at 0 but not differentiable there: right quotient is 1 and left quotient is -1.
>
> **Check.** The diagnosis names the missing definition, hypothesis, or convergence mode.

> [!lemma] Boundary Example {#lemma:real-analysis-differentiation-boundary-example}
> Continuity does not imply differentiability; corners are the basic counterexample.

## Working Method

1. State the object and the exact definition being used.
2. List the hypotheses before invoking a theorem.
3. Convert the goal into estimates, set containments, or measurable preimages.
4. Use a worked example only after checking the same hypotheses.
5. Test the result against a counterexample where one hypothesis fails.

## Exercise Set

1. **routine.** Prove differentiability implies continuity.
   **Solution.** f(a+h)-f(a)=h times the difference quotient; the quotient tends to a finite limit and h->0.
2. **conceptual.** State MVT hypotheses.
   **Solution.** Continuity on [a,b] and differentiability on (a,b).
3. **derivation.** If f'>=0 on an interval, prove f is increasing.
   **Solution.** For x<y, MVT gives f(y)-f(x)=f'(c)(y-x)>=0.
4. **synthesis.** State Taylor's first-order error form.
   **Solution.** f(a+h)=f(a)+f'(a)h+remainder, with remainder small compared with h; stronger hypotheses give higher-order remainders.
5. **error-diagnosis.** Why cannot the derivative of |x| at 0 be the average of side slopes?
   **Solution.** The derivative is a limit of quotients; the one-sided limits disagree.

## Replies

To the first objection: examples teach only when definitions explain why the steps are legal. To the second: theorem names without hypotheses are ambiguous. To the third: edge cases are part of the method because they identify when a theorem is unavailable.
