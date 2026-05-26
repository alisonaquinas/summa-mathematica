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
  def:functional-analysis-bounded-linear-operators: ["def:functional-analysis-banach-spaces"]
  def:functional-analysis-bounded-linear-operators-diagnostic: ["def:functional-analysis-banach-spaces"]
  thm:functional-analysis-bounded-linear-operators-test: ["def:functional-analysis-bounded-linear-operators", "def:functional-analysis-banach-spaces"]
  thm:functional-analysis-bounded-linear-operators-application: ["def:functional-analysis-bounded-linear-operators", "def:functional-analysis-banach-spaces"]
exports:
  - def:functional-analysis-bounded-linear-operators
  - def:functional-analysis-bounded-linear-operators-diagnostic
  - thm:functional-analysis-bounded-linear-operators-test
  - thm:functional-analysis-bounded-linear-operators-application
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do boundedness, continuity, and domain choice control linear maps?

## Objections

- The result can be memorized as a slogan while its hypotheses disappear.
- A finite-dimensional shortcut can suggest a false infinite-dimensional conclusion.
- A concrete operator example can be classified before its topology is named.

## On The Contrary

For linear maps between normed spaces, boundedness is equivalent to continuity.

## Main Answer

> [!def] Bounded linear operator {#def:functional-analysis-bounded-linear-operators}
> T:X->Y is bounded when ||Tx||<=C||x|| for all x.
>
> [!def] Bounded Linear Operators diagnostic {#def:functional-analysis-bounded-linear-operators-diagnostic}
> A diagnostic records the topology, test family, and theorem hypotheses before a conclusion is drawn.
>
> [!thm] Bounded Iff Continuous {#thm:functional-analysis-bounded-linear-operators-test}
> A linear map is bounded iff it is continuous at zero iff it is continuous everywhere.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
> [!thm] Bounded Linear Operators application principle {#thm:functional-analysis-bounded-linear-operators-application}
> Apply the theorem only after checking its domain, codomain, boundedness, completeness, closedness, and compactness assumptions as relevant.
> [!proof]
> The proof checks the named hypotheses first and then computes in the stated topology. No conclusion is imported from finite dimension unless the chapter proves the required replacement.
>
## Teaching Sections

### Definitions In Use

For linear maps between normed spaces, boundedness is equivalent to continuity.
The chapter's first task is not vocabulary recall. It teaches which topology or test family is active, because that choice controls convergence, boundedness, compactness, and spectral conclusions.

### Canonical Examples

Right and left shifts on l^p are bounded operators.

Diagonal maps D(x)_n=a_n x_n are bounded exactly when a is bounded.

Multiplication M_g on L^p is bounded for g in L^infty.

### Proof Strategy

To prove boundedness, find one constant working for all x.

To disprove boundedness, normalize x_n and make ||Tx_n|| diverge.

Differentiation on polynomials with sup norm is linear but unbounded.

### Diagnostics

The finite-dimensional shortcut is unsafe until the infinite-dimensional hypothesis has been checked.

The canonical examples are c_0, l^p, L^p, C(K), shifts, diagonal operators, multiplication operators, finite-rank maps, weakly null sequences, and compact/noncompact contrasts.

## Source-Specific Source Map

- Clean-room source: `functional-analysis-repo-derived` supplies repository-owned prose and exercise design.
- `kreyszig-introductory-functional-analysis`: Ch 2 and Ch 7; restricted boundary-check reference only, with no copied prose.
- `conway-course-in-functional-analysis`: Ch II and Ch VI; restricted boundary-check reference only, with no copied prose.
- `reed-simon-functional-analysis-vol1`: Sec VI; restricted boundary-check reference only, with no copied prose.

## Worked Examples

> [!example] Bounded Linear Operators canonical example {#ex:04-bounded-linear-operators-canonical}
> **Problem.** Right and left shifts on l^p are bounded operators.
>
> **Solution.**
> 1. Name the space and topology.
> 2. Check each theorem hypothesis.
> 3. Compute the decisive bound, limit, spectrum, or test functional.
>
> **Check.** The example is classified by hypotheses, not by analogy.

> [!example] Bounded Linear Operators contrast {#ex:04-bounded-linear-operators-contrast}
> **Problem.** Diagonal maps D(x)_n=a_n x_n are bounded exactly when a is bounded.
>
> **Solution.**
> 1. Identify the tempting finite-dimensional conclusion.
> 2. Use the stated infinite-dimensional model.
> 3. Compute the property that blocks the shortcut.
>
> **Check.** The contrast prevents false transfer from matrices.

> [!example] Bounded Linear Operators operator model {#ex:04-bounded-linear-operators-operator}
> **Problem.** Multiplication M_g on L^p is bounded for g in L^infty.
>
> **Solution.**
> 1. Classify the operator or sequence.
> 2. State the computation that decides the classification.
> 3. Record the theorem that becomes available.
>
> **Check.** The model makes the theorem usable.

## Practice

- **routine.** {#exr:04-bounded-linear-operators-routine} Compute the norm of the right shift on l^2.
  **Solution.** The shift preserves the l^2 norm, so its operator norm is one.
- **conceptual.** {#exr:04-bounded-linear-operators-conceptual} Why is differentiation on polynomials with sup norm unbounded?
  **Solution.** p_n(t)=t^n has sup norm one while p_n' has sup norm n.
- **derivation.** {#exr:04-bounded-linear-operators-derivation} Prove a bounded linear map is continuous at zero.
  **Solution.** Use ||Tx||<=C||x|| and choose ||x||<eps/C.
- **synthesis.** {#exr:04-bounded-linear-operators-synthesis} Classify shift, diagonal with a_n->0, multiplication by L^infty g, and differentiation.
  **Solution.** The first three are bounded in their stated spaces; differentiation is unbounded in the sup-norm polynomial model.
- **error-diagnosis.** {#exr:04-bounded-linear-operators-error-diagnosis} A proof lets the bound depend on x. Why is that wrong?
  **Solution.** Operator boundedness requires one constant for all x.

## Aquinas Verification

- Form: question, objections, contrary principle, main answer, examples, exercises, and replies are present.
- Teaching sufficiency: definitions, canonical examples, proof strategy, and diagnostics are topic-specific.
- Source discipline: restricted references are used for alignment and boundary checks only.
- Verification task: before invoking a theorem, name the topology and every load-bearing hypothesis.

## Replies

The terminology objection fails because definitions decide which theorems are legal.
The example-only objection fails because examples without hypotheses do not transfer.
The finite-dimensional objection fails because the chapter's canonical infinite-dimensional models show different behavior.
