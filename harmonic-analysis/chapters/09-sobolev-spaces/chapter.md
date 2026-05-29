---
title: Sobolev Spaces
status: tested
sources:
  - harmonic-analysis-repo-derived ch.9
kg_deps:
  def:harmonic-analysis-sobolev-spaces: []
  thm:harmonic-analysis-sobolev-spaces-test:
    - def:harmonic-analysis-sobolev-spaces
    - 03-distributions
    - 05-l2-methods
    - 07-singular-integrals
exports:
  - def:harmonic-analysis-sobolev-spaces
  - thm:harmonic-analysis-sobolev-spaces-test
  - def:09-sobolev-spaces:1
  - def:09-sobolev-spaces:2
  - def:09-sobolev-spaces:3
  - def:09-sobolev-spaces:4
  - thm:09-sobolev-spaces:1
  - thm:09-sobolev-spaces:2
  - thm:09-sobolev-spaces:3
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does harmonic analysis measure smoothness when derivatives are weak or fractional?

## Objections

One objection says the familiar formula is enough. Another says theorem names can be used without restating their hypotheses. A third says endpoint cases, constants, and topology can be repaired after the computation.

## On The Contrary

Sobolev conclusions are hypothesis-sensitive: dimension, domain, exponent, and boundary regularity all matter.

## Main Answer

