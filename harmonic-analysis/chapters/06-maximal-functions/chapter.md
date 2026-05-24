---
title: Maximal Functions
status: tested
sources:
  - harmonic-analysis-repo-derived ch.6
kg_deps:
  def:harmonic-analysis-maximal-functions: []
  thm:harmonic-analysis-maximal-functions-test:
    - def:harmonic-analysis-maximal-functions
exports:
  - def:harmonic-analysis-maximal-functions
  - thm:harmonic-analysis-maximal-functions-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What must a learner know to use maximal functions as harmonic analysis rather
than as a memorized label?

## Objections

One objection says formulas are enough. Another says theorem names can be used
without stating hypotheses. A third says convergence modes, endpoint cases, and
normalizations can be repaired after the computation.

## On The Contrary

Harmonic-analysis methods work only when the domain, normalization, function
space, and theorem output are explicit.

## Main Answer

> [!def] Maximal Functions {#def:harmonic-analysis-maximal-functions}
> The uncentered Hardy-Littlewood maximal function is `Mf(x)=sup_{B contains x} (1/|B|) integral_B |f(y)| dy`. The centered version uses balls centered at x. They are comparable up to dimensional constants.

> [!thm] Maximal Functions Working Test {#thm:harmonic-analysis-maximal-functions-test}
> For f in L1(Rn), `measure{x: Mf(x)>lambda} <= C_n ||f||_1/lambda`. For `1<p<=infinity`, M is bounded on Lp. These estimates imply the Lebesgue differentiation theorem for locally integrable functions.
> [!proof]
> Choose balls where averages exceed lambda and use a Vitali covering lemma to select disjoint representatives whose dilates cover the bad set. The average condition bounds volume by `||f||_1/lambda`. Interpolation with L infinity gives strong Lp. Differentiation follows by approximation plus maximal control.

Source alignment: Murphy 6.3; Katznelson III.2.

Load-bearing ideas:

- Hardy-Littlewood maximal operator
- centered and uncentered averages
- covering lemmas
- weak type (1,1)
- strong Lp bounds
- Lebesgue differentiation theorem

## Working Method

1. State the domain and normalization.
2. State the function space and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation or estimate.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Estimate `M 1_[0,1](x)` for large x>1. {#ex:06-maximal-functions-indicator}
> **Problem.** Estimate `M 1_[0,1](x)` for large x>1.
>
> **Setup.** Intervals must reach [0,1].
>
> **Steps.**
> 1. Captured mass is at most 1.
> 2. Useful interval length is comparable to x.
> 3. Take supremum over such intervals.
>
> **Answer.** It decays like a constant times `1/x`.
>
> **Check.** M of a compactly supported function need not be compactly supported.

> [!example] If `||f||_1=3`, bound `{Mf>10}`. {#ex:06-maximal-functions-weak}
> **Problem.** If `||f||_1=3`, bound `{Mf>10}`.
>
> **Setup.** Apply weak type (1,1).
>
> **Steps.**
> 1. Set lambda=10.
> 2. Insert the L1 norm.
> 3. Keep the dimensional constant.
>
> **Answer.** `measure{Mf>10} <= 3C_n/10`.
>
> **Check.** This is weak endpoint control, not L1 boundedness.

## Practice Prompts

- Define the centered maximal function.
- Why is weak (1,1) not L1 boundedness?
- Outline the covering step in weak type.
- How does M prove differentiation?
- A solution says `Mf(x)<=|f(x)|`. Correct it.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the
keyword is legal. Repair it by writing:
`domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide
whether they describe functions, L2 limits, distributions, or operators. To the
second: theorem names carry side conditions. To the third: endpoints and
normalizations change the answer, so they must be fixed before computing.
