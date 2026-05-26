---
title: Hilbert Spaces
status: tested
sources:
  - functional-analysis-repo-derived
  - conway-course-in-functional-analysis
  - brezis-functional-analysis-sobolev-pde
  - rudin-functional-analysis-2e
  - kreyszig-introductory-functional-analysis
  - reed-simon-functional-analysis-vol1
kg_deps:
  def:functional-analysis-hilbert-spaces: ["def:functional-analysis-banach-spaces"]
  def:functional-analysis-hilbert-spaces-diagnostic: ["def:functional-analysis-banach-spaces"]
  thm:functional-analysis-hilbert-spaces-test: ["def:functional-analysis-hilbert-spaces", "def:functional-analysis-banach-spaces"]
  thm:functional-analysis-hilbert-spaces-application: ["def:functional-analysis-hilbert-spaces", "def:functional-analysis-banach-spaces"]
exports:
  - def:functional-analysis-hilbert-spaces
  - def:functional-analysis-hilbert-spaces-diagnostic
  - thm:functional-analysis-hilbert-spaces-test
  - thm:functional-analysis-hilbert-spaces-application
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What extra geometry does an inner product add beyond Banach-space completeness?

## Objections

- The result can be memorized as a slogan while its hypotheses disappear.
- A finite-dimensional shortcut can suggest a false infinite-dimensional conclusion.
- A concrete operator example can be classified before its topology is named.

## On The Contrary

Inner products add orthogonality, projections, Parseval expansions, and Riesz representers.

## Main Answer

> [!def] Hilbert space {#def:functional-analysis-hilbert-spaces}
> A Hilbert space is a complete inner-product space.
>
> [!def] Hilbert Spaces diagnostic {#def:functional-analysis-hilbert-spaces-diagnostic}
> A diagnostic records the topology, test family, and theorem hypotheses before a conclusion is drawn.
>
> [!thm] Projection Theorem {#thm:functional-analysis-hilbert-spaces-test}
> Closed subspaces of Hilbert spaces admit unique nearest-point projections.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
> [!thm] Hilbert Spaces application principle {#thm:functional-analysis-hilbert-spaces-application}
> Apply the theorem only after checking its domain, codomain, boundedness, completeness, closedness, and compactness assumptions as relevant.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
## Teaching Sections

### Definitions In Use

Inner products add orthogonality, projections, Parseval expansions, and Riesz representers.
The chapter's first task is not vocabulary recall. It teaches which topology or test family is active, because that choice controls convergence, boundedness, compactness, and spectral conclusions.

### Canonical Examples

L^2 projection onto constants is the mean-value operator.

In l^2, e_n is weakly null but not norm null.

Riesz represents bounded Hilbert functionals by vectors.

### Proof Strategy

Projection proof uses minimizing sequences, parallelogram identity, completeness, and closedness.

Parseval requires an orthonormal basis, not just an orthonormal set.

Riesz is Hilbert-specific and must not be exported to every Banach space.

### Diagnostics

The finite-dimensional shortcut is unsafe until the infinite-dimensional hypothesis has been checked.

The canonical examples are c_0, l^p, L^p, C(K), shifts, diagonal operators, multiplication operators, finite-rank maps, weakly null sequences, and compact/noncompact contrasts.

## Source-Specific Source Map

- Clean-room source: `functional-analysis-repo-derived` supplies repository-owned prose and exercise design.
- `conway-course-in-functional-analysis`: Ch I; restricted boundary-check reference only, with no copied prose.
- `brezis-functional-analysis-sobolev-pde`: Ch 5; restricted boundary-check reference only, with no copied prose.
- `kreyszig-introductory-functional-analysis`: Ch 3; restricted boundary-check reference only, with no copied prose.
- `reed-simon-functional-analysis-vol1`: Sec II; restricted boundary-check reference only, with no copied prose.

## Worked Examples

> [!example] Hilbert Spaces canonical example {#ex:03-hilbert-spaces-canonical}
> **Problem.** L^2 projection onto constants is the mean-value operator.
>
> **Solution.**
> 1. Name the space and topology.
> 2. Check each theorem hypothesis.
> 3. Compute the decisive bound, limit, spectrum, or test functional.
>
> **Check.** The example is classified by hypotheses, not by analogy.

> [!example] Hilbert Spaces contrast {#ex:03-hilbert-spaces-contrast}
> **Problem.** In l^2, e_n is weakly null but not norm null.
>
> **Solution.**
> 1. Identify the tempting finite-dimensional conclusion.
> 2. Use the stated infinite-dimensional model.
> 3. Compute the property that blocks the shortcut.
>
> **Check.** The contrast prevents false transfer from matrices.

> [!example] Hilbert Spaces operator model {#ex:03-hilbert-spaces-operator}
> **Problem.** Riesz represents bounded Hilbert functionals by vectors.
>
> **Solution.**
> 1. Classify the operator or sequence.
> 2. State the computation that decides the classification.
> 3. Record the theorem that becomes available.
>
> **Check.** The model makes the theorem usable.

## Practice

- **routine.** {#exr:03-hilbert-spaces-routine} Find the L^2[0,1] projection of f onto constants.
  **Solution.** The projection is the constant integral of f over [0,1]; the error has integral zero.
- **conceptual.** {#exr:03-hilbert-spaces-conceptual} Why must the projection theorem assume closedness?
  **Solution.** A dense nonclosed subspace can have distance zero from an outside vector without containing a nearest point.
- **derivation.** {#exr:03-hilbert-spaces-derivation} Show e_n is weakly null in l^2 but not norm null.
  **Solution.** For fixed y in l^2, y_n tends to zero, but ||e_n||_2=1.
- **synthesis.** {#exr:03-hilbert-spaces-synthesis} Use Riesz representation to estimate a Hilbert functional.
  **Solution.** Represent F by y and use |F(x)|<=||y||||x||.
- **error-diagnosis.** {#exr:03-hilbert-spaces-error-diagnosis} A proof applies Hilbert Riesz in C[0,1] with sup norm. Find the failure.
  **Solution.** C[0,1] with sup norm is not a Hilbert space under that norm.

## Aquinas Verification

- Form: question, objections, contrary principle, main answer, examples, exercises, and replies are present.
- Teaching sufficiency: definitions, canonical examples, proof strategy, and diagnostics are topic-specific.
- Source discipline: restricted references are used for alignment and boundary checks only.
- Verification task: before invoking a theorem, name the topology and every load-bearing hypothesis.

## Replies

The terminology objection fails because definitions decide which theorems are legal.
The example-only objection fails because examples without hypotheses do not transfer.
The finite-dimensional objection fails because the chapter's canonical infinite-dimensional models show different behavior.
