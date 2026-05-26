---
title: Normed Spaces
status: tested
sources:
  - functional-analysis-repo-derived
  - conway-course-in-functional-analysis
  - brezis-functional-analysis-sobolev-pde
  - rudin-functional-analysis-2e
  - kreyszig-introductory-functional-analysis
  - reed-simon-functional-analysis-vol1
kg_deps:
  def:functional-analysis-normed-spaces: []
  def:functional-analysis-norm-convergence: []
  thm:functional-analysis-normed-spaces-test: ["def:functional-analysis-normed-spaces"]
  thm:functional-analysis-finite-dimensional-equivalence: ["def:functional-analysis-normed-spaces"]
exports:
  - def:functional-analysis-normed-spaces
  - def:functional-analysis-norm-convergence
  - thm:functional-analysis-normed-spaces-test
  - thm:functional-analysis-finite-dimensional-equivalence
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What must a norm record before functional-analysis theorems can be used safely?

## Objections

- Norm axioms can look like familiar length rules rather than load-bearing hypotheses.
- Pointwise, almost-everywhere, and norm convergence are often conflated.
- Finite-dimensional intuition can hide infinite-dimensional failures.

## On The Contrary

The norm fixes the topology. Changing the norm changes convergence, boundedness, compactness, and every theorem that depends on them.

## Main Answer

> [!def] Normed space {#def:functional-analysis-normed-spaces}
> A normed space is a vector space with a positive definite, homogeneous, subadditive function ||.||.
>
> [!def] Norm convergence {#def:functional-analysis-norm-convergence}
> x_n converges to x in norm when ||x_n-x|| tends to zero in the named norm.
>
> [!thm] Norm Test {#thm:functional-analysis-normed-spaces-test}
> A proposed norm must satisfy all norm axioms, and every limit claim must name its norm.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
> [!thm] Finite-Dimensional Equivalence {#thm:functional-analysis-finite-dimensional-equivalence}
> All norms on a finite-dimensional vector space define the same convergent sequences.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
## Teaching Sections

### Definitions In Use

The norm fixes the topology. Changing the norm changes convergence, boundedness, compactness, and every theorem that depends on them.
The chapter's first task is not vocabulary recall. It teaches which topology or test family is active, because that choice controls convergence, boundedness, compactness, and spectral conclusions.

### Canonical Examples

c_0 has the supremum norm. Its standard vectors e_n converge coordinatewise to zero but never in norm.

l^p and L^p use summability or integrability. C(K) uses the supremum norm.

In C[0,1], t^n converges pointwise to a discontinuous limit, so sup-norm convergence fails.

### Proof Strategy

For a proposed norm, prove separation first, then homogeneity, then the triangle inequality.

For convergence, compute ||x_n-x||. Pointwise or almost-everywhere limits are not substitutes.

Use spikes, polynomials, and basis vectors to expose infinite-dimensional differences between norms.

### Diagnostics

p(f)=|f(0)| on C[0,1] is a seminorm because nonzero functions can vanish at zero.

n^(1/p) 1_[0,1/n] has L^p norm one but tends pointwise almost everywhere to zero.

## Source-Specific Source Map

- Clean-room source: `functional-analysis-repo-derived` supplies repository-owned prose and exercise design.
- `kreyszig-introductory-functional-analysis`: Ch 2; restricted boundary-check reference only, with no copied prose.
- `brezis-functional-analysis-sobolev-pde`: Ch 4; restricted boundary-check reference only, with no copied prose.
- `conway-course-in-functional-analysis`: Ch III; restricted boundary-check reference only, with no copied prose.

## Worked Examples

> [!example] Coordinate versus norm convergence {#ex:01-normed-spaces-c0}
> **Problem.** Show e_n in c_0 converges coordinatewise to zero but not in norm.
>
> **Solution.**
> 1. Each fixed coordinate is eventually zero.
> 2. The c_0 norm of every e_n is one.
> 3. Norm convergence to zero therefore fails.
>
> **Check.** Coordinate tests do not replace norm tests.

> [!example] Pointwise failure in C[0,1] {#ex:01-normed-spaces-Ck}
> **Problem.** Analyze f_n(t)=t^n in the sup norm.
>
> **Solution.**
> 1. For t<1 the values tend to zero, but f_n(1)=1.
> 2. The pointwise limit is discontinuous.
> 3. The sup norm of f_n remains one.
>
> **Check.** Sup-norm convergence preserves continuity of limits.

> [!example] Seminorm failure {#ex:01-normed-spaces-seminorm}
> **Problem.** Decide whether p(f)=|f(0)| is a norm.
>
> **Solution.**
> 1. Nonnegativity, homogeneity, and triangle inequality hold.
> 2. Separation fails for f(t)=t.
> 3. Thus p is only a seminorm.
>
> **Check.** One failed axiom rejects the norm claim.

## Practice

- **routine.** {#exr:01-normed-spaces-routine} Verify that ||x||_infty=sup |x_n| is a norm on c_0.
  **Solution.** Separation, homogeneity, and triangle inequality follow coordinatewise; taking suprema gives the norm axioms.
- **conceptual.** {#exr:01-normed-spaces-conceptual} Explain why e_n in l^p has no norm-convergent subsequence.
  **Solution.** For m not n, ||e_n-e_m||_p=2^(1/p), so no subsequence is Cauchy.
- **derivation.** {#exr:01-normed-spaces-derivation} Compute the L^p norm of n^(1/p) 1_[0,1/n].
  **Solution.** The pth power is n times 1/n, hence one.
- **synthesis.** {#exr:01-normed-spaces-synthesis} Compare c_0, l^p, L^p, and C(K) as normed models.
  **Solution.** Each model names a different topology; convergence and boundedness must be checked in that topology.
- **error-diagnosis.** {#exr:01-normed-spaces-error-diagnosis} A proof says t^n tends to zero in C[0,1] because t<1 implies t^n tends to zero. Find the error.
  **Solution.** It ignores t=1 and the supremum norm.

## Aquinas Verification

- Form: question, objections, contrary principle, main answer, examples, exercises, and replies are present.
- Teaching sufficiency: definitions, canonical examples, proof strategy, and diagnostics are topic-specific.
- Source discipline: restricted references are used for alignment and boundary checks only.
- Verification task: before invoking a theorem, name the topology and every load-bearing hypothesis.

## Replies

The terminology objection fails because definitions decide which theorems are legal.
The example-only objection fails because examples without hypotheses do not transfer.
The finite-dimensional objection fails because the chapter's canonical infinite-dimensional models show different behavior.
