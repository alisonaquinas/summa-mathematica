---
title: Duality
status: tested
sources:
  - functional-analysis-repo-derived
  - conway-course-in-functional-analysis
  - brezis-functional-analysis-sobolev-pde
  - rudin-functional-analysis-2e
  - kreyszig-introductory-functional-analysis
  - reed-simon-functional-analysis-vol1
kg_deps:
  def:functional-analysis-duality: []
  thm:functional-analysis-duality-test:
    - def:functional-analysis-duality
exports:
  - def:functional-analysis-duality
  - thm:functional-analysis-duality-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does duality teach functional analysis rather than a generic procedure list?

## Objections

One objection says the topic is only terminology. Another says examples are enough without hypotheses. A third treats infinite-dimensional cases as if finite-dimensional linear algebra already explains them.

## On The Contrary

The core theorems of functional analysis work only when the norm, topology, linearity, completeness, and boundedness assumptions are explicit.

## Main Answer

> [!def] Functional Analysis Duality {#def:functional-analysis-duality}
> The continuous dual $X^*$ is the Banach space of bounded linear functionals with ||f||=sup_{||x||<=1}|f(x)|. The canonical embedding is Jx(f)=f(x).

> [!thm] Functional Analysis Duality Test {#thm:functional-analysis-duality-test}
> Hilbert Riesz represents $H^*$ by inner products; $(l^p)^*=l^q$ for 1<p<infinity; reflexivity means J maps X onto $X^{**}$.
> [!proof]
> Holder gives l^q functionals on l^p. Hahn-Banach gives J is isometric. Evaluation on C[0,1] has norm 1. Hilbert spaces and l^p for 1<p<infinity are reflexive; l^1 and c_0 are not.

## Source-Aligned Teaching Core

- Dual norm
- pairings
- Hilbert Riesz
- l^p/L^p duality
- bidual/reflexivity

## Worked Example

> [!example] Routine construction {#ex:05-duality-routine}
> **Problem.** Find the norm of delta_t on C[0,1].
>
> **Solution.** |f(t)|<=||f||_infty and f=1 gives equality, so the norm is 1.
>
> **Check.** The answer names the space, verifies the relevant hypothesis, and uses the chapter definition or theorem.

## Diagnostic Example

> [!example] Boundary check {#ex:05-duality-diagnostic}
> **Problem.** Give a near-miss for duality.
>
> **Solution.** A typical error is dropping a load-bearing hypothesis: completeness for Banach pillars, boundedness for operators, closedness for projection or graph arguments, compactness for spectral decomposition, or the correct weak versus weak-star test family.
>
> **Check.** The repaired statement identifies the exact missing hypothesis.

## Practice

- **routine.** Find the norm of delta_t on C[0,1].
  **Solution.** |f(t)|<=||f||_infty and f=1 gives equality, so the norm is 1.
- **conceptual.** State the definition and one theorem hypothesis that cannot be omitted.
  **Solution.** Use the definition block and theorem block above; the omitted hypothesis changes the conclusion or makes it false.
- **derivation.** Reproduce the proof sketch in three sentences.
  **Solution.** Identify the structural input, the main inequality/category/compactness step, and the final verification.
- **synthesis.** Connect this chapter to a later topic in the book.
  **Solution.** Use the dependency list: Dual norm feeds into bidual/reflexivity.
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
