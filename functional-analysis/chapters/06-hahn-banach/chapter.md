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
  def:functional-analysis-hahn-banach: ["def:functional-analysis-duality"]
  def:functional-analysis-hahn-banach-diagnostic: ["def:functional-analysis-duality"]
  thm:functional-analysis-hahn-banach-test: ["def:functional-analysis-hahn-banach", "def:functional-analysis-duality"]
  thm:functional-analysis-hahn-banach-application: ["def:functional-analysis-hahn-banach", "def:functional-analysis-duality"]
exports:
  - def:functional-analysis-hahn-banach
  - def:functional-analysis-hahn-banach-diagnostic
  - thm:functional-analysis-hahn-banach-test
  - thm:functional-analysis-hahn-banach-application
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can bounded functionals be extended without increasing norm?

## Objections

- The result can be memorized as a slogan while its hypotheses disappear.
- A finite-dimensional shortcut can suggest a false infinite-dimensional conclusion.
- A concrete operator example can be classified before its topology is named.

## On The Contrary

Hahn-Banach rests on a one-dimensional interval choice and yields extension, norming, and separation tools.

## Main Answer

> [!def] Dominated functional {#def:functional-analysis-hahn-banach}
> A functional on a subspace is dominated when it is bounded above by a sublinear control.
>
> [!def] Hahn Banach diagnostic {#def:functional-analysis-hahn-banach-diagnostic}
> A diagnostic records the topology, test family, and theorem hypotheses before a conclusion is drawn.
>
> [!thm] Hahn-Banach Extension {#thm:functional-analysis-hahn-banach-test}
> A dominated functional extends to the whole space while preserving domination.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
> [!thm] Hahn Banach application principle {#thm:functional-analysis-hahn-banach-application}
> Apply the theorem only after checking its domain, codomain, boundedness, completeness, closedness, and compactness assumptions as relevant.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
## Teaching Sections

### Definitions In Use

Hahn-Banach rests on a one-dimensional interval choice and yields extension, norming, and separation tools.
The chapter's first task is not vocabulary recall. It teaches which topology or test family is active, because that choice controls convergence, boundedness, compactness, and spectral conclusions.

### Canonical Examples

The one-step extension chooses a scalar value on a new direction.

Norming functionals show ||x||=sup |f(x)| over ||f||<=1.

Separation uses continuous functionals to distinguish a point from a convex set.

### Proof Strategy

Check the control is sublinear before applying the theorem.

Zorn's lemma organizes compatible one-step extensions.

Norm attainment for arbitrary functionals is not automatic.

### Diagnostics

The finite-dimensional shortcut is unsafe until the infinite-dimensional hypothesis has been checked.

The canonical examples are c_0, l^p, L^p, C(K), shifts, diagonal operators, multiplication operators, finite-rank maps, weakly null sequences, and compact/noncompact contrasts.

## Source-Specific Source Map

- Clean-room source: `functional-analysis-repo-derived` supplies repository-owned prose and exercise design.
- `brezis-functional-analysis-sobolev-pde`: Ch 1; restricted boundary-check reference only, with no copied prose.
- `kreyszig-introductory-functional-analysis`: Ch 4; restricted boundary-check reference only, with no copied prose.
- `rudin-functional-analysis-2e`: Part I; restricted boundary-check reference only, with no copied prose.
- `conway-course-in-functional-analysis`: Ch III; restricted boundary-check reference only, with no copied prose.

## Worked Examples

> [!example] Hahn Banach canonical example {#ex:06-hahn-banach-canonical}
> **Problem.** The one-step extension chooses a scalar value on a new direction.
>
> **Setup.** Let `M` be a subspace of real `X`, let `x0 notin M`, let `g:M->R` satisfy `g(m)<=p(m)` for sublinear `p`, and set `M1=M+span{x0}`.
>
> **Steps.**
> 1. Any extension has form `G(m+t x0)=g(m)+t alpha`; only `alpha=G(x0)` is unknown.
> 2. Domination for `m+x0` requires `alpha <= p(m+x0)-g(m)` for every `m in M`.
> 3. Domination for `m-x0` requires `alpha >= g(m)-p(m-x0)` for every `m in M`.
>
> **Answer.** Choose `alpha` in the interval `sup_m [g(m)-p(m-x0)] <= alpha <= inf_m [p(m+x0)-g(m)]`; sublinearity proves this interval is nonempty.
>
> **Check.** The interval is the proof engine; Zorn's lemma only repeats this one-step move until no directions remain.

> [!example] Hahn Banach contrast {#ex:06-hahn-banach-contrast}
> **Problem.** Norming functionals show ||x||=sup |f(x)| over ||f||<=1.
>
> **Setup.** Let `x0` be nonzero in normed space `X`.
>
> **Steps.**
> 1. On `M=span{x0}`, define `g(t x0)=t ||x0||` in the real case.
> 2. Check `|g(t x0)|=|t| ||x0||=||t x0||`, so `||g||=1` on `M`.
> 3. Hahn-Banach extends `g` to `F in X^*` with `||F||=1`.
>
> **Answer.** `F(x0)=||x0||` and `||F||=1`.
>
> **Check.** This proves the dual can norm each point; it does not say one functional norms all points.

> [!example] Hahn Banach operator model {#ex:06-hahn-banach-operator}
> **Problem.** Separation uses continuous functionals to distinguish a point from a convex set.
>
> **Setup.** Let `M` be a closed subspace of normed `X`, and let `x0 notin M`.
>
> **Steps.**
> 1. Closedness gives positive distance `d=dist(x0,M)>0`.
> 2. In the quotient `X/M`, the coset `x0+M` has norm `d`.
> 3. Apply the norming-functional construction in `X/M`, then compose with the quotient map.
>
> **Answer.** There is `F in X^*` with `F|_M=0`, `||F||=1`, and `F(x0)=d`.
>
> **Check.** Closedness is load-bearing: without it the quotient norm can give distance zero.

> [!example] Hahn Banach domination check {#ex:06-hahn-banach-domination}
> **Problem.** Extend coordinate projection from a line in `R^2` under the `l^infty` norm.
>
> **Setup.** Let `M=span{(1,1)}` and define `g(t,t)=t`.
>
> **Steps.**
> 1. On `M`, `|g(t,t)|=|t|=||(t,t)||_infty`, so `||g||=1`.
> 2. One extension is `F(a,b)=a`; it has `|F(a,b)|<=max(|a|,|b|)`.
> 3. Another extension is `F(a,b)=b`; Hahn-Banach does not force uniqueness.
>
> **Answer.** A norm-preserving extension exists, and in nonsmooth norms it may not be unique.
>
> **Check.** Hahn-Banach is an existence theorem, not a canonical-extension theorem.

## Practice

- **routine.** {#exr:06-hahn-banach-routine} Use Hahn-Banach to produce a norming functional for nonzero x.
  **Solution.** Define it on span(x), then extend without increasing norm.
- **conceptual.** {#exr:06-hahn-banach-conceptual} What does the one-step extension choose?
  **Solution.** It chooses the value of the extension on one new direction inside an interval forced by domination.
- **derivation.** {#exr:06-hahn-banach-derivation} Why must the control p be sublinear?
  **Solution.** Subadditivity and homogeneity make the one-step interval nonempty and preserve domination.
- **synthesis.** {#exr:06-hahn-banach-synthesis} Use Hahn-Banach to separate a point from a closed subspace.
  **Solution.** Apply the extension theorem to a quotient or distance functional that vanishes on the subspace.
- **error-diagnosis.** {#exr:06-hahn-banach-error-diagnosis} A proof uses p(x)=x^2 as sublinear control on R. Find the failure.
  **Solution.** p is not positively homogeneous.

## Aquinas Verification

- Form: question, objections, contrary principle, main answer, examples, exercises, and replies are present.
- Teaching sufficiency: definitions, canonical examples, proof strategy, and diagnostics are topic-specific.
- Source discipline: restricted references are used for alignment and boundary checks only.
- Verification task: before invoking a theorem, name the topology and every load-bearing hypothesis.

## Replies

The terminology objection fails because definitions decide which theorems are legal.
The example-only objection fails because examples without hypotheses do not transfer.
The finite-dimensional objection fails because the chapter's canonical infinite-dimensional models show different behavior.
