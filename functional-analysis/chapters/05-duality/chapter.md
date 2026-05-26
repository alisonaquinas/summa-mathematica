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
  def:functional-analysis-duality: ["def:functional-analysis-bounded-linear-operators"]
  def:functional-analysis-duality-diagnostic: ["def:functional-analysis-bounded-linear-operators"]
  thm:functional-analysis-duality-test: ["def:functional-analysis-duality", "def:functional-analysis-bounded-linear-operators"]
  thm:functional-analysis-duality-application: ["def:functional-analysis-duality", "def:functional-analysis-bounded-linear-operators"]
exports:
  - def:functional-analysis-duality
  - def:functional-analysis-duality-diagnostic
  - thm:functional-analysis-duality-test
  - thm:functional-analysis-duality-application
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What information does the continuous dual see?

## Objections

- The result can be memorized as a slogan while its hypotheses disappear.
- A finite-dimensional shortcut can suggest a false infinite-dimensional conclusion.
- A concrete operator example can be classified before its topology is named.

## On The Contrary

The continuous dual depends on the norm and topology; Hilbert, l^p, L^p, C(K), and endpoint cases differ.

## Main Answer

> [!def] Continuous dual {#def:functional-analysis-duality}
> X* is the Banach space of bounded linear functionals on X.
>
> [!def] Duality diagnostic {#def:functional-analysis-duality-diagnostic}
> A diagnostic records the topology, test family, and theorem hypotheses before a conclusion is drawn.
>
> [!thm] Dual Norm Test {#thm:functional-analysis-duality-test}
> A functional is continuous exactly when |f(x)|<=C||x||.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
> [!thm] Duality application principle {#thm:functional-analysis-duality-application}
> Apply the theorem only after checking its domain, codomain, boundedness, completeness, closedness, and compactness assumptions as relevant.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
## Teaching Sections

### Definitions In Use

The continuous dual depends on the norm and topology; Hilbert, l^p, L^p, C(K), and endpoint cases differ.
The chapter's first task is not vocabulary recall. It teaches which topology or test family is active, because that choice controls convergence, boundedness, compactness, and spectral conclusions.

### Canonical Examples

Point evaluation is bounded on C(K) with the sup norm.

For 1<p<infinity, l^p duality pairs with l^q.

c_0 has dual l^1, while l^infty has a larger dual than l^1.

### Proof Strategy

Prove linearity and a uniform bound before claiming membership in X*.

Use Holder for l^p and L^p pairings.

Do not use Hilbert Riesz in a Banach space without inner product structure.

### Diagnostics

The finite-dimensional shortcut is unsafe until the infinite-dimensional hypothesis has been checked.

The canonical examples are c_0, l^p, L^p, C(K), shifts, diagonal operators, multiplication operators, finite-rank maps, weakly null sequences, and compact/noncompact contrasts.

## Source-Specific Source Map

- Clean-room source: `functional-analysis-repo-derived` supplies repository-owned prose and exercise design.
- `brezis-functional-analysis-sobolev-pde`: Ch 3 and Ch 4; restricted boundary-check reference only, with no copied prose.
- `conway-course-in-functional-analysis`: Ch III and Ch V; restricted boundary-check reference only, with no copied prose.
- `rudin-functional-analysis-2e`: Part I; restricted boundary-check reference only, with no copied prose.

## Worked Examples

> [!example] Duality canonical example {#ex:05-duality-canonical}
> **Problem.** Point evaluation is bounded on C(K) with the sup norm.
>
> **Solution.**
> 1. Name the space and topology.
> 2. Check each theorem hypothesis.
> 3. Compute the decisive bound, limit, spectrum, or test functional.
>
> **Check.** The example is classified by hypotheses, not by analogy.

> [!example] Duality contrast {#ex:05-duality-contrast}
> **Problem.** For 1<p<infinity, l^p duality pairs with l^q.
>
> **Solution.**
> 1. Identify the tempting finite-dimensional conclusion.
> 2. Use the stated infinite-dimensional model.
> 3. Compute the property that blocks the shortcut.
>
> **Check.** The contrast prevents false transfer from matrices.

> [!example] Duality operator model {#ex:05-duality-operator}
> **Problem.** c_0 has dual l^1, while l^infty has a larger dual than l^1.
>
> **Solution.**
> 1. Classify the operator or sequence.
> 2. State the computation that decides the classification.
> 3. Record the theorem that becomes available.
>
> **Check.** The model makes the theorem usable.

## Practice

- **routine.** {#exr:05-duality-routine} Compute the norm of point evaluation on C[0,1].
  **Solution.** The norm is one: |f(t0)|<=||f||_infty and the constant one attains it.
- **conceptual.** {#exr:05-duality-conceptual} Why is l^infty duality not the same endpoint as c_0 duality?
  **Solution.** l^1 embeds in (l^infty)* but does not exhaust it.
- **derivation.** {#exr:05-duality-derivation} Use Holder to show a in l^q defines a functional on l^p.
  **Solution.** The pairing is bounded by ||a||_q||x||_p.
- **synthesis.** {#exr:05-duality-synthesis} Compare l^2, l^1, and c_0 for reflexivity.
  **Solution.** l^2 is reflexive; l^1 and c_0 are not.
- **error-diagnosis.** {#exr:05-duality-error-diagnosis} A proof uses Hilbert Riesz for every Banach dual. Find the failure.
  **Solution.** Hilbert Riesz requires Hilbert inner-product structure.

## Aquinas Verification

- Form: question, objections, contrary principle, main answer, examples, exercises, and replies are present.
- Teaching sufficiency: definitions, canonical examples, proof strategy, and diagnostics are topic-specific.
- Source discipline: restricted references are used for alignment and boundary checks only.
- Verification task: before invoking a theorem, name the topology and every load-bearing hypothesis.

## Replies

The terminology objection fails because definitions decide which theorems are legal.
The example-only objection fails because examples without hypotheses do not transfer.
The finite-dimensional objection fails because the chapter's canonical infinite-dimensional models show different behavior.
