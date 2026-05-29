---
title: Abstract Harmonic Analysis
status: tested
sources:
  - harmonic-analysis-repo-derived ch.11
kg_deps:
  def:harmonic-analysis-abstract-harmonic-analysis: []
  thm:harmonic-analysis-abstract-harmonic-analysis-test:
    - def:harmonic-analysis-abstract-harmonic-analysis
    - 04-convolution
    - 05-l2-methods
exports:
  - def:harmonic-analysis-abstract-harmonic-analysis
  - thm:harmonic-analysis-abstract-harmonic-analysis-test
  - def:11-abstract-harmonic-analysis:1
  - def:11-abstract-harmonic-analysis:2
  - def:11-abstract-harmonic-analysis:3
  - def:11-abstract-harmonic-analysis:4
  - thm:11-abstract-harmonic-analysis:1
  - thm:11-abstract-harmonic-analysis:2
  - thm:11-abstract-harmonic-analysis:3
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What remains of Fourier analysis when the domain is a group instead of `R` or `T`?

## Objections

One objection says the familiar formula is enough. Another says theorem names can be used without restating their hypotheses. A third says endpoint cases, constants, and topology can be repaired after the computation.

## On The Contrary

The real object is not the coordinate formula but translation, Haar measure, characters, and duality.

## Main Answer

