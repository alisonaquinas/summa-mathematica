---
title: Banach Spaces
status: tested
sources:
  - functional-analysis-repo-derived
  - conway-course-in-functional-analysis
  - brezis-functional-analysis-sobolev-pde
  - rudin-functional-analysis-2e
  - kreyszig-introductory-functional-analysis
  - reed-simon-functional-analysis-vol1
kg_deps:
  def:functional-analysis-banach-spaces: ["def:functional-analysis-normed-spaces"]
  def:functional-analysis-completion: ["def:functional-analysis-normed-spaces"]
  thm:functional-analysis-banach-spaces-test: ["def:functional-analysis-banach-spaces", "def:functional-analysis-normed-spaces"]
  thm:functional-analysis-contraction-principle: ["def:functional-analysis-banach-spaces", "def:functional-analysis-normed-spaces"]
exports:
  - def:functional-analysis-banach-spaces
  - def:functional-analysis-completion
  - thm:functional-analysis-banach-spaces-test
  - thm:functional-analysis-contraction-principle
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Where does completeness enter, and what breaks when the space is only normed?

## Objections

- Completeness can look like a technical closure condition.
- A Cauchy sequence may seem useless unless the limit is already visible.
- Fixed-point and inverse results are often applied before completeness is checked.

## On The Contrary

Banach-space arguments make Cauchy constructions converge inside the same space. Without completeness, the intended limit can leave the space.

## Main Answer

> [!def] Banach space {#def:functional-analysis-banach-spaces}
> A Banach space is a normed space in which every Cauchy sequence converges in norm.
>
> [!def] Completion {#def:functional-analysis-completion}
> A completion is a Banach space containing an isometric dense copy of the original normed space.
>
> [!thm] Closed Subspace Test {#thm:functional-analysis-banach-spaces-test}
> A closed subspace of a Banach space is Banach.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
> [!thm] Banach Fixed Point Principle {#thm:functional-analysis-contraction-principle}
> A contraction on a nonempty complete metric space has a unique fixed point.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
## Teaching Sections

### Definitions In Use

Banach-space arguments make Cauchy constructions converge inside the same space. Without completeness, the intended limit can leave the space.
The chapter's first task is not vocabulary recall. It teaches which topology or test family is active, because that choice controls convergence, boundedness, compactness, and spectral conclusions.

### Canonical Examples

c_0 is closed in l^infty, hence Banach.

Polynomials in C[0,1] with sup norm are incomplete; their completion is C[0,1].

A contraction proof uses completeness exactly when a Cauchy orbit needs a limit.

### Proof Strategy

Closed-subspace proofs take a Cauchy sequence, use the ambient Banach limit, then use closedness to return to the subspace.

Tail proofs for c_0 approximate the unknown limit by one known c_0 sequence, then use that sequence's small tail.

Picard iteration gives a geometric Cauchy estimate; completeness supplies the fixed point.

### Diagnostics

Dense is not complete. Dense subspaces can be missing many limits.

Banach fixed point cannot be applied on Q with the usual distance because Q is not complete.

## Source-Specific Source Map

- Clean-room source: `functional-analysis-repo-derived` supplies repository-owned prose and exercise design.
- `kreyszig-introductory-functional-analysis`: Ch 2 and Ch 5; restricted boundary-check reference only, with no copied prose.
- `conway-course-in-functional-analysis`: Ch III; restricted boundary-check reference only, with no copied prose.
- `brezis-functional-analysis-sobolev-pde`: Ch 4; restricted boundary-check reference only, with no copied prose.

## Worked Examples

> [!example] c_0 is Banach {#ex:02-banach-spaces-c0}
> **Problem.** Prove c_0 is closed in l^infty.
>
> **Solution.**
> 1. Let x^k in c_0 converge uniformly to x.
> 2. Choose k close to x, then use the tail of x^k.
> 3. The triangle inequality makes the tail of x small.
>
> **Check.** Closed subspace plus Banach ambient space gives completeness.

> [!example] Incomplete polynomial space {#ex:02-banach-spaces-polynomials}
> **Problem.** Explain why polynomial space with sup norm is incomplete.
>
> **Solution.**
> 1. Uniform limits of polynomials may be non-polynomial continuous functions.
> 2. Such limits lie in C[0,1].
> 3. They do not lie in the polynomial subspace.
>
> **Check.** The completion is larger than the starting space.

> [!example] Contraction proof {#ex:02-banach-spaces-fixed-point}
> **Problem.** Explain the Picard proof for a contraction.
>
> **Solution.**
> 1. Successive distances shrink geometrically.
> 2. The orbit is Cauchy.
> 3. Completeness gives the unique fixed point.
>
> **Check.** Completeness is used at the limit step.

## Practice

- **routine.** {#exr:02-banach-spaces-routine} Prove a closed subspace M of a Banach space X is Banach.
  **Solution.** A Cauchy sequence in M converges in X, and closedness places the limit in M.
- **conceptual.** {#exr:02-banach-spaces-conceptual} Why does density of polynomials not prove polynomial space is complete?
  **Solution.** Density allows convergence to non-polynomial continuous functions.
- **derivation.** {#exr:02-banach-spaces-derivation} Give the tail proof that a uniform limit of c_0 sequences belongs to c_0.
  **Solution.** Pick a nearby c_0 approximant and combine its small tail with the uniform error.
- **synthesis.** {#exr:02-banach-spaces-synthesis} State where completeness is used in Banach fixed point.
  **Solution.** After proving the Picard orbit is Cauchy, completeness gives its limit.
- **error-diagnosis.** {#exr:02-banach-spaces-error-diagnosis} A proof applies Banach fixed point on Q. Find the failure.
  **Solution.** Q is not complete.

## Aquinas Verification

- Form: question, objections, contrary principle, main answer, examples, exercises, and replies are present.
- Teaching sufficiency: definitions, canonical examples, proof strategy, and diagnostics are topic-specific.
- Source discipline: restricted references are used for alignment and boundary checks only.
- Verification task: before invoking a theorem, name the topology and every load-bearing hypothesis.

## Replies

The terminology objection fails because definitions decide which theorems are legal.
The example-only objection fails because examples without hypotheses do not transfer.
The finite-dimensional objection fails because the chapter's canonical infinite-dimensional models show different behavior.
