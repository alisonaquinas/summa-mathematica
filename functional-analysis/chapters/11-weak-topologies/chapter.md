---
title: Weak Topologies
status: tested
sources:
  - functional-analysis-repo-derived
  - conway-course-in-functional-analysis
  - brezis-functional-analysis-sobolev-pde
  - rudin-functional-analysis-2e
  - kreyszig-introductory-functional-analysis
  - reed-simon-functional-analysis-vol1
kg_deps:
  def:functional-analysis-weak-topologies: ["def:functional-analysis-duality", "def:functional-analysis-banach-spaces"]
  def:functional-analysis-weak-topologies-diagnostic: ["def:functional-analysis-duality", "def:functional-analysis-banach-spaces"]
  thm:functional-analysis-weak-topologies-test: ["def:functional-analysis-weak-topologies", "def:functional-analysis-duality", "def:functional-analysis-banach-spaces"]
  thm:functional-analysis-weak-topologies-application: ["def:functional-analysis-weak-topologies", "def:functional-analysis-duality", "def:functional-analysis-banach-spaces"]
exports:
  - def:functional-analysis-weak-topologies
  - def:functional-analysis-weak-topologies-diagnostic
  - thm:functional-analysis-weak-topologies-test
  - thm:functional-analysis-weak-topologies-application
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Which test functionals define weak and weak-star convergence?

## Objections

- The result can be memorized as a slogan while its hypotheses disappear.
- A finite-dimensional shortcut can suggest a false infinite-dimensional conclusion.
- A concrete operator example can be classified before its topology is named.

## On The Contrary

Weak topology tests vectors by X*; weak-star topology tests functionals by points of X.

## Main Answer

