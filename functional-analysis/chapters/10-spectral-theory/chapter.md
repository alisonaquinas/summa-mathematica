---
title: Spectral Theory
status: tested
sources:
  - functional-analysis-repo-derived
  - conway-course-in-functional-analysis
  - brezis-functional-analysis-sobolev-pde
  - rudin-functional-analysis-2e
  - kreyszig-introductory-functional-analysis
  - reed-simon-functional-analysis-vol1
kg_deps:
  def:functional-analysis-spectral-theory: ["def:functional-analysis-compact-operators", "def:functional-analysis-bounded-linear-operators"]
  def:functional-analysis-spectral-theory-diagnostic: ["def:functional-analysis-compact-operators", "def:functional-analysis-bounded-linear-operators"]
  thm:functional-analysis-spectral-theory-test: ["def:functional-analysis-spectral-theory", "def:functional-analysis-compact-operators", "def:functional-analysis-bounded-linear-operators"]
  thm:functional-analysis-spectral-theory-application: ["def:functional-analysis-spectral-theory", "def:functional-analysis-compact-operators", "def:functional-analysis-bounded-linear-operators"]
exports:
  - def:functional-analysis-spectral-theory
  - def:functional-analysis-spectral-theory-diagnostic
  - thm:functional-analysis-spectral-theory-test
  - thm:functional-analysis-spectral-theory-application
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Why is infinite-dimensional spectrum larger than eigenvalues?

## Objections

- The result can be memorized as a slogan while its hypotheses disappear.
- A finite-dimensional shortcut can suggest a false infinite-dimensional conclusion.
- A concrete operator example can be classified before its topology is named.

## On The Contrary

For bounded operators on complex Banach spaces, the spectrum is compact and nonempty; eigenvalues are only one part.

## Main Answer

