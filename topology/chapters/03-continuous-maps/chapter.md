---
title: Continuous Maps
status: tested
sources:
  - topology-repo-derived continuous-maps lane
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

The product test is a subbasis test in disguise. If `F:Z->X x Y`, then `p_X o F` and `p_Y o F` are the coordinate functions. To prove `F` continuous, take a subbasic open `p_X^{-1}(U)` or `p_Y^{-1}(V)` in the product. Its inverse image under `F` is `(p_X o F)^{-1}(U)` or `(p_Y o F)^{-1}(V)`, which is open by coordinate continuity. This proves continuity without trying to describe every open set of the product.

The quotient test has a different direction. Suppose `q:X->Q` is quotient and `h:X->Y` is continuous. A formula `g(q(x))=h(x)` makes sense only if `h` is constant on fibers: whenever `q(x)=q(x')`, one must have `h(x)=h(x')`. After that well-definedness check, `g` is continuous because `g^{-1}(V)` is open in `Q` exactly when `q^{-1}(g^{-1}(V))=h^{-1}(V)` is open in `X`. Missing this fiber check is the usual way quotient arguments fail.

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

> [!thm] Continuity Verification Test {#thm:topology-continuous-maps-test}
> A continuity solution is complete only after it tests inverse images of target opens, closed sets, a target basis, or a target subbasis, and separately proves bijection plus inverse continuity when claiming homeomorphism.
> [!proof]
> Continuity is contravariant on open sets. Homeomorphism is stronger than continuous bijection, so the inverse map or a theorem such as compact-to-Hausdorff must be checked.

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

The common failure is pushing opens forward. Continuity pulls target opens back. Repair the argument by writing the target open set first, taking its inverse image, and checking openness in the domain.

## Practice Directions

- Test a map with inverse images of target opens.
- Retest it with a target basis or subbasis.
- For product targets, replace the open-set check by coordinate maps.
- For quotient sources, prove fiber-constancy before defining the downstairs map.
- For homeomorphism claims, prove inverse continuity or compact-to-Hausdorff hypotheses.

## Replies

To the first objection: continuous maps need not send open sets to open sets; open maps are extra structure.

To the second objection: a continuous bijection becomes a homeomorphism only after inverse continuity or a theorem such as compact-to-Hausdorff supplies it.
