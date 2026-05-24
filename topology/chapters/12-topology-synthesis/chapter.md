---
title: Topology Synthesis
status: tested
sources:
  - topology-repo-derived section 1
kg_deps:
  def:topology-topology-synthesis: []
  def:topology-construction-first:
    - def:topology-topology-synthesis
  def:topology-invariant:
    - def:topology-topology-synthesis
  def:topology-capstone-proof:
    - def:topology-topology-synthesis
  thm:topology-synthesis-decision:
    - def:topology-topology-synthesis
    - def:topology-construction-first
    - def:topology-invariant
    - def:topology-capstone-proof
  thm:topology-compact-hausdorff-closed-map:
    - def:topology-topology-synthesis
    - def:topology-construction-first
    - def:topology-invariant
    - def:topology-capstone-proof
  thm:topology-fundamental-group-obstruction:
    - def:topology-topology-synthesis
    - def:topology-construction-first
    - def:topology-invariant
    - def:topology-capstone-proof
exports:
  - def:topology-topology-synthesis
  - def:topology-construction-first
  - def:topology-invariant
  - def:topology-capstone-proof
  - thm:topology-synthesis-decision
  - thm:topology-compact-hausdorff-closed-map
  - thm:topology-fundamental-group-obstruction
  - thm:topology-topology-synthesis-test

---
<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a learner choose the right topology tool in a mixed construction problem?

## Objections

One objection says every topology problem is solved by direct open-set checking.

Another objection says algebraic invariants can be applied before construction hypotheses are known.

## On The Contrary

Good topology solutions identify the construction, verify hypotheses, then choose the theorem or invariant matching the actual structure.

## Main Answer

> [!def] Topology Synthesis {#def:topology-topology-synthesis}
> Combining construction recognition, theorem hypotheses, and invariants in one controlled solution.

> [!def] Construction First {#def:topology-construction-first}
> Decide whether the space is a subspace, product, quotient, metric topology, or homotopy construction before applying properties.

> [!def] Invariant {#def:topology-invariant}
> A property or algebraic object preserved by homeomorphism; homotopy invariants are preserved by homotopy equivalence.

> [!def] Capstone Proof {#def:topology-capstone-proof}
> A proof chaining definitions and theorems across chapters with explicit checks.

Mixed problems fail when the right theorem is used on the wrong construction. Subspaces use intersections, products use finite-coordinate cylinders, quotients use saturated preimages and representative independence, metric spaces use balls, and homotopy problems use maps on `X x I`.

Endpoint quotient to circle: construct `h(t)=exp(2 pi i t)`, factor through the quotient, prove bijective, then use compact-Hausdorff. Torus from square: use `(x,y) |-> (exp(2 pi i x), exp(2 pi i y))` and the same quotient plus compact-Hausdorff pattern.

Punctured plane versus plane: `R^2-{0}` deformation retracts to `S^1`, so its `pi_1` is `Z`; `R^2` is contractible, so its `pi_1` is trivial. Product versus box: Tychonoff and coordinate continuity belong to product topology, not box topology.

### Theorem Tools

> [!thm] Synthesis Decision Rule {#thm:topology-synthesis-decision}
> Use definitions for local checks, preservation theorems for transferred properties, and invariants to disprove equivalence.
> [!proof]
> Each tool matches a different proof goal.

> [!thm] Compact Hausdorff Closed Map Pattern {#thm:topology-compact-hausdorff-closed-map}
> Continuous bijections from compact to Hausdorff spaces are homeomorphisms.
> [!proof]
> Closed sets map to compact sets, which are closed in Hausdorff targets.

> [!thm] Fundamental Group Obstruction {#thm:topology-fundamental-group-obstruction}
> Nonisomorphic fundamental groups obstruct homeomorphism and homotopy equivalence for path-connected spaces.
> [!proof]
> Both equivalences induce group isomorphisms.

> [!thm] Chapter Verification Test {#thm:topology-topology-synthesis-test}
> A solution in this chapter is complete only after it names the topology or construction, states the governing definition, checks all hypotheses, performs the relevant open-set, cover, path, quotient, product, metric, or invariant test, and explains why the conclusion follows in this setting.
> [!proof]
> The named topology fixes the legal open sets. The definition supplies the test. Hypothesis checks prevent importing stronger metric, Hausdorff, compactness, or path assumptions. The final verification connects the computed test to the claimed conclusion.

### Worked Examples

> [!example] Synthesis Circle Quotient {#ex:synthesis-circle-quotient}
> **Problem.** Give the full endpoint-quotient proof for `S^1`.
> **Setup.** Use quotient and compact-Hausdorff.
> **Steps.**
> 1. Build `h(t)=exp(2 pi i t)`.
> 2. Factor through `[0,1]/{0~1}`.
> 3. Use bijective compact-to-Hausdorff map.
> **Answer.** The quotient is `S^1`.
> **Check.** Three chapters interact.

> [!example] Synthesis Torus {#ex:synthesis-torus}
> **Problem.** Show square edge quotient is `S^1 x S^1`.
> **Setup.** Use exponentials in both coordinates.
> **Steps.**
> 1. Map `(x,y)` to `(exp(2 pi i x), exp(2 pi i y))`.
> 2. Check edge identifications.
> 3. Use compact-Hausdorff.
> **Answer.** The quotient is the torus.
> **Check.** Product and quotient work together.

> [!example] Synthesis Punctured Plane {#ex:synthesis-punctured-plane}
> **Problem.** Prove `R^2` is not homeomorphic to `R^2-{0}`.
> **Setup.** Use `pi_1`.
> **Steps.**
> 1. `R^2` is contractible.
> 2. `R^2-{0}` retracts to `S^1`.
> 3. Their fundamental groups differ.
> **Answer.** They are not homeomorphic.
> **Check.** Invariant obstruction wins.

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
