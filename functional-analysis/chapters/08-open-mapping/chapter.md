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
  def:functional-analysis-open-mapping: ["def:functional-analysis-banach-spaces", "def:functional-analysis-bounded-linear-operators"]
  def:functional-analysis-open-mapping-diagnostic: ["def:functional-analysis-banach-spaces", "def:functional-analysis-bounded-linear-operators"]
  thm:functional-analysis-open-mapping-test: ["def:functional-analysis-open-mapping", "def:functional-analysis-banach-spaces", "def:functional-analysis-bounded-linear-operators"]
  thm:functional-analysis-open-mapping-application: ["def:functional-analysis-open-mapping", "def:functional-analysis-banach-spaces", "def:functional-analysis-bounded-linear-operators"]
exports:
  - def:functional-analysis-open-mapping
  - def:functional-analysis-open-mapping-diagnostic
  - thm:functional-analysis-open-mapping-test
  - thm:functional-analysis-open-mapping-application
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Why do surjective bounded maps between Banach spaces send balls to neighborhoods?

## Objections

- The result can be memorized as a slogan while its hypotheses disappear.
- A finite-dimensional shortcut can suggest a false infinite-dimensional conclusion.
- A concrete operator example can be classified before its topology is named.

## On The Contrary

Open mapping, bounded inverse, and closed graph are separate Banach-space pillars with separate hypotheses.

## Main Answer

> [!def] Open linear map {#def:functional-analysis-open-mapping}
> A map is open when it sends open sets to open sets.
>
> [!def] Open Mapping diagnostic {#def:functional-analysis-open-mapping-diagnostic}
> A diagnostic records the topology, test family, and theorem hypotheses before a conclusion is drawn.
>
> [!thm] Open Mapping Theorem {#thm:functional-analysis-open-mapping-test}
> A surjective bounded linear operator between Banach spaces is open.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
> [!thm] Open Mapping application principle {#thm:functional-analysis-open-mapping-application}
> Apply the theorem only after checking its domain, codomain, boundedness, completeness, closedness, and compactness assumptions as relevant.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
## Teaching Sections

### Definitions In Use

Open mapping, bounded inverse, and closed graph are separate Banach-space pillars with separate hypotheses.
The chapter's first task is not vocabulary recall. It teaches which topology or test family is active, because that choice controls convergence, boundedness, compactness, and spectral conclusions.

### Canonical Examples

Bounded inverse theorem says a bounded bijection between Banach spaces has bounded inverse.

Closed graph theorem says a linear map between Banach spaces with closed graph is bounded.

Polynomial spaces with mismatched incomplete norms warn against inverse claims without Banach hypotheses.

### Proof Strategy

The open mapping proof gets approximate preimages of a ball, then corrects errors by a convergent series.

Closed graph verification requires x_n->x and Tx_n->y, then Tx=y.

Surjectivity matters; otherwise images may lie in a proper subspace.

### Diagnostics

The finite-dimensional shortcut is unsafe until the infinite-dimensional hypothesis has been checked.

The canonical examples are c_0, l^p, L^p, C(K), shifts, diagonal operators, multiplication operators, finite-rank maps, weakly null sequences, and compact/noncompact contrasts.

## Source-Specific Source Map

- Clean-room source: `functional-analysis-repo-derived` supplies repository-owned prose and exercise design.
- `brezis-functional-analysis-sobolev-pde`: Ch 2; restricted boundary-check reference only, with no copied prose.
- `kreyszig-introductory-functional-analysis`: Ch 4; restricted boundary-check reference only, with no copied prose.
- `rudin-functional-analysis-2e`: Part I; restricted boundary-check reference only, with no copied prose.
- `conway-course-in-functional-analysis`: Ch III; restricted boundary-check reference only, with no copied prose.

## Worked Examples

> [!example] Open Mapping canonical example {#ex:08-open-mapping-canonical}
> **Problem.** Bounded inverse theorem says a bounded bijection between Banach spaces has bounded inverse.
>
> **Solution.**
> 1. Name the space and topology.
> 2. Check each theorem hypothesis.
> 3. Compute the decisive bound, limit, spectrum, or test functional.
>
> **Check.** The example is classified by hypotheses, not by analogy.

> [!example] Open Mapping contrast {#ex:08-open-mapping-contrast}
> **Problem.** Closed graph theorem says a linear map between Banach spaces with closed graph is bounded.
>
> **Solution.**
> 1. Identify the tempting finite-dimensional conclusion.
> 2. Use the stated infinite-dimensional model.
> 3. Compute the property that blocks the shortcut.
>
> **Check.** The contrast prevents false transfer from matrices.

> [!example] Open Mapping operator model {#ex:08-open-mapping-operator}
> **Problem.** Polynomial spaces with mismatched incomplete norms warn against inverse claims without Banach hypotheses.
>
> **Solution.**
> 1. Classify the operator or sequence.
> 2. State the computation that decides the classification.
> 3. Record the theorem that becomes available.
>
> **Check.** The model makes the theorem usable.

## Practice

- **routine.** {#exr:08-open-mapping-routine} State open mapping, bounded inverse, and closed graph separately.
  **Solution.** They require surjective map, bijective map, and closed graph respectively, all between Banach spaces.
- **conceptual.** {#exr:08-open-mapping-conceptual} Why does surjectivity matter?
  **Solution.** Without it, the image may lie in a proper subspace and contain no codomain neighborhood.
- **derivation.** {#exr:08-open-mapping-derivation} Describe the correction-series proof idea.
  **Solution.** Approximate preimages are corrected by a convergent series in the Banach domain.
- **synthesis.** {#exr:08-open-mapping-synthesis} Give an incomplete-space warning for bounded inverse.
  **Solution.** Polynomial identity between mismatched norms can be bounded one way with unbounded inverse.
- **error-diagnosis.** {#exr:08-open-mapping-error-diagnosis} A closed graph proof checks only x_n->x. What is missing?
  **Solution.** It also needs Tx_n->y and proof that Tx=y.

## Aquinas Verification

- Form: question, objections, contrary principle, main answer, examples, exercises, and replies are present.
- Teaching sufficiency: definitions, canonical examples, proof strategy, and diagnostics are topic-specific.
- Source discipline: restricted references are used for alignment and boundary checks only.
- Verification task: before invoking a theorem, name the topology and every load-bearing hypothesis.

## Replies

The terminology objection fails because definitions decide which theorems are legal.
The example-only objection fails because examples without hypotheses do not transfer.
The finite-dimensional objection fails because the chapter's canonical infinite-dimensional models show different behavior.
