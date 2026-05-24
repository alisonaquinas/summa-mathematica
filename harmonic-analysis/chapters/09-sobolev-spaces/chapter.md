---
title: Sobolev Spaces
status: tested
sources:
  - harmonic-analysis-repo-derived ch.9
kg_deps:
  def:harmonic-analysis-sobolev-spaces: []
  thm:harmonic-analysis-sobolev-spaces-test:
    - def:harmonic-analysis-sobolev-spaces
exports:
  - def:harmonic-analysis-sobolev-spaces
  - thm:harmonic-analysis-sobolev-spaces-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What must a learner know to use sobolev spaces as harmonic analysis rather
than as a memorized label?

## Objections

One objection says formulas are enough. Another says theorem names can be used
without stating hypotheses. A third says convergence modes, endpoint cases, and
normalizations can be repaired after the computation.

## On The Contrary

Harmonic-analysis methods work only when the domain, normalization, function
space, and theorem output are explicit.

## Main Answer

> [!def] Sobolev Spaces {#def:harmonic-analysis-sobolev-spaces}
> `W^{k,p}(Omega)` consists of Lp functions whose weak derivatives up to order k lie in Lp. On Rn, `H^s` can be defined by `integral (1+|xi|^2)^s |hat f(xi)|^2 dxi`. Weak derivatives satisfy `integral u partial^alpha phi=(-1)^{|alpha|} integral v_alpha phi`.

> [!thm] Sobolev Spaces Working Test {#thm:harmonic-analysis-sobolev-spaces-test}
> Sobolev embedding is hypothesis-sensitive. If `0<s<n/p` and `1/q=1/p-s/n`, then standard Sobolev theory embeds `W^{s,p}` into Lq. If `s>n/2`, Hs often has continuous representatives and algebra estimates. Trace theorems on smooth domains typically require `s>1/2` and map to boundary regularity `s-1/2`.
> [!proof]
> Fourier weights show derivatives as powers of frequency. Embeddings follow from fractional integration or Littlewood-Paley estimates. Trace estimates separate normal and tangential regularity and require enough normal smoothness to define boundary values.

Source alignment: Murphy 6.2 and 9; harmonic-analysis/PDE bridge material.

Load-bearing ideas:

- weak derivatives
- Wkp
- Hs Fourier norm
- Sobolev embedding
- trace theorem
- interpolation
- product estimates
- domain and exponent hypotheses

## Working Method

1. State the domain and normalization.
2. State the function space and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation or estimate.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Find the target for `W^{1,2}(R^3)`. {#ex:09-sobolev-spaces-embedding}
> **Problem.** Find the target for `W^{1,2}(R^3)`.
>
> **Setup.** Use `1/q=1/p-s/n`.
>
> **Steps.**
> 1. Set p=2, s=1, n=3.
> 2. Compute `1/q=1/2-1/3=1/6`.
> 3. Read q.
>
> **Answer.** The target is L6.
>
> **Check.** Dimension is essential.

> [!example] Why is a step function not H1 across its jump? {#ex:09-sobolev-spaces-jump}
> **Problem.** Why is a step function not H1 across its jump?
>
> **Setup.** Its weak derivative contains delta.
>
> **Steps.**
> 1. Compute distributional derivative.
> 2. Observe delta is not L2.
> 3. Compare with H1 definition.
>
> **Answer.** It fails H1 because its weak derivative is not in L2.
>
> **Check.** The value at the jump is irrelevant.

## Practice Prompts

- Define weak first derivative.
- Why mention n and p in embeddings?
- Show H1 controls first derivatives in L2.
- When can an Hs trace be expected?
- A solution says Hs is always an algebra. Correct it.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the
keyword is legal. Repair it by writing:
`domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide
whether they describe functions, L2 limits, distributions, or operators. To the
second: theorem names carry side conditions. To the third: endpoints and
normalizations change the answer, so they must be fixed before computing.
