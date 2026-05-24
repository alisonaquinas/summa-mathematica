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
  def:functional-analysis-hilbert-spaces: []
  thm:functional-analysis-hilbert-spaces-test:
    - def:functional-analysis-hilbert-spaces
exports:
  - def:functional-analysis-hilbert-spaces
  - thm:functional-analysis-hilbert-spaces-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does hilbert spaces teach functional analysis rather than a generic procedure list?

## Objections

One objection says the topic is only terminology. Another says examples are enough without hypotheses. A third treats infinite-dimensional cases as if finite-dimensional linear algebra already explains them.

## On The Contrary

The core theorems of functional analysis work only when the norm, topology, linearity, completeness, and boundedness assumptions are explicit.

## Main Answer

> [!def] Functional Analysis Hilbert Spaces {#def:functional-analysis-hilbert-spaces}
> A Hilbert space is a complete inner product space with norm ||x||=sqrt(<x,x>).

> [!thm] Functional Analysis Hilbert Spaces Test {#thm:functional-analysis-hilbert-spaces-test}
> Hilbert arguments use Cauchy-Schwarz, projection onto closed subspaces, orthonormal bases, Parseval/Riesz-Fischer, and Riesz representation.
> [!proof]
> Cauchy-Schwarz follows from positivity of ||x-alpha y||^2. Projection uses completeness and the parallelogram identity. In l^2, e_n is an ONB and e_n -> 0 weakly but not in norm. In L^2[0,1], projection onto constants is integration against 1.

## Source-Aligned Teaching Core

- Inner products
- Cauchy-Schwarz
- projection
- ONB/Parseval
- Riesz representation

## Worked Example

> [!example] Routine construction {#ex:03-hilbert-spaces-routine}
> **Problem.** Project (1,2,3) onto span{(1,1,1)}.
>
> **Solution.** (<x,u>/<u,u>)u=(6/3)(1,1,1)=(2,2,2).
>
> **Check.** The answer names the space, verifies the relevant hypothesis, and uses the chapter definition or theorem.

## Diagnostic Example

> [!example] Boundary check {#ex:03-hilbert-spaces-diagnostic}
> **Problem.** Give a near-miss for hilbert spaces.
>
> **Solution.** A typical error is dropping a load-bearing hypothesis: completeness for Banach pillars, boundedness for operators, closedness for projection or graph arguments, compactness for spectral decomposition, or the correct weak versus weak-star test family.
>
> **Check.** The repaired statement identifies the exact missing hypothesis.

## Practice

- **routine.** Project (1,2,3) onto span{(1,1,1)}.
  **Solution.** (<x,u>/<u,u>)u=(6/3)(1,1,1)=(2,2,2).
- **conceptual.** State the definition and one theorem hypothesis that cannot be omitted.
  **Solution.** Use the definition block and theorem block above; the omitted hypothesis changes the conclusion or makes it false.
- **derivation.** Reproduce the proof sketch in three sentences.
  **Solution.** Identify the structural input, the main inequality/category/compactness step, and the final verification.
- **synthesis.** Connect this chapter to a later topic in the book.
  **Solution.** Use the dependency list: Inner products feeds into Riesz representation.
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