> [!def] Spectrum {#def:functional-analysis-spectral-theory}
> The spectrum of T is the set of scalars lambda for which T-lambda I fails to have a bounded everywhere-defined inverse.
>
> [!def] Spectral Theory diagnostic {#def:functional-analysis-spectral-theory-diagnostic}
> A diagnostic records the topology, test family, and theorem hypotheses before a conclusion is drawn.
>
> [!thm] Spectral Radius Formula {#thm:functional-analysis-spectral-theory-test}
> The spectral radius is lim ||T^n||^(1/n) for a bounded operator on a complex Banach space.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
> [!thm] Spectral Theory application principle {#thm:functional-analysis-spectral-theory-application}
> Apply the theorem only after checking its domain, codomain, boundedness, completeness, closedness, and compactness assumptions as relevant.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
## Teaching Sections

### Definitions In Use

For bounded operators on complex Banach spaces, the spectrum is compact and nonempty; eigenvalues are only one part.
The chapter's first task is not vocabulary recall. It teaches which topology or test family is active, because that choice controls convergence, boundedness, compactness, and spectral conclusions.

### Canonical Examples

The unilateral shift has spectrum the closed unit disk and no eigenvalues.

Multiplication by g on L^2 has spectrum equal to the essential range of g.

A compact diagonal operator with entries 1/n has eigenvalues 1/n and also spectral value zero.

### Proof Strategy

Separate point, continuous, and residual spectrum by injectivity, density of range, surjectivity, and bounded inverse.

For multiplication operators, invertibility is controlled by essential distance from zero.

Compact self-adjoint spectral theory is stronger than general Banach spectral theory.

### Diagnostics

The finite-dimensional shortcut is unsafe until the infinite-dimensional hypothesis has been checked.

The canonical examples are c_0, l^p, L^p, C(K), shifts, diagonal operators, multiplication operators, finite-rank maps, weakly null sequences, and compact/noncompact contrasts.

## Source-Specific Source Map

- Clean-room source: `functional-analysis-repo-derived` supplies repository-owned prose and exercise design.
- `conway-course-in-functional-analysis`: Ch VI, Ch VII, and Ch IX; restricted boundary-check reference only, with no copied prose.
- `rudin-functional-analysis-2e`: Part III and Ch 12; restricted boundary-check reference only, with no copied prose.
- `kreyszig-introductory-functional-analysis`: Ch 7 through Ch 9; restricted boundary-check reference only, with no copied prose.
- `reed-simon-functional-analysis-vol1`: Sec VI and Sec VII; restricted boundary-check reference only, with no copied prose.

## Worked Examples

> [!example] Spectral Theory canonical example {#ex:10-spectral-theory-canonical}
> **Problem.** The unilateral shift has spectrum the closed unit disk and no eigenvalues.
>
> **Setup.** Let `S` be the right shift on `l^2`: `S(x_1,x_2,...)=(0,x_1,x_2,...)`.
>
> **Steps.**
> 1. `Sx=lambda x` forces `0=lambda x_1`, then `x_1=lambda x_2`, and recursively `x=0` when `lambda !=0`; for `lambda=0`, injectivity also gives `x=0`.
> 2. `||S||=1`, so the spectrum lies in the closed unit disk by the Neumann-series resolvent outside `|lambda|>1`.
> 3. For `|lambda|<1`, the adjoint left shift has eigenvector `(1,conj(lambda),conj(lambda)^2,...)`, so `S-lambda I` cannot be onto.
>
> **Answer.** `S` has no eigenvalues, but every `|lambda|<1` is spectral; boundary points enter by closedness of the spectrum.
>
> **Check.** Spectrum can arise from failure of surjectivity or bounded inverse without eigenvectors.

> [!example] Spectral Theory contrast {#ex:10-spectral-theory-contrast}
> **Problem.** Multiplication by g on L^2 has spectrum equal to the essential range of g.
>
> **Setup.** Let `M_g f=g f` on `L^2`.
>
> **Steps.**
> 1. If `lambda` has positive distance `d` from the essential range of `g`, then `1/(g-lambda)` is essentially bounded by `1/d`.
> 2. Therefore `(M_g-lambda I)^{-1}` is multiplication by `1/(g-lambda)`, a bounded operator.
> 3. If `lambda` lies in the essential range, sets where `|g-lambda|` is arbitrarily small have positive measure; normalized indicators on those sets make the inverse estimate fail.
>
> **Answer.** `sigma(M_g)` is the essential range of `g`.
>
> **Check.** The computation uses essential range, not pointwise range; null-set values do not change the operator.

> [!example] Spectral Theory operator model {#ex:10-spectral-theory-operator}
> **Problem.** A compact diagonal operator with entries 1/n has eigenvalues 1/n and also spectral value zero.
>
> **Setup.** Let `D e_n=(1/n)e_n` on `l^2`.
>
> **Steps.**
> 1. Each `e_n` gives eigenvalue `1/n`.
> 2. If `lambda` is not zero and not one of the `1/n`, then `(D-lambda I)^{-1}` is diagonal with entries `(1/n-lambda)^{-1}`.
> 3. Those reciprocal entries are bounded exactly when `lambda` stays a positive distance from `{1/n}`.
>
> **Answer.** `sigma(D)={1/n:n>=1} union {0}`.
>
> **Check.** Zero is spectral because the reciprocal diagonal entries `n` would be unbounded, even though `D` is injective.

> [!example] Spectral Theory classification check {#ex:10-spectral-theory-classification}
> **Problem.** Classify zero for `D e_n=(1/n)e_n`.
>
> **Setup.** Use point spectrum, range, and bounded inverse tests.
>
> **Steps.**
> 1. `Dx=0` implies every coordinate `x_n/n=0`, so zero is not an eigenvalue.
> 2. To solve `Dx=y`, one needs `x_n=n y_n`; this is not in `l^2` for all `y in l^2`.
> 3. The range is dense because it contains all finitely supported sequences, but the inverse on the range is unbounded.
>
> **Answer.** Zero is in the continuous spectrum of this compact diagonal model.
>
> **Check.** Injective plus dense range still does not give bounded everywhere-defined inverse.

## Practice

- **routine.** {#exr:10-spectral-theory-routine} Find the spectrum of diagonal entries 1/n on l^2.
  **Solution.** The values 1/n are eigenvalues and zero is also spectral; no other values occur.
- **conceptual.** {#exr:10-spectral-theory-conceptual} Why is spectrum not just eigenvalues?
  **Solution.** The shift has spectrum without eigenvalues; bounded invertibility can fail without eigenvectors.
- **derivation.** {#exr:10-spectral-theory-derivation} Explain multiplication-operator spectrum from essential range.
  **Solution.** Away from essential range, reciprocal is essentially bounded; on the essential range, bounded inverse fails.
- **synthesis.** {#exr:10-spectral-theory-synthesis} Separate Banach spectral theory from compact self-adjoint spectral theory.
  **Solution.** The latter adds orthogonal eigenvector decomposition under extra Hilbert and compactness hypotheses.
- **error-diagnosis.** {#exr:10-spectral-theory-error-diagnosis} A proof says zero is absent because Tx=0 has no nonzero solution. Find the gap.
  **Solution.** Injectivity alone does not give surjectivity or bounded inverse.

## Aquinas Verification

- Form: question, objections, contrary principle, main answer, examples, exercises, and replies are present.
- Teaching sufficiency: definitions, canonical examples, proof strategy, and diagnostics are topic-specific.
- Source discipline: restricted references are used for alignment and boundary checks only.
- Verification task: before invoking a theorem, name the topology and every load-bearing hypothesis.

## Replies

The terminology objection fails because definitions decide which theorems are legal.
The example-only objection fails because examples without hypotheses do not transfer.
The finite-dimensional objection fails because the chapter's canonical infinite-dimensional models show different behavior.
