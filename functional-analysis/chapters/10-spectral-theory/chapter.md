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
  def:functional-analysis-spectral-theory: []
  thm:functional-analysis-spectral-theory-test:
    - def:functional-analysis-spectral-theory
exports:
  - def:functional-analysis-spectral-theory
  - thm:functional-analysis-spectral-theory-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does spectral theory teach functional analysis rather than a generic procedure list?

## Objections

One objection says the topic is only terminology. Another says examples are enough without hypotheses. A third treats infinite-dimensional cases as if finite-dimensional linear algebra already explains them.

## On The Contrary

The core theorems of functional analysis work only when the norm, topology, linearity, completeness, and boundedness assumptions are explicit.

## Main Answer

> [!def] Functional Analysis Spectral Theory {#def:functional-analysis-spectral-theory}
> For bounded T on a complex Banach space, rho(T) is the set where T-lambda I is bijective with bounded inverse; sigma(T)=C minus rho(T).

> [!thm] Functional Analysis Spectral Theory Test {#thm:functional-analysis-spectral-theory-test}
> The spectrum is nonempty compact and lies in |lambda|<=||T||. r(T)=lim ||T^n||^(1/n). Compact self-adjoint operators decompose into orthogonal eigenspaces.
> [!proof]
> For |lambda|>||T||, Neumann series in T/lambda inverts T-lambda I. Infinite-dimensional spectrum is not just eigenvalues: shifts and multiplication operators have spectral values without eigenvectors.

## Source-Aligned Teaching Core

- Spectrum/resolvent
- point/continuous/residual spectrum
- spectral radius
- shift/multiplication examples
- compact self-adjoint theorem

## Worked Example

> [!example] Routine construction {#ex:10-spectral-theory-routine}
> **Problem.** Find sigma(cI).
>
> **Solution.** cI-lambda I is invertible exactly when lambda != c, so sigma(cI)={c}.
>
> **Check.** The answer names the space, verifies the relevant hypothesis, and uses the chapter definition or theorem.

## Diagnostic Example

> [!example] Boundary check {#ex:10-spectral-theory-diagnostic}
> **Problem.** Give a near-miss for spectral theory.
>
> **Solution.** A typical error is dropping a load-bearing hypothesis: completeness for Banach pillars, boundedness for operators, closedness for projection or graph arguments, compactness for spectral decomposition, or the correct weak versus weak-star test family.
>
> **Check.** The repaired statement identifies the exact missing hypothesis.

## Practice

- **routine.** Find sigma(cI).
  **Solution.** cI-lambda I is invertible exactly when lambda != c, so sigma(cI)={c}.
- **conceptual.** State the definition and one theorem hypothesis that cannot be omitted.
  **Solution.** Use the definition block and theorem block above; the omitted hypothesis changes the conclusion or makes it false.
- **derivation.** Reproduce the proof sketch in three sentences.
  **Solution.** Identify the structural input, the main inequality/category/compactness step, and the final verification.
- **synthesis.** Connect this chapter to a later topic in the book.
  **Solution.** Use the dependency list: Spectrum/resolvent feeds into compact self-adjoint theorem.
- **error-diagnosis.** Explain why the finite-dimensional shortcut can fail.
  **Solution.** Infinite-dimensional spaces distinguish bounded from compact, weak from norm convergence, and eigenvalues from spectrum.

## Working Method

1. Name the space, scalar field, and topology.
2. State the exact definition or theorem.
3. Check completeness, boundedness, closedness, compactness, or dual-pairing hypotheses.
4. Work the example in the given norm or topology.
5. Reject conclusions that use a missing or stronger hypothesis.

## Replies

Definitions do not slow the work; they say when the work is legal. Examples teach only after hypotheses are visible. Infinite-dimensional counterexamples are central evidence, not edge decoration.
