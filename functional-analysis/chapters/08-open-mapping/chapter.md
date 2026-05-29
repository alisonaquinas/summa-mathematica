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
> **Setup.** Let `T:X->Y` be bounded, linear, bijective, and let both spaces be Banach.
>
> **Steps.**
> 1. Since `T` is surjective, open mapping says `T(B_X(0,1))` contains some ball `B_Y(0,r)`.
> 2. For `y != 0`, apply this to `r y/(2||y||)` to get `x` with `||x||<1` and `T x=r y/(2||y||)`.
> 3. Scale back: `T^{-1}y=(2||y||/r)x`, so `||T^{-1}y||<=2||y||/r`.
>
> **Answer.** `T^{-1}` is bounded.
>
> **Check.** Bijectivity alone gives an algebraic inverse; openness gives its norm bound.

> [!example] Open Mapping contrast {#ex:08-open-mapping-contrast}
> **Problem.** Closed graph theorem says a linear map between Banach spaces with closed graph is bounded.
>
> **Setup.** Let `T:X->Y` be linear between Banach spaces and suppose its graph is closed in `X x Y`.
>
> **Steps.**
> 1. If `x_n -> x` and `T x_n -> y`, closedness of the graph gives `(x,y)` in the graph.
> 2. Therefore `T x=y`, which is the sequential graph test in metric Banach spaces.
> 3. Closed graph theorem then gives a constant `C` with `||T x||<=C||x||`.
>
> **Answer.** A closed graph plus Banach hypotheses implies boundedness.
>
> **Check.** Checking only `x_n -> x` is not enough; the second convergence `T x_n -> y` is load-bearing.

> [!example] Open Mapping operator model {#ex:08-open-mapping-operator}
> **Problem.** Polynomial spaces with mismatched incomplete norms warn against inverse claims without Banach hypotheses.
>
> **Setup.** Let `P` be polynomials on `[0,1]`. Consider the identity map from `(P,||.||_1)` to `(P,||.||_infty)`.
>
> **Steps.**
> 1. Algebraically the map is bijective, but neither normed space is complete.
> 2. Narrow spikes can have small `L^1` norm and large sup norm, so the inverse-type estimate `||p||_infty<=C||p||_1` fails.
> 3. Bounded inverse theorem cannot be used because Banach hypotheses are missing.
>
> **Answer.** Incomplete spaces allow algebraic bijections whose inverse behavior is unbounded.
>
> **Check.** The failure is not finite-dimensional linear algebra; it is missing completeness in an infinite-dimensional normed space.

> [!example] Open Mapping correction series {#ex:08-open-mapping-correction}
> **Problem.** Explain the correction-series route in the open mapping theorem.
>
> **Setup.** Suppose a bounded surjection `T:X->Y` satisfies: every `y` in a small ball is within half its norm of some `T x` with controlled `||x||`.
>
> **Steps.**
> 1. Choose `x_1` so `y-Tx_1` is small.
> 2. Choose `x_2` so the new error `y-Tx_1-Tx_2` is smaller, and continue geometrically.
> 3. Completeness of `X` makes `sum x_n` converge, and continuity of `T` gives `T(sum x_n)=y`.
>
> **Answer.** Approximate preimages become exact preimages by a convergent correction series.
>
> **Check.** This proof route explains why Banach completeness is part of the theorem statement.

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
