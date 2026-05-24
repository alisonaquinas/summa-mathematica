---
title: Continuous Maps
status: tested
sources:
  - topology-repo-derived section 1
kg_deps:
  def:topology-continuous-maps: []
  def:topology-continuous-function:
    - def:topology-continuous-maps
  def:topology-homeomorphism:
    - def:topology-continuous-maps
  def:topology-embedding:
    - def:topology-continuous-maps
  def:topology-quotient-factor:
    - def:topology-continuous-maps
  thm:topology-continuity-equivalences:
    - def:topology-continuous-maps
    - def:topology-continuous-function
    - def:topology-homeomorphism
    - def:topology-embedding
    - def:topology-quotient-factor
  thm:topology-composition-continuity:
    - def:topology-continuous-maps
    - def:topology-continuous-function
    - def:topology-homeomorphism
    - def:topology-embedding
    - def:topology-quotient-factor
  thm:topology-homeomorphism-invariant-test:
    - def:topology-continuous-maps
    - def:topology-continuous-function
    - def:topology-homeomorphism
    - def:topology-embedding
    - def:topology-quotient-factor
exports:
  - def:topology-continuous-maps
  - def:topology-continuous-function
  - def:topology-homeomorphism
  - def:topology-embedding
  - def:topology-quotient-factor
  - thm:topology-continuity-equivalences
  - thm:topology-composition-continuity
  - thm:topology-homeomorphism-invariant-test
  - thm:topology-continuous-maps-test

---
<!-- markdownlint-disable MD028 MD029 -->

## Question

What does continuity mean when no distance or epsilon has been chosen?

## Objections

One objection says continuity should send open sets to open sets.

Another objection says a continuous bijection must automatically be a homeomorphism.

## On The Contrary

Continuity is an inverse-image condition. Homeomorphism needs continuity in both directions.

## Main Answer

> [!def] Continuous Maps {#def:topology-continuous-maps}
> Continuous maps pull open sets back to open sets.

> [!def] Continuous Function {#def:topology-continuous-function}
> `f:X->Y` is continuous when `f^{-1}(V)` is open in `X` for every open `V subset Y`.

> [!def] Homeomorphism {#def:topology-homeomorphism}
> A homeomorphism is a bijection whose forward and inverse maps are continuous.

> [!def] Embedding {#def:topology-embedding}
> An embedding is a homeomorphism from a space onto its image with the subspace topology.

> [!def] Quotient Factor {#def:topology-quotient-factor}
> A map out of a quotient must be representative-independent and is continuous when its composite with the quotient map is continuous.

Continuity asks what the domain sees when the codomain declares something open. Images of open sets need not be open. Constant maps are continuous, but they can send large open sets to non-open singletons.

Closed-set, basis, and subbasis criteria are working tools. Inverse images commute with complements, unions, and finite intersections, so generated topology checks reduce the workload. Composition is controlled by `(g o f)^{-1}(W)=f^{-1}(g^{-1}(W))`.

Continuity connects constructions. Maps into products are continuous exactly when coordinates are continuous. Maps out of quotients are continuous exactly when the upstairs map is continuous and constant on equivalence classes. A continuous bijection can still fail to be a homeomorphism; compact-to-Hausdorff is the standard extra hypothesis that repairs it.

### Theorem Tools

> [!thm] Continuity Equivalences {#thm:topology-continuity-equivalences}
> Continuity is equivalent to inverse images of closed sets being closed; target bases or subbases are enough to test.
> [!proof]
> Use complements for closed sets and inverse-image laws for generated opens.

> [!thm] Composition And Restriction {#thm:topology-composition-continuity}
> Composites and restrictions of continuous maps are continuous.
> [!proof]
> Composition follows from inverse images; restriction preimages are subspace intersections.

> [!thm] Invariant Test {#thm:topology-homeomorphism-invariant-test}
> Homeomorphisms preserve topological properties such as compactness, connectedness, and Hausdorffness.
> [!proof]
> A homeomorphism transfers open-set tests in both directions.

> [!thm] Chapter Verification Test {#thm:topology-continuous-maps-test}
> A solution in this chapter is complete only after it names the topology or construction, states the governing definition, checks all hypotheses, performs the relevant open-set, cover, path, quotient, product, metric, or invariant test, and explains why the conclusion follows in this setting.
> [!proof]
> The named topology fixes the legal open sets. The definition supplies the test. Hypothesis checks prevent importing stronger metric, Hausdorff, compactness, or path assumptions. The final verification connects the computed test to the claimed conclusion.

### Worked Examples

> [!example] Continuity Sierpinski {#ex:continuity-sierpinski}
> **Problem.** Classify continuous maps `f:X->S` where `S` is Sierpinski.
> **Setup.** Only `{1}` is nontrivial open.
> **Steps.**
> 1. Continuity requires `f^{-1}({1})` open.
> 2. Other inverse images are automatic.
> 3. Thus maps correspond to open subsets of `X`.
> **Answer.** `f` is continuous iff the set where `f=1` is open.
> **Check.** This is inverse-image continuity in finite form.

> [!example] Continuous Bijection Not Homeomorphism {#ex:continuous-bijection-not-homeomorphism}
> **Problem.** Show the identity from discrete infinite `X` to cofinite `X` is continuous but not a homeomorphism.
> **Setup.** Every cofinite-open set is discrete-open.
> **Steps.**
> 1. The identity is bijective.
> 2. Preimages of cofinite opens are open in the discrete domain.
> 3. The inverse would require singletons to be cofinite-open, false for infinite `X`.
> **Answer.** Continuous bijection does not imply homeomorphism.
> **Check.** The inverse continuity fails.

> [!example] Product Continuity Test {#ex:product-continuity-test}
> **Problem.** Show `F:R->R^2`, `F(t)=(t,t^2)`, is continuous.
> **Setup.** Use coordinate continuity.
> **Steps.**
> 1. The first coordinate is continuous.
> 2. The second coordinate is continuous.
> 3. The product mapping theorem applies.
> **Answer.** `F` is continuous.
> **Check.** No arbitrary open subset of `R^2` needed direct checking.

## Common Failure Mode

The common failure is using a familiar theorem before its hypotheses have been checked. Repair it by naming the topology or construction, stating the exact theorem, and verifying each hypothesis before drawing the conclusion.

## Practice Directions

- Do the routine definition check first.
- Then prove one theorem using only the chapter hypotheses.
- Then build or diagnose a counterexample.
- Finish with the synthesis exercise, where at least two chapters interact.

## Replies

To the first objection: the familiar shortcut is valid only under its stated hypotheses.

To the second objection: the stronger conclusion needs extra structure; topology keeps those requirements explicit.
