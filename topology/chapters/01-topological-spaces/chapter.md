---
title: Topological Spaces
status: tested
sources:
  - topology-repo-derived section 1
kg_deps:
  def:topology-topological-spaces: []
  def:topology-topological-space:
    - def:topology-topological-spaces
  def:topology-open-set:
    - def:topology-topological-spaces
  def:topology-neighborhood:
    - def:topology-topological-spaces
  def:topology-closure-interior-boundary:
    - def:topology-topological-spaces
  def:topology-limit-point:
    - def:topology-topological-spaces
  thm:topology-closure-test:
    - def:topology-topological-spaces
    - def:topology-topological-space
    - def:topology-open-set
    - def:topology-neighborhood
    - def:topology-closure-interior-boundary
    - def:topology-limit-point
  thm:topology-subspace-preview:
    - def:topology-topological-spaces
    - def:topology-topological-space
    - def:topology-open-set
    - def:topology-neighborhood
    - def:topology-closure-interior-boundary
    - def:topology-limit-point
exports:
  - def:topology-topological-spaces
  - def:topology-topological-space
  - def:topology-open-set
  - def:topology-neighborhood
  - def:topology-closure-interior-boundary
  - def:topology-limit-point
  - thm:topology-closure-test
  - thm:topology-subspace-preview
  - thm:topology-topological-spaces-test

---
<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a learner decide what is open, closed, and topological before using metric intuition?

## Objections

One objection says that a topology is only a disguised metric, so ordinary intervals should be enough.

Another objection says that open and closed are opposites, so a set cannot be both.

## On The Contrary

A topology is chosen open-set data on a set. The same set can support many topologies, and every later theorem must use the topology actually given.

## Main Answer

> [!def] Topological Spaces {#def:topology-topological-spaces}
> Topological spaces are sets equipped with selected open subsets and the legal tests those subsets permit.

> [!def] Topological Space {#def:topology-topological-space}
> A topological space is a pair `(X,T)` where `T` contains `emptyset` and `X`, is closed under arbitrary unions, and is closed under finite intersections.

> [!def] Open And Closed Set {#def:topology-open-set}
> Members of `T` are open. A subset `A` is closed when `X - A` is open. A set may be open, closed, both, or neither.

> [!def] Neighborhood {#def:topology-neighborhood}
> A neighborhood of `x` is a set containing an open set that contains `x`.

> [!def] Closure Interior Boundary {#def:topology-closure-interior-boundary}
> `int(A)` is the union of all open subsets of `A`; `cl(A)` is the intersection of all closed sets containing `A`; `bd(A)=cl(A) cap cl(X-A)`.

> [!def] Limit Point {#def:topology-limit-point}
> A point `x` is a limit point of `A` when every neighborhood of `x` meets `A - {x}`.

Start by naming both the set and the topology. Without that, open, closed, limit, closure, and boundary have no fixed meaning. The discrete topology makes every subset open. The indiscrete topology makes only `emptyset` and `X` open. The cofinite topology on an infinite set makes `emptyset` and all complements of finite sets open. Usual `R` is only one example.

Closed means complement-open, not not-open. In a discrete space every set is clopen. In the Sierpinski space `X={0,1}` with topology `{emptyset,{1},X}`, `{1}` is open but not closed, while `{0}` is closed but not open.

Closure and interior are the first reusable proof tools. To prove `x in cl(A)`, show every neighborhood of `x` meets `A`; to prove `x notin cl(A)`, produce one open neighborhood missing `A`. Boundary points are exactly points where every neighborhood sees both `A` and the complement. Infinite intersections of open sets need not be open: in usual `R`, the intersection of `(-1/n,1/n)` over all positive integers is `{0}`.

### Theorem Tools

> [!thm] Closure Test {#thm:topology-closure-test}
> For `A subset X`, `x in cl(A)` iff every open neighborhood of `x` meets `A`.
> [!proof]
> If some open neighborhood of `x` misses `A`, its closed complement contains `A` and excludes `x`. Conversely, if `x` is outside the closure, the open complement of `cl(A)` is a neighborhood of `x` missing `A`.

> [!thm] Subspace Preview {#thm:topology-subspace-preview}
> For `Y subset X`, subspace opens are the sets `Y cap U` with `U` open in `X`.
> [!proof]
> This is the smallest topology making the inclusion `Y -> X` continuous and explains why intervals can be open relative to themselves.

> [!thm] Chapter Verification Test {#thm:topology-topological-spaces-test}
> A solution in this chapter is complete only after it names the topology or construction, states the governing definition, checks all hypotheses, performs the relevant open-set, cover, path, quotient, product, metric, or invariant test, and explains why the conclusion follows in this setting.
> [!proof]
> The named topology fixes the legal open sets. The definition supplies the test. Hypothesis checks prevent importing stronger metric, Hausdorff, compactness, or path assumptions. The final verification connects the computed test to the claimed conclusion.

### Worked Examples

> [!example] Topology Finite Check {#ex:topology-finite-check}
> **Problem.** Decide whether `{emptyset,{a},{a,b},X}` is a topology on `X={a,b,c}`.
> **Setup.** Check the topology axioms.
> **Steps.**
> 1. It contains `emptyset` and `X`.
> 2. All unions of listed sets are listed.
> 3. All finite intersections of listed sets are listed.
> **Answer.** It is a topology.
> **Check.** No metric was used.

> [!example] Topology Closure Sierpinski {#ex:topology-closure-sierpinski}
> **Problem.** In the Sierpinski space `{emptyset,{1},X}`, compute `cl({1})`, `int({1})`, and `bd({1})`.
> **Setup.** Closed sets are `X`, `{0}`, and `emptyset`.
> **Steps.**
> 1. Only `X` is closed and contains `{1}`.
> 2. `{1}` is open, so its interior is itself.
> 3. `cl(X-{1})=cl({0})={0}`.
> **Answer.** `cl({1})=X`, `int({1})={1}`, and `bd({1})={0}`.
> **Check.** The result separates open, closed, and boundary behavior.

> [!example] Topology Limit Point Cofinite {#ex:topology-limit-point-cofinite}
> **Problem.** Let `X` be infinite with the cofinite topology. Show every point is a limit point of every infinite subset `A`.
> **Setup.** Every nonempty open set has finite complement.
> **Steps.**
> 1. Take any point `x` and neighborhood `N`.
> 2. Choose nonempty open `U` with `x in U subset N`.
> 3. Since `A` is infinite and `X-U` is finite, `U` meets `A-{x}`.
> **Answer.** Every point lies in the derived set of `A`.
> **Check.** The proof uses neighborhoods, not sequences.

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