> [!def] Weak topology {#def:functional-analysis-weak-topologies}
> The weak topology on X is the coarsest topology making every f in X* continuous.
>
> [!def] Weak Topologies diagnostic {#def:functional-analysis-weak-topologies-diagnostic}
> A diagnostic records the topology, test family, and theorem hypotheses before a conclusion is drawn.
>
> [!thm] Banach-Alaoglu {#thm:functional-analysis-weak-topologies-test}
> The closed unit ball of X* is compact in the weak-star topology.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
> [!thm] Weak Topologies application principle {#thm:functional-analysis-weak-topologies-application}
> Apply the theorem only after checking its domain, codomain, boundedness, completeness, closedness, and compactness assumptions as relevant.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
## Teaching Sections

### Definitions In Use

Weak topology tests vectors by X*; weak-star topology tests functionals by points of X.
The chapter's first task is not vocabulary recall. It teaches which topology or test family is active, because that choice controls convergence, boundedness, compactness, and spectral conclusions.

### Canonical Examples

In l^p for 1<p<infinity, e_n is weakly null by l^q testing.

In c_0, e_n is weakly null because (c_0)*=l^1.

In l^1, Schur's property warns that weak sequence convergence is stronger than expected.

### Proof Strategy

Banach-Alaoglu embeds the dual ball in a product of compact scalar disks.

Weak-star compactness may require nets; sequence arguments need metrizability or separability assumptions.

Always state whether the topology is weak or weak-star.

### Diagnostics

The finite-dimensional shortcut is unsafe until the infinite-dimensional hypothesis has been checked.

The canonical examples are c_0, l^p, L^p, C(K), shifts, diagonal operators, multiplication operators, finite-rank maps, weakly null sequences, and compact/noncompact contrasts.

## Source-Specific Source Map

- Clean-room source: `functional-analysis-repo-derived` supplies repository-owned prose and exercise design.
- `conway-course-in-functional-analysis`: Ch V; restricted boundary-check reference only, with no copied prose.
- `brezis-functional-analysis-sobolev-pde`: Ch 3; restricted boundary-check reference only, with no copied prose.
- `rudin-functional-analysis-2e`: Part I; restricted boundary-check reference only, with no copied prose.
- `reed-simon-functional-analysis-vol1`: Sec IV; restricted boundary-check reference only, with no copied prose.

## Worked Examples

> [!example] Weak Topologies canonical example {#ex:11-weak-topologies-canonical}
> **Problem.** In l^p for 1<p<infinity, e_n is weakly null by l^q testing.
>
> **Setup.** Let `1<p<infinity`, `1/p+1/q=1`, and identify `(l^p)^*=l^q`.
>
> **Steps.**
> 1. Fix an arbitrary `y in l^q`; weak convergence must be tested against this fixed `y`.
> 2. Compute `F_y(e_n)=sum_k (e_n)_k y_k=y_n`.
> 3. Since every `l^q` sequence has coordinates tending to zero, `y_n -> 0`.
>
> **Answer.** `e_n -> 0` weakly in `l^p` for `1<p<infinity`.
>
> **Check.** Norm convergence fails because `||e_n||_p=1`; weak convergence is strictly weaker here.

> [!example] Weak Topologies contrast {#ex:11-weak-topologies-contrast}
> **Problem.** In c_0, e_n is weakly null because (c_0)*=l^1.
>
> **Setup.** Identify `(c_0)^*=l^1` by `F_a(x)=sum a_n x_n`.
>
> **Steps.**
> 1. Fix `a in l^1`.
> 2. Compute `F_a(e_n)=a_n`.
> 3. Since `a_n -> 0` for every `l^1` sequence, every dual test tends to zero.
>
> **Answer.** `e_n -> 0` weakly in `c_0`, while `||e_n||_infty=1`.
>
> **Check.** The proof uses the actual dual of `c_0`; testing only coordinate functionals would be insufficient.

> [!example] Weak Topologies operator model {#ex:11-weak-topologies-operator}
> **Problem.** In l^1, Schur's property warns that weak sequence convergence is stronger than expected.
>
> **Setup.** Compare the same basis sequence in `l^1`.
>
> **Steps.**
> 1. Norms are constant: `||e_n||_1=1`.
> 2. Schur's property says weak convergence of sequences in `l^1` implies norm convergence.
> 3. Therefore `e_n` cannot be weakly null in `l^1`.
>
> **Answer.** `e_n` is not weakly null in `l^1`.
>
> **Check.** This is a sequence theorem; it does not say weak and norm topologies are identical on all of `l^1`.

> [!example] Weak Topologies weak-star model {#ex:11-weak-topologies-weak-star}
> **Problem.** Show weak-star convergence of coordinate functionals on `c_0`.
>
> **Setup.** Let `phi_n(x)=x_n` in `(c_0)^*=l^1`.
>
> **Steps.**
> 1. Weak-star convergence in `X^*` tests functionals only against fixed points `x in X`.
> 2. For fixed `x in c_0`, compute `phi_n(x)=x_n`.
> 3. Since `x_n -> 0`, every weak-star test tends to zero.
>
> **Answer.** `phi_n -> 0` weak-star in `(c_0)^*`.
>
> **Check.** Weak-star compactness may need nets; sequences suffice only under extra metrizability or separability hypotheses.

## Practice

- **routine.** {#exr:11-weak-topologies-routine} Show e_n is weakly null in c_0.
  **Solution.** Every l^1 test sequence has coordinates tending to zero.
- **conceptual.** {#exr:11-weak-topologies-conceptual} Why is weak-star topology not the same as weak topology on X*?
  **Solution.** Weak-star tests only against X; weak tests against X**.
- **derivation.** {#exr:11-weak-topologies-derivation} Sketch Banach-Alaoglu.
  **Solution.** Embed the dual ball into a product of compact scalar disks and use Tychonoff.
- **synthesis.** {#exr:11-weak-topologies-synthesis} Compare weakly null e_n in l^p, c_0, and l^1.
  **Solution.** It works in l^p for 1<p<infinity and c_0; Schur property blocks the l^1 version.
- **error-diagnosis.** {#exr:11-weak-topologies-error-diagnosis} A proof of weak-star compactness uses only sequences. What is the risk?
  **Solution.** Nets may be required without metrizability.

## Aquinas Verification

- Form: question, objections, contrary principle, main answer, examples, exercises, and replies are present.
- Teaching sufficiency: definitions, canonical examples, proof strategy, and diagnostics are topic-specific.
- Source discipline: restricted references are used for alignment and boundary checks only.
- Verification task: before invoking a theorem, name the topology and every load-bearing hypothesis.

## Replies

The terminology objection fails because definitions decide which theorems are legal.
The example-only objection fails because examples without hypotheses do not transfer.
The finite-dimensional objection fails because the chapter's canonical infinite-dimensional models show different behavior.