> [!def] Sobolev Spaces {#def:harmonic-analysis-sobolev-spaces}
> This chapter studies weak derivatives, `W^{k,p}`, Fourier-defined `H^s`, Sobolev embedding, trace, product estimates, and endpoint limits. The working object is not a bare formula; it is a formula plus domain, measure normalization, function space, and output type.

> [!thm] Sobolev Spaces Working Test {#thm:harmonic-analysis-sobolev-spaces-test}
> A solution in this chapter is valid when it identifies the object, applies a theorem with its real hypotheses, performs the estimate or computation, and returns an answer in the original variables.
> [!proof]
> The proof strategy is local to sobolev spaces: choose the correct representation, use the structural estimate, and check the endpoint or normalization before interpreting the result.

Source alignment: Murphy 6.2 and 9 supply Sobolev, fractional, and PDE-facing estimates; the harmonic-analysis/PDE bridge supplies domain and endpoint discipline.

### Load-Bearing Objects

> [!def] Weak Sobolev space {#def:09-sobolev-spaces:1}
> `W^{k,p}(Omega)` consists of `Lp` functions whose weak derivatives up to order `k` are in `Lp`.

> [!def] Fourier Sobolev space {#def:09-sobolev-spaces:2}
> `H^s(R^n)` is measured by `integral (1+|xi|^2)^s |hat f(xi)|^2 dxi`.

> [!def] Critical exponent {#def:09-sobolev-spaces:3}
> For `kp<n`, the target exponent satisfies `1/q=1/p-k/n`; endpoints require separate care.

> [!def] Trace {#def:09-sobolev-spaces:4}
> Boundary values require enough smoothness and a suitable domain; they are not pointwise restrictions for arbitrary `Lp` classes.

### Theorem Shelf

> [!thm] Sobolev embedding {#thm:09-sobolev-spaces:1}
> Under standard domain hypotheses, derivatives in `Lp` imply improved integrability or continuity depending on `k,p,n`.

> [!thm] Fourier derivative equivalence {#thm:09-sobolev-spaces:2}
> For integer `k` on `R^n`, `H^k` is equivalent to having all weak derivatives up to `k` in `L2`.

> [!thm] Trace theorem {#thm:09-sobolev-spaces:3}
> On regular domains, functions with enough Sobolev smoothness have boundary traces in lower-order spaces.

### Proof Architecture

- Fourier weights turn derivatives into multipliers and compare sums of `|xi|^{2alpha}|hat f|^2` with `(1+|xi|^2)^k|hat f|^2`.
- Embedding uses fractional integration, maximal estimates, or Littlewood-Paley decompositions depending on the setting.
- Trace proofs flatten the boundary locally and estimate one normal variable with a one-dimensional Sobolev argument.

### Working Method

1. State the domain and normalization.
2. State the object class and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation, estimate, or limiting argument.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Find the target for `W^{1,2}(R^3)`. {#ex:09-sobolev-spaces-embedding}
> **Problem.** Find the target for `W^{1,2}(R^3)`.
>
> **Setup.** Use `1/q=1/2-1/3`.
>
> **Steps.**
> 1. Compute `1/q=1/2-1/3=1/6` from the Sobolev exponent formula.
> 2. Thus `q=6`, giving the target integrability exponent.
> 3. State the embedding together with the dimension and domain assumptions.
>
> **Answer.** `W^{1,2}(R^3)` embeds into `L6(R^3)`.
>
> **Check.** The same exponent is not valid in every dimension.

> [!example] Why is a step function not `H1` across its jump? {#ex:09-sobolev-spaces-jump}
> **Problem.** Why is a step function not `H1` across its jump?
>
> **Setup.** Its weak derivative contains a delta mass.
>
> **Steps.**
> 1. Compute distributional derivative.
> 2. A delta is not an `L2` function.
> 3. Therefore the weak derivative is not in `L2`.
>
> **Answer.** The step is not in `H1` across the jump.
>
> **Check.** It may belong to lower fractional spaces below the jump threshold.

> [!example] Show why one derivative in `L2` controls high-frequency weight. {#ex:09-sobolev-spaces-fourier-weight}
> **Problem.** Show why one derivative in `L2` controls high-frequency weight.
>
> **Setup.** Use `widehat{partial_j f}=2pi i xi_j hat f`.
>
> **Steps.**
> 1. Sum derivative norms over `j`.
> 2. Obtain a multiple of `int |xi|^2|hat f|^2`.
> 3. Add the `L2` term for low frequencies.
>
> **Answer.** The `H1` norm is equivalent to `L2` plus first weak derivatives in `L2`.
>
> **Check.** Constants depend on the transform convention.

> [!example] Why does trace require domain assumptions? {#ex:09-sobolev-spaces-trace}
> **Problem.** Why does trace require domain assumptions?
>
> **Setup.** Boundary restriction is lower-dimensional.
>
> **Steps.**
> 1. Arbitrary rough domains lack uniform flattening.
> 2. Point values are not defined for general Sobolev representatives.
> 3. Regular domains permit bounded trace operators.
>
> **Answer.** Trace is an operator theorem, not naive evaluation.
>
> **Check.** State boundary regularity before using it.

## Solved Proof Practice

**Fourier `H1` equivalence.** For Schwartz `u`, Plancherel gives `||partial_j u||_2^2 = int |xi_j|^2 |hat u(xi)|^2 dxi` up to the fixed Fourier constants. Summing over `j` and adding `||u||_2^2` gives a norm comparable to `int (1+|xi|^2)|hat u|^2`. Density extends the equivalence to all `u in H1`, identifying the Fourier definition with one weak derivative in `L2`.

**Critical and boundary caution.** For `W^{1,2}(R^4)`, the target exponent is `4`, not infinity. At the critical line `kp=n`, the usual formula no longer gives a finite higher exponent and must be replaced by endpoint results such as BMO or exponential-integrability statements in the correct setting. Boundary traces also require domain hypotheses such as Lipschitz regularity; `W^{1,p}` alone does not create pointwise boundary values on arbitrary domains.

## Edge Cases And Repairs

Endpoint embeddings are traps. `kp=n` and `p=1` often require weak, BMO, Orlicz, or Besov-type replacements.

## Verification Lab

- Record `n,k,p` and domain.
- Choose weak-derivative or Fourier definition.
- Check critical exponent.
- State endpoint or trace restrictions.
- Verify constants after normalization.

## Practice Prompts

- Compute the Sobolev target exponent for `W^{1,2}(R^4)`.
- Prove the Fourier equivalence between `H1` and one weak derivative in `L2`.
- Explain why a jump creates a distributional derivative outside `L2`.
- State what changes at the critical case `kp=n`.
- Diagnose the error: if `u in W^{1,p}`, then `u` has pointwise boundary values on every domain.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the keyword is legal. Repair it by writing: `domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide whether they describe functions, norm limits, distributions, or operators. To the second: theorem names carry side conditions. To the third: endpoints and normalizations change the answer, so they must be fixed before computing.