> [!def] Abstract Harmonic Analysis {#def:harmonic-analysis-abstract-harmonic-analysis}
> This chapter studies locally compact abelian groups, Haar measure, characters, dual groups, finite and compact transforms, inversion, convolution algebras, and Tauberian boundaries. The working object is not a bare formula; it is a formula plus domain, measure normalization, function space, and output type.

> [!thm] Abstract Harmonic Analysis Working Test {#thm:harmonic-analysis-abstract-harmonic-analysis-test}
> A solution in this chapter is valid when it identifies the object, applies a theorem with its real hypotheses, performs the estimate or computation, and returns an answer in the original variables.
> [!proof]
> The proof strategy is local to abstract harmonic analysis: choose the correct representation, use the structural estimate, and check the endpoint or normalization before interpreting the result.

Source alignment: Murphy 4 supplies LCA group machinery; Pereyra-Ward 6.9 supplies finite and pedagogical dual examples; Katznelson VII-VIII supplies Banach algebra and Tauberian boundary material.

### Load-Bearing Objects

> [!def] Haar measure {#def:11-abstract-harmonic-analysis:1}
> A translation-invariant measure on a locally compact group, unique up to scale; compact groups are usually normalized to total mass one.

> [!def] Character {#def:11-abstract-harmonic-analysis:2}
> A continuous homomorphism from an abelian group into the unit circle.

> [!def] Dual group {#def:11-abstract-harmonic-analysis:3}
> The group of characters with its natural topology.

> [!def] Group Fourier transform {#def:11-abstract-harmonic-analysis:4}
> `hat f(gamma)=integral_G f(x)overline{gamma(x)} dmu(x)` under the chosen Haar normalization.

### Theorem Shelf

> [!thm] Finite inversion {#thm:11-abstract-harmonic-analysis:1}
> On a finite abelian group, characters form an orthogonal basis and inversion is a finite sum with the correct group-size normalization.

> [!thm] Pontryagin duality {#thm:11-abstract-harmonic-analysis:2}
> Under LCA hypotheses, the double dual identifies with the original group.

> [!thm] Convolution transform {#thm:11-abstract-harmonic-analysis:3}
> Convolution on the group becomes multiplication on the dual when the integrability hypotheses hold.

### Proof Architecture

- Finite groups reduce to orthogonality of character tables.
- Compact groups use normalized Haar measure and discrete duals; discrete groups use compact duals.
- Banach algebra and Tauberian statements require extra spectral machinery and are treated as boundary material, not casual consequences.

### Working Method

1. State the domain and normalization.
2. State the object class and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation, estimate, or limiting argument.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Describe characters of `C3`. {#ex:11-abstract-harmonic-analysis-c3}
> **Problem.** Describe characters of `C3`.
>
> **Setup.** Let `omega=e^{2pi i/3}` and group elements be `0,1,2`.
>
> **Steps.**
> 1. For each `k=0,1,2`, define `chi_k(j)=omega^{kj}`.
> 2. Check homomorphism property.
> 3. List three distinct characters.
>
> **Answer.** The dual of `C3` is again a three-element cyclic group.
>
> **Check.** The identification depends on a generator choice.

> [!example] Compare duals of `Z`, `T`, and `R`. {#ex:11-abstract-harmonic-analysis-duals}
> **Problem.** Compare duals of `Z`, `T`, and `R`.
>
> **Setup.** Use standard LCA duality.
>
> **Steps.**
> 1. Characters of `Z` are determined by image of `1`, giving `T`.
> 2. Characters of `T` are integer powers, giving `Z`.
> 3. `R` is self-dual after choosing the exponential convention.
>
> **Answer.** `hat Z=T`, `hat T=Z`, and `hat R=R` up to convention.
>
> **Check.** Topology is part of the statement.

> [!example] Compute inversion on a finite group of size `N`. {#ex:11-abstract-harmonic-analysis-finite-transform}
> **Problem.** Compute inversion on a finite group of size `N`.
>
> **Setup.** Use normalized counting measure or unnormalized counting measure consistently.
>
> **Steps.**
> 1. Define `hat f(chi)=sum_x f(x)overline{chi(x)}` for unnormalized counting.
> 2. Use character orthogonality.
> 3. Recover `f(x)=N^{-1}sum_chi hat f(chi)chi(x)`.
>
> **Answer.** The factor is `1/N` for unnormalized counting.
>
> **Check.** Changing Haar normalization moves the factor.

> [!example] Show convolution becomes multiplication on a finite abelian group. {#ex:11-abstract-harmonic-analysis-convolution}
> **Problem.** Show convolution becomes multiplication on a finite abelian group.
>
> **Setup.** Use sums over group elements.
>
> **Steps.**
> 1. Write `hat{f*g}(chi)=sum_x sum_y f(x-y)g(y)overline{chi(x)}`.
> 2. Change variables `z=x-y`.
> 3. Split the character into factors.
>
> **Answer.** `hat{f*g}(chi)=hat f(chi)hat g(chi)`.
>
> **Check.** This is the same structural theorem as on `R` and `T`.

## Solved Proof Practice

**Finite character orthogonality.** Let `G` be finite abelian with normalized counting measure. For characters `chi,psi`, average `chi(x)conj(psi(x))` over `G`. If `chi=psi`, the average is `1`. If not, `theta=chi conj(psi)` is nontrivial, so choose `a` with `theta(a)!=1`; translation invariance gives `A=average_x theta(ax)=theta(a)A`, hence `A=0`.

**Inversion constants.** With `hat f(chi)=|G|^{-1}sum_x f(x)conj(chi(x))`, orthogonality gives `sum_chi hat f(chi)chi(y)=|G|^{-1}sum_x f(x)sum_chi chi(y)conj(chi(x))=f(y)`. The normalized measure puts the factor in the transform, not in the inversion sum.

**Tauberian boundary.** Character orthogonality proves finite Fourier inversion. Wiener's and Gelfand-style Tauberian statements need Banach algebras, maximal ideal spaces, spectra, regularity, and closure of ideals. Those hypotheses are additional analytic structure, not consequences of finite-group orthogonality.

## Edge Cases And Repairs

Do not blur introductory LCA Fourier analysis with Banach algebra or Tauberian theorems. The latter need spectrum, ideals, and extra hypotheses.

## Verification Lab

- Name the group and topology.
- Fix Haar normalization.
- List the dual group.
- Check inversion constants.
- Separate finite, compact, discrete, and noncompact cases.

## Practice Prompts

- Write all characters of `C4`.
- Prove character orthogonality on a finite abelian group.
- Compute the transform and inversion constants for normalized counting measure.
- Explain why `hat Z=T` includes topology, not only set bijection.
- Diagnose the error: Banach algebra Tauberian conclusions follow from character orthogonality alone.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the keyword is legal. Repair it by writing: `domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide whether they describe functions, norm limits, distributions, or operators. To the second: theorem names carry side conditions. To the third: endpoints and normalizations change the answer, so they must be fixed before computing.
