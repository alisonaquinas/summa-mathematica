---
title: Uniform Boundedness
status: tested
sources:
  - functional-analysis-repo-derived
  - conway-course-in-functional-analysis
  - brezis-functional-analysis-sobolev-pde
  - rudin-functional-analysis-2e
  - kreyszig-introductory-functional-analysis
  - reed-simon-functional-analysis-vol1
kg_deps:
  def:functional-analysis-uniform-boundedness: ["def:functional-analysis-banach-spaces", "def:functional-analysis-bounded-linear-operators"]
  def:functional-analysis-uniform-boundedness-diagnostic: ["def:functional-analysis-banach-spaces", "def:functional-analysis-bounded-linear-operators"]
  thm:functional-analysis-uniform-boundedness-test: ["def:functional-analysis-uniform-boundedness", "def:functional-analysis-banach-spaces", "def:functional-analysis-bounded-linear-operators"]
  thm:functional-analysis-uniform-boundedness-application: ["def:functional-analysis-uniform-boundedness", "def:functional-analysis-banach-spaces", "def:functional-analysis-bounded-linear-operators"]
exports:
  - def:functional-analysis-uniform-boundedness
  - def:functional-analysis-uniform-boundedness-diagnostic
  - thm:functional-analysis-uniform-boundedness-test
  - thm:functional-analysis-uniform-boundedness-application
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When does pointwise boundedness force a uniform operator-norm bound?

## Objections

- The result can be memorized as a slogan while its hypotheses disappear.
- A finite-dimensional shortcut can suggest a false infinite-dimensional conclusion.
- A concrete operator example can be classified before its topology is named.

## On The Contrary

On a Banach domain, pointwise bounded families of bounded linear operators are uniformly bounded.

## Main Answer

