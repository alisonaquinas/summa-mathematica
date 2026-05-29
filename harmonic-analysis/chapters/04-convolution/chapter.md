---
title: Convolution
status: tested
sources:
  - harmonic-analysis-repo-derived ch.4
kg_deps:
  def:harmonic-analysis-convolution: []
  thm:harmonic-analysis-convolution-test:
    - def:harmonic-analysis-convolution
    - 01-fourier-series
    - 02-fourier-transform
    - 03-distributions
exports:
  - def:harmonic-analysis-convolution
  - thm:harmonic-analysis-convolution-test
  - def:04-convolution:1
  - def:04-convolution:2
  - def:04-convolution:3
  - def:04-convolution:4
  - thm:04-convolution:1
  - thm:04-convolution:2
  - thm:04-convolution:3
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When is smoothing, averaging, or filtering really convolution?

## Objections

One objection says the familiar formula is enough. Another says theorem names can be used without restating their hypotheses. A third says endpoint cases, constants, and topology can be repaired after the computation.

## On The Contrary

Convolution is legal only after the ambient group, measure, and function spaces are declared.

## Main Answer

> [!def] Convolution {#def:harmonic-analysis-convolution}
> This chapter studies convolution on groups, Young inequalities, approximate identities, Fourier multiplication, support, and distribution limits. The working object is not a bare formula; it is a formula plus domain, measure normalization, function space, and output type.

> [!thm] Convolution Working Test {#thm:harmonic-analysis-convolution-test}
> A solution in this chapter is valid when it identifies the object, applies a theorem with its real hypotheses, performs the estimate or computation, and returns an answer in the original variables.
> [!proof]
> The proof strategy is local to convolution: choose the correct representation, use the structural estimate, and check the endpoint or normalization before interpreting the result.

Source alignment: Pereyra-Ward 4.2 and 7.5 supply approximation and transform pedagogy; Murphy 2.5 and 6.2 supply modern estimates; Katznelson I and VI supply classical group and distribution cautions.

### Load-Bearing Objects

> [!def] Euclidean convolution {#def:04-convolution:1}
> `(f*g)(x)=integral f(x-y)g(y)dy` when the integral or limiting pairing is valid.

> [!def] Torus convolution {#def:04-convolution:2}
> `(f*g)(t)=(1/2pi)integral_0^{2pi} f(t-s)g(s)ds` with periodic variables.

> [!def] Approximate identity {#def:04-convolution:3}
> A family `K_epsilon` with total mass one, concentration near zero, and controlled tails.

> [!def] Fourier multiplication {#def:04-convolution:4}
> Under valid hypotheses, `widehat{f*g}=hat f hat g`.

### Theorem Shelf

> [!thm] Young inequality {#thm:04-convolution:1}
> If `1+1/r=1/p+1/q`, then `||f*g||_r<=||f||_p||g||_q` in the standard range.

> [!thm] Approximation theorem {#thm:04-convolution:2}
> Good approximate identities recover `f` in `Lp` or at Lebesgue points depending on hypotheses.

> [!thm] Support rule {#thm:04-convolution:3}
> For compact supports, `supp(f*g)` lies in the algebraic sum of supports; equality needs extra assumptions.

### Proof Architecture

- Use Holder, Minkowski, or interpolation for Young inequalities; the endpoint cases anchor the proof.
- Approximate identity arguments split the integral into near and far regions.
- Fourier multiplication follows from Fubini where integrability permits, and by density or duality elsewhere.

### Working Method

1. State the domain and normalization.
2. State the object class and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation, estimate, or limiting argument.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Compute `(1_[0,1]*1_[0,1])(x)`. {#ex:04-convolution-indicators}
> **Problem.** Compute `(1_[0,1]*1_[0,1])(x)`.
>
> **Setup.** Measure overlap of intervals `[0,1]` and `[x-1,x]`.
>
> **Steps.**
> 1. For `0<=x<=1`, overlap length is `x`.
> 2. For `1<=x<=2`, overlap length is `2-x`.
> 3. Outside `[0,2]`, overlap is zero.
>
> **Answer.** The convolution is the triangular function.
>
> **Check.** The support is the sum `[0,2]`.

> [!example] Explain Fejer means as convolution. {#ex:04-convolution-approximate-identity}
> **Problem.** Explain Fejer means as convolution.
>
> **Setup.** On `T`, `sigma_N f=F_N*f`.
>
> **Steps.**
> 1. Check total mass one so convolution keeps constants fixed.
> 2. Use positivity of `F_N` to treat the output as weighted averaging.
> 3. Use concentration near zero as `N` grows to transfer continuity of `f` into uniform approximation.
>
> **Answer.** Fejer means are convolution with a positive approximate identity.
>
> **Check.** This explains uniform convergence for continuous data.

> [!example] Bound `||f*g||_2` when `f in L1` and `g in L2`. {#ex:04-convolution-young}
> **Problem.** Bound `||f*g||_2` when `f in L1` and `g in L2`.
>
> **Setup.** Use Young with `p=1`, `q=2`, `r=2`.
>
> **Steps.**
> 1. Verify the endpoint relation `1+1/2=1+1/2` for the `L1*L2 -> L2` case.
> 2. Apply Young's theorem with the `L1` factor carrying the integrable kernel.
> 3. Keep the measure normalization fixed so the norm constant is not changed silently.
>
> **Answer.** `||f*g||_2<=||f||_1||g||_2`.
>
> **Check.** This does not require pointwise boundedness of `g`.

> [!example] When is `T*phi` defined for a distribution `T` and test function `phi`? {#ex:04-convolution-distribution}
> **Problem.** When is `T*phi` defined for a distribution `T` and test function `phi`?
>
> **Setup.** Test functions regularize distributions.
>
> **Steps.**
> 1. Define `(T*phi)(x)=<T,phi(x- dot)>`.
> 2. Smoothness follows by differentiating the test function.
> 3. Growth depends on the distribution class.
>
> **Answer.** Convolution with a test function produces a smooth function.
>
> **Check.** Convolution of two arbitrary distributions is not automatic.

## Edge Cases And Repairs

Do not use Euclidean formulas unchanged on `T`, finite groups, or LCA groups. Haar measure and normalization change constants and sometimes the dual object.

## Verification Lab

- Name the group and Haar measure.
- Check the spaces in Young or Fubini.
- Decide whether the output is function, norm estimate, or distribution.
- Check Fourier-side multiplication only after legality.

## Practice Prompts

- Compute convolution of two interval indicators with different lengths.
- Prove the `L1*Lp -> Lp` Young endpoint.
- Show how an approximate identity recovers a continuous compactly supported function.
- State conditions under which convolution of distributions is legal.
- Diagnose the error: `f*g` is always defined whenever both `f` and `g` are distributions.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the keyword is legal. Repair it by writing: `domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide whether they describe functions, norm limits, distributions, or operators. To the second: theorem names carry side conditions. To the third: endpoints and normalizations change the answer, so they must be fixed before computing.
