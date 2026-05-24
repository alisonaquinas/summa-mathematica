---
title: Convolution
status: tested
sources:
  - harmonic-analysis-repo-derived ch.4
kg_deps:
  def:harmonic-analysis-convolution: []
  thm:harmonic-analysis-convolution-test:
    - def:harmonic-analysis-convolution
exports:
  - def:harmonic-analysis-convolution
  - thm:harmonic-analysis-convolution-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What must a learner know to use convolution as harmonic analysis rather
than as a memorized label?

## Objections

One objection says formulas are enough. Another says theorem names can be used
without stating hypotheses. A third says convergence modes, endpoint cases, and
normalizations can be repaired after the computation.

## On The Contrary

Harmonic-analysis methods work only when the domain, normalization, function
space, and theorem output are explicit.

## Main Answer

> [!def] Convolution {#def:harmonic-analysis-convolution}
> For functions on Rn, `(f*g)(x)=integral f(x-y)g(y) dy` when the integral is meaningful. On T, integrate over one period with normalized Haar measure. Convolution makes translation structure algebraic: kernels average, approximate identities recover f, and Fourier transform turns convolution into multiplication.

> [!thm] Convolution Working Test {#thm:harmonic-analysis-convolution-test}
> If `1<=p,q,r<=infinity` and `1+1/r=1/p+1/q`, Young's inequality gives `||f*g||_r<=||f||_p||g||_q`. For integrable f and g, `hat(f*g)=hat f hat g`. If `K_epsilon` is an approximate identity, then `K_epsilon*f` converges to f in Lp for finite p and uniformly for suitably continuous f.
> [!proof]
> Young's inequality follows from Holder and Minkowski with interpolation. The Fourier identity follows from Fubini and a change of variables. Approximate identity convergence splits the integral into a local part controlled by continuity or Lp translation continuity and a tail controlled by kernel concentration.

Source alignment: Pereyra-Ward 4.2 and 7.5; Murphy 2.5 and 6.2; Katznelson I and VI.

Load-bearing ideas:

- convolution on R, Rn, and T
- Young inequality
- support
- smoothing
- approximate identities
- convolution theorem
- kernel operators

## Working Method

1. State the domain and normalization.
2. State the function space and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation or estimate.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Compute `(1_[0,1]*1_[0,1])(x)`. {#ex:04-convolution-indicators}
> **Problem.** Compute `(1_[0,1]*1_[0,1])(x)`.
>
> **Setup.** Measure overlap of `[0,1]` and `[x-1,x]`.
>
> **Steps.**
> 1. Find constraints `0<=y<=1` and `0<=x-y<=1`.
> 2. Intersect intervals.
> 3. Take length.
>
> **Answer.** It is 0 outside [0,2], equals x on [0,1], and equals `2-x` on [1,2].
>
> **Check.** Support expands to the sum of supports.

> [!example] Explain Fejer means as convolution. {#ex:04-convolution-approximate-identity}
> **Problem.** Explain Fejer means as convolution.
>
> **Setup.** Fejer kernels have mass one, positivity, and concentration.
>
> **Steps.**
> 1. Write `sigma_N f=F_N*f`.
> 2. Use positivity as weighted averaging.
> 3. Use tail concentration.
>
> **Answer.** For continuous f, `F_N*f` converges uniformly to f.
>
> **Check.** The proof uses kernel properties, not partial-sum convergence.

## Practice Prompts

- When is `f*g` bounded if f is in L1?
- Why does convolution with a smooth compact kernel smooth f?
- Derive `hat(f*g)=hat f hat g`.
- Solve `u-lambda u''=f` formally by convolution.
- A solution claims convolution preserves support size. Correct it.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the
keyword is legal. Repair it by writing:
`domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide
whether they describe functions, L2 limits, distributions, or operators. To the
second: theorem names carry side conditions. To the third: endpoints and
normalizations change the answer, so they must be fixed before computing.
