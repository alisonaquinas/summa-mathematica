---
title: Bounded Linear Operators
status: tested
sources:
  - functional-analysis-repo-derived
  - conway-course-in-functional-analysis
  - brezis-functional-analysis-sobolev-pde
  - rudin-functional-analysis-2e
  - kreyszig-introductory-functional-analysis
  - reed-simon-functional-analysis-vol1
kg_deps:
  def:functional-analysis-bounded-linear-operators: []
  thm:functional-analysis-bounded-linear-operators-test:
    - def:functional-analysis-bounded-linear-operators
exports:
  - def:functional-analysis-bounded-linear-operators
  - thm:functional-analysis-bounded-linear-operators-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does bounded linear operators teach functional analysis rather than a generic procedure list?

## Objections

One objection says the topic is only terminology. Another says examples are enough without hypotheses. A third treats infinite-dimensional cases as if finite-dimensional linear algebra already explains them.

## On The Contrary

The core theorems of functional analysis work only when the norm, topology, linearity, completeness, and boundedness assumptions are explicit.

## Main Answer

> [!def] Functional Analysis Bounded Linear Operators {#def:functional-analysis-bounded-linear-operators}
> A linear T:X -> Y is bounded if ||Tx|| <= C||x||. Its norm is sup{||Tx||:||x||<=1}.

> [!thm] Functional Analysis Bounded Linear Operators Test {#thm:functional-analysis-bounded-linear-operators-test}
> For linear maps, boundedness, continuity at 0, and continuity everywhere are equivalent. B(X,Y) is Banach when Y is Banach.
> [!proof]
> A bound gives Lipschitz continuity. Continuity at 0 plus scaling gives a global bound. Shifts, multiplication operators, finite-rank maps, and integral operators are core examples. Differentiation on polynomials with sup norm is linear but unbounded.

## Source-Aligned Teaching Core

- Operator norm
- bounded iff continuous
- B(X,Y)
- examples
- unbounded/domain-sensitive maps

## Worked Example

> [!example] Routine construction {#ex:04-bounded-linear-operators-routine}
> **Problem.** Compute ||T|| for T(a,b)=a-b from (R^2,||.||_1) to R.
>
> **Solution.** |a-b|<=|a|+|b| and equality at (1,0), so ||T||=1.
>
> **Check.** The answer names the space, verifies the relevant hypothesis, and uses the chapter definition or theorem.

## Diagnostic Example

> [!example] Boundary check {#ex:04-bounded-linear-operators-diagnostic}
> **Problem.** Give a near-miss for bounded linear operators.
>
> **Solution.** A typical error is dropping a load-bearing hypothesis: completeness for Banach pillars, boundedness for operators, closedness for projection or graph arguments, compactness for spectral decomposition, or the correct weak versus weak-star test family.
>
> **Check.** The repaired statement identifies the exact missing hypothesis.

## Practice

- **routine.** Compute ||T|| for T(a,b)=a-b from (R^2,||.||_1) to R.
  **Solution.** |a-b|<=|a|+|b| and equality at (1,0), so ||T||=1.
- **conceptual.** State the definition and one theorem hypothesis that cannot be omitted.
  **Solution.** Use the definition block and theorem block above; the omitted hypothesis changes the conclusion or makes it false.
- **derivation.** Reproduce the proof sketch in three sentences.
  **Solution.** Identify the structural input, the main inequality/category/compactness step, and the final verification.
- **synthesis.** Connect this chapter to a later topic in the book.
  **Solution.** Use the dependency list: Operator norm feeds into unbounded/domain-sensitive maps.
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
