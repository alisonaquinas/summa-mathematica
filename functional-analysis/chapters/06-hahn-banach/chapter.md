---
title: Hahn Banach
status: tested
sources:
  - functional-analysis-repo-derived
  - conway-course-in-functional-analysis
  - brezis-functional-analysis-sobolev-pde
  - rudin-functional-analysis-2e
  - kreyszig-introductory-functional-analysis
  - reed-simon-functional-analysis-vol1
kg_deps:
  def:functional-analysis-hahn-banach: []
  thm:functional-analysis-hahn-banach-test:
    - def:functional-analysis-hahn-banach
exports:
  - def:functional-analysis-hahn-banach
  - thm:functional-analysis-hahn-banach-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does hahn banach teach functional analysis rather than a generic procedure list?

## Objections

One objection says the topic is only terminology. Another says examples are enough without hypotheses. A third treats infinite-dimensional cases as if finite-dimensional linear algebra already explains them.

## On The Contrary

The core theorems of functional analysis work only when the norm, topology, linearity, completeness, and boundedness assumptions are explicit.

## Main Answer

> [!def] Functional Analysis Hahn Banach {#def:functional-analysis-hahn-banach}
> Hahn-Banach is the extension principle for linear functionals dominated by a sublinear function; in normed spaces it gives norm-preserving extension from a subspace.

> [!thm] Functional Analysis Hahn Banach Test {#thm:functional-analysis-hahn-banach-test}
> If f<=p on a subspace M and p is sublinear on X, f extends to F<=p on X. In normed spaces every f in M* extends with the same norm.
> [!proof]
> The one-step extension chooses a new value in an interval forced by domination; sublinearity makes it nonempty, and Zorn extends fully. It separates points and supports closed convex sets, but it does not imply every functional attains its norm.

## Source-Aligned Teaching Core

- Dominated extension
- norm-preserving extension
- Zorn proof sketch
- separation
- valid applications

## Worked Example

> [!example] Routine construction {#ex:06-hahn-banach-routine}
> **Problem.** Extend f(a,0)=2a from span{(1,0)} in R^2 with sup norm.
>
> **Solution.** F(a,b)=2a extends f and has norm 2.
>
> **Check.** The answer names the space, verifies the relevant hypothesis, and uses the chapter definition or theorem.

## Diagnostic Example

> [!example] Boundary check {#ex:06-hahn-banach-diagnostic}
> **Problem.** Give a near-miss for hahn banach.
>
> **Solution.** A typical error is dropping a load-bearing hypothesis: completeness for Banach pillars, boundedness for operators, closedness for projection or graph arguments, compactness for spectral decomposition, or the correct weak versus weak-star test family.
>
> **Check.** The repaired statement identifies the exact missing hypothesis.

## Practice

- **routine.** Extend f(a,0)=2a from span{(1,0)} in R^2 with sup norm.
  **Solution.** F(a,b)=2a extends f and has norm 2.
- **conceptual.** State the definition and one theorem hypothesis that cannot be omitted.
  **Solution.** Use the definition block and theorem block above; the omitted hypothesis changes the conclusion or makes it false.
- **derivation.** Reproduce the proof sketch in three sentences.
  **Solution.** Identify the structural input, the main inequality/category/compactness step, and the final verification.
- **synthesis.** Connect this chapter to a later topic in the book.
  **Solution.** Use the dependency list: Dominated extension feeds into valid applications.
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