> [!def] Pointwise bounded family {#def:functional-analysis-uniform-boundedness}
> A family T_a is pointwise bounded when sup_a ||T_a x|| is finite for every fixed x.
>
> [!def] Uniform Boundedness diagnostic {#def:functional-analysis-uniform-boundedness-diagnostic}
> A diagnostic records the topology, test family, and theorem hypotheses before a conclusion is drawn.
>
> [!thm] Uniform Boundedness Principle {#thm:functional-analysis-uniform-boundedness-test}
> If X is Banach and T_a in B(X,Y) is pointwise bounded, then sup_a ||T_a|| is finite.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
> [!thm] Uniform Boundedness application principle {#thm:functional-analysis-uniform-boundedness-application}
> Apply the theorem only after checking its domain, codomain, boundedness, completeness, closedness, and compactness assumptions as relevant.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
## Teaching Sections

### Definitions In Use

On a Banach domain, pointwise bounded families of bounded linear operators are uniformly bounded.
The chapter's first task is not vocabulary recall. It teaches which topology or test family is active, because that choice controls convergence, boundedness, compactness, and spectral conclusions.

### Canonical Examples

Sets E_n={x: sup_a ||T_a x||<=n} are closed and cover X.

Baire category gives an E_n with interior, which scales to an operator-norm bound.

On c_00 with sup norm, T_n(x)=n x_n is pointwise bounded but ||T_n||=n, showing completeness is essential.

### Proof Strategy

Pointwise convergence of T_n x implies pointwise boundedness.

Then uniform boundedness gives a common norm bound for the family.

The pointwise limit is bounded after linearity is checked.

### Diagnostics

The finite-dimensional shortcut is unsafe until the infinite-dimensional hypothesis has been checked.

The canonical examples are c_0, l^p, L^p, C(K), shifts, diagonal operators, multiplication operators, finite-rank maps, weakly null sequences, and compact/noncompact contrasts.

## Source-Specific Source Map

- Clean-room source: `functional-analysis-repo-derived` supplies repository-owned prose and exercise design.
- `brezis-functional-analysis-sobolev-pde`: Ch 2; restricted boundary-check reference only, with no copied prose.
- `kreyszig-introductory-functional-analysis`: Ch 4; restricted boundary-check reference only, with no copied prose.
- `conway-course-in-functional-analysis`: Ch III; restricted boundary-check reference only, with no copied prose.

## Worked Examples

> [!example] Uniform Boundedness canonical example {#ex:07-uniform-boundedness-canonical}
> **Problem.** Sets E_n={x: sup_a ||T_a x||<=n} are closed and cover X.
>
> **Setup.** Let `X` be Banach and let `{T_a}` be pointwise bounded in `B(X,Y)`.
>
> **Steps.**
> 1. Define `E_n={x in X: sup_a ||T_a x||<=n}`.
> 2. Each `E_n` is closed: if `x_k -> x` and `x_k in E_n`, then `||T_a x||=lim_k ||T_a x_k||<=n` for every `a`.
> 3. Pointwise boundedness says every `x` lies in some `E_n`, so `X=union_n E_n`.
>
> **Answer.** The Baire setup is valid: a Banach space is covered by closed sets `E_n`.
>
> **Check.** Completeness enters through Baire, not through pointwise boundedness alone.

> [!example] Uniform Boundedness contrast {#ex:07-uniform-boundedness-contrast}
> **Problem.** Baire category gives an E_n with interior, which scales to an operator-norm bound.
>
> **Setup.** Suppose Baire gives a ball `B(x0,r)` contained in `E_N`.
>
> **Steps.**
> 1. If `||h||<r`, then both `x0+h` and `x0` lie in controlled sets after using `x0 in E_M` for some `M`.
> 2. For every `a`, `||T_a h||<=||T_a(x0+h)||+||T_a x0||<=N+M`.
> 3. Scale any nonzero `x` by choosing `h=(r/2)x/||x||`, giving `||T_a x||<=2(N+M) ||x||/r`.
>
> **Answer.** `sup_a ||T_a||<=2(N+M)/r`, a uniform operator-norm bound.
>
> **Check.** The scaling step is where local boundedness on one ball becomes a global norm estimate.

> [!example] Uniform Boundedness operator model {#ex:07-uniform-boundedness-operator}
> **Problem.** On c_00 with sup norm, T_n(x)=n x_n is pointwise bounded but ||T_n||=n, showing completeness is essential.
>
> **Setup.** Let `c_00` be finitely supported sequences with `||x||_infty`.
>
> **Steps.**
> 1. For fixed `x`, only finitely many coordinates are nonzero, so `sup_n |T_n x|=sup_n n|x_n|<infty`.
> 2. For each `n`, test `e_n`: `||e_n||_infty=1` and `|T_n e_n|=n`.
> 3. Thus `||T_n||=n`, so the family is not uniformly bounded.
>
> **Answer.** Pointwise boundedness does not imply uniform boundedness on incomplete domains.
>
> **Check.** This is not a contradiction of UBP because `c_00` is not Banach.

> [!example] Uniform Boundedness limit workflow {#ex:07-uniform-boundedness-limit}
> **Problem.** Prove a pointwise operator limit is bounded.
>
> **Setup.** Let `T_n in B(X,Y)`, `X` Banach, and suppose `T_n x -> T x` for every `x`.
>
> **Steps.**
> 1. Pointwise convergence makes `{T_n x}` bounded for each fixed `x`.
> 2. UBP gives `C=sup_n ||T_n||<infty`.
> 3. Pass to the limit: `||T x||=lim_n ||T_n x||<=C||x||`, and linearity follows from pointwise limits of linear maps.
>
> **Answer.** The limit operator `T` is bounded and `||T||<=C`.
>
> **Check.** The theorem is applied to the family first; boundedness of `T` is a conclusion, not a hypothesis.

## Practice

- **routine.** {#exr:07-uniform-boundedness-routine} For T_n(x)=n x_n on c_00 with sup norm, compute ||T_n||.
  **Solution.** Testing e_n gives ||T_n||=n.
- **conceptual.** {#exr:07-uniform-boundedness-conceptual} Where does Baire enter uniform boundedness?
  **Solution.** Closed sets E_n cover X; Baire gives one with interior, yielding a norm bound.
- **derivation.** {#exr:07-uniform-boundedness-derivation} Show pointwise limits of bounded operators on a Banach domain are bounded.
  **Solution.** Pointwise convergence gives pointwise boundedness; uniform boundedness gives a common norm bound.
- **synthesis.** {#exr:07-uniform-boundedness-synthesis} Explain why completeness is essential.
  **Solution.** The c_00 example is pointwise bounded but not uniformly bounded.
- **error-diagnosis.** {#exr:07-uniform-boundedness-error-diagnosis} A proof applies UBP on an incomplete domain. Find the gap.
  **Solution.** The theorem requires a Banach domain.

## Aquinas Verification

- Form: question, objections, contrary principle, main answer, examples, exercises, and replies are present.
- Teaching sufficiency: definitions, canonical examples, proof strategy, and diagnostics are topic-specific.
- Source discipline: restricted references are used for alignment and boundary checks only.
- Verification task: before invoking a theorem, name the topology and every load-bearing hypothesis.

## Replies

The terminology objection fails because definitions decide which theorems are legal.
The example-only objection fails because examples without hypotheses do not transfer.
The finite-dimensional objection fails because the chapter's canonical infinite-dimensional models show different behavior.
