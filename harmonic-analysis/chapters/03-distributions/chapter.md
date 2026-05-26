---
title: Distributions
status: tested
sources:
  - harmonic-analysis-repo-derived ch.3
kg_deps:
  def:harmonic-analysis-distributions: []
  thm:harmonic-analysis-distributions-test:
    - def:harmonic-analysis-distributions
    - 02-fourier-transform
exports:
  - def:harmonic-analysis-distributions
  - thm:harmonic-analysis-distributions-test
  - def:03-distributions:1
  - def:03-distributions:2
  - def:03-distributions:3
  - def:03-distributions:4
  - thm:03-distributions:1
  - thm:03-distributions:2
  - thm:03-distributions:3
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can harmonic analysis differentiate and transform objects that are not functions?

## Objections

One objection says the familiar formula is enough. Another says theorem names can be used without restating their hypotheses. A third says endpoint cases, constants, and topology can be repaired after the computation.

## On The Contrary

Singular objects become manageable only when they act on test functions with the correct topology.

## Main Answer

> [!def] Distributions {#def:harmonic-analysis-distributions}
> This chapter studies test functions, distributions, tempered distributions, weak derivatives, principal values, and Fourier transform on dual spaces. The working object is not a bare formula; it is a formula plus domain, measure normalization, function space, and output type.

> [!thm] Distributions Working Test {#thm:harmonic-analysis-distributions-test}
> A solution in this chapter is valid when it identifies the object, applies a theorem with its real hypotheses, performs the estimate or computation, and returns an answer in the original variables.
> [!proof]
> The proof strategy is local to distributions: choose the correct representation, use the structural estimate, and check the endpoint or normalization before interpreting the result.

Source alignment: Murphy 2.7 supplies the modern distributional bridge; Pereyra-Ward 8 motivates generalized transforms; Katznelson VI.4 supplies classical tempered-distribution caution.

### Load-Bearing Objects

> [!def] Distribution {#def:03-distributions:1}
> A continuous linear functional on compactly supported smooth test functions.

> [!def] Tempered distribution {#def:03-distributions:2}
> A continuous linear functional on Schwartz functions; this is the natural home for the Fourier transform.

> [!def] Weak derivative {#def:03-distributions:3}
> `partial_j T` is defined by `<partial_j T,phi>=-<T,partial_j phi>`.

> [!def] Principal value {#def:03-distributions:4}
> `pv(1/x)` is defined by symmetric exclusion: limit of `integral_{|x|>epsilon} phi(x)/x dx`.

### Theorem Shelf

> [!thm] Embedding {#thm:03-distributions:1}
> Locally integrable functions define distributions by integration against test functions.

> [!thm] Derivative rule {#thm:03-distributions:2}
> Distributional derivatives agree with classical derivatives where classical derivatives exist and also record jumps as measures.

> [!thm] Tempered Fourier transform {#thm:03-distributions:3}
> Define `<hat T,phi>=<T,hat phi>` up to the chosen convention; constants must match the transform rule.

### Proof Architecture

- The weak derivative formula is integration by parts with the boundary term removed by compact support.
- Principal values converge because the odd singular part cancels and the remaining quotient is controlled by smoothness of the test function.
- Fourier transform on `S'` is defined by duality, so continuity of the map on `S` is the load-bearing fact.

### Working Method

1. State the domain and normalization.
2. State the object class and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation, estimate, or limiting argument.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Show that `H'=delta_0` distributionally. {#ex:03-distributions-heaviside}
> **Problem.** Show that `H'=delta_0` distributionally.
>
> **Setup.** Let `H(x)=1` for `x>0` and `0` for `x<0`.
>
> **Steps.**
> 1. Pair `H'` with a test function `phi`.
> 2. Use `<H',phi>=-integral_0^infty phi'(x) dx`.
> 3. Evaluate the boundary term.
>
> **Answer.** `<H',phi>=phi(0)`, so `H'=delta_0`.
>
> **Check.** The jump size is one; different jump sizes scale the delta.

> [!example] Find the Fourier transform of `delta_0`. {#ex:03-distributions-delta}
> **Problem.** Find the Fourier transform of `delta_0`.
>
> **Setup.** Use distributional pairing.
>
> **Steps.**
> 1. Compute `<hat delta_0,phi>=<delta_0,hat phi>`.
> 2. Evaluate `hat phi(0)`.
> 3. Identify that value as pairing with the constant function `1` under the convention.
>
> **Answer.** `hat delta_0=1`.
>
> **Check.** This is a tempered-distribution identity.

> [!example] Construct `pv(1/x)` on a test function. {#ex:03-distributions-principal-value}
> **Problem.** Construct `pv(1/x)` on a test function.
>
> **Setup.** Use symmetric truncation.
>
> **Steps.**
> 1. Write `integral_{|x|>epsilon} phi(x)/x dx`.
> 2. Subtract `phi(0)` near zero.
> 3. Use smoothness to bound `(phi(x)-phi(0))/x`.
>
> **Answer.** The limit exists and defines a distribution.
>
> **Check.** One-sided truncation would add convention-dependent divergent behavior.

> [!example] Classify `delta_0`, `1_[0,1]`, and `pv(1/x)`. {#ex:03-distributions-classification}
> **Problem.** Classify `delta_0`, `1_[0,1]`, and `pv(1/x)`.
>
> **Setup.** Separate functions, measures, and true distributions.
>
> **Steps.**
> 1. `1_[0,1]` is locally integrable.
> 2. `delta_0` is a measure but not a function.
> 3. `pv(1/x)` is not a measure; it needs cancellation in testing.
>
> **Answer.** All three are distributions; only some are functions or measures.
>
> **Check.** The hierarchy prevents illegal pointwise operations.

## Edge Cases And Repairs

Products of distributions are not automatically defined. Convolution and multiplication need support, regularity, or Fourier-side hypotheses.

## Verification Lab

- Choose the test-function space.
- Write the pairing.
- Move derivatives by integration by parts.
- Check whether the result is function, measure, or distribution.

## Practice Prompts

- Compute the distributional derivative of a step with jump height `a`.
- Show that every locally integrable function defines a distribution.
- Prove the principal-value construction for a compactly supported test function.
- Explain why `delta_0^2` is not defined by basic distribution theory.
- Diagnose the error: because `T` is a distribution, `T(x)` can be evaluated at every point.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the keyword is legal. Repair it by writing: `domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide whether they describe functions, norm limits, distributions, or operators. To the second: theorem names carry side conditions. To the third: endpoints and normalizations change the answer, so they must be fixed before computing.
