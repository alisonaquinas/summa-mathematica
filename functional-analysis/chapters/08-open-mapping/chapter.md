---
title: Open Mapping
status: tested
sources:
  - functional-analysis-repo-derived
  - conway-course-in-functional-analysis
  - brezis-functional-analysis-sobolev-pde
  - rudin-functional-analysis-2e
  - kreyszig-introductory-functional-analysis
  - reed-simon-functional-analysis-vol1
kg_deps:
  def:functional-analysis-open-mapping: []
  thm:functional-analysis-open-mapping-test:
    - def:functional-analysis-open-mapping
exports:
  - def:functional-analysis-open-mapping
  - thm:functional-analysis-open-mapping-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does open mapping teach functional analysis rather than a generic procedure list?

## Objections

One objection says the topic is only terminology. Another says examples are enough without hypotheses. A third treats infinite-dimensional cases as if finite-dimensional linear algebra already explains them.

## On The Contrary

The core theorems of functional analysis work only when the norm, topology, linearity, completeness, and boundedness assumptions are explicit.

## Main Answer

> [!def] Functional Analysis Open Mapping {#def:functional-analysis-open-mapping}
> A map is open if it sends open sets to open sets; for linear maps it suffices that T(B_X) contain a ball around 0.

> [!thm] Functional Analysis Open Mapping Test {#thm:functional-analysis-open-mapping-test}
> A surjective bounded linear map between Banach spaces is open. A bounded bijection has bounded inverse. A linear map between Banach spaces is bounded iff its graph is closed.
> [!proof]
> Baire gives a ball in the closure of T(B_X); a correction series gives actual preimages. Bounded inverse is the bijective case. Closed graph follows by applying bounded inverse to the graph projection. Surjectivity and Banach hypotheses are essential.

## Source-Aligned Teaching Core

- Open mapping
- bounded inverse
- closed graph
- quotients/equivalent norms
- failure cases

## Worked Example

> [!example] Routine construction {#ex:08-open-mapping-routine}
> **Problem.** Which theorem proves a closed everywhere-defined linear map between Banach spaces is bounded?
>
> **Solution.** The closed graph theorem.
>
> **Check.** The answer names the space, verifies the relevant hypothesis, and uses the chapter definition or theorem.

## Diagnostic Example

> [!example] Boundary check {#ex:08-open-mapping-diagnostic}
> **Problem.** Give a near-miss for open mapping.
>
> **Solution.** A typical error is dropping a load-bearing hypothesis: completeness for Banach pillars, boundedness for operators, closedness for projection or graph arguments, compactness for spectral decomposition, or the correct weak versus weak-star test family.
>
> **Check.** The repaired statement identifies the exact missing hypothesis.

## Practice

- **routine.** Which theorem proves a closed everywhere-defined linear map between Banach spaces is bounded?
  **Solution.** The closed graph theorem.
- **conceptual.** State the definition and one theorem hypothesis that cannot be omitted.
  **Solution.** Use the definition block and theorem block above; the omitted hypothesis changes the conclusion or makes it false.
- **derivation.** Reproduce the proof sketch in three sentences.
  **Solution.** Identify the structural input, the main inequality/category/compactness step, and the final verification.
- **synthesis.** Connect this chapter to a later topic in the book.
  **Solution.** Use the dependency list: Open mapping feeds into failure cases.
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
