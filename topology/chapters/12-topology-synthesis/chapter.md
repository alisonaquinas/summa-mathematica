---
title: Topology Synthesis
status: tested
sources:
  - topology-repo-derived topology-synthesis lane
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

Endpoint quotient to circle is a full proof chain. Construct `h:[0,1]->S^1` by `h(t)=exp(2 pi i t)`. Since `h(0)=h(1)`, it is constant on equivalence classes of the endpoint quotient, so the quotient universal property gives a continuous induced map `bar h:[0,1]/{0~1}->S^1`. It is bijective: every point has an angle representative, and the only duplicate endpoints have already been identified. The domain is compact as a quotient image of `[0,1]`, and the target is Hausdorff, so `bar h` is a homeomorphism.

Torus from square is the same pattern with one more construction. Map `(x,y)` to `(exp(2 pi i x), exp(2 pi i y))`. Check the four edge identifications: `x=0` matches `x=1`, and `y=0` matches `y=1`. The map factors through the square quotient, is bijective onto `S^1 x S^1`, and becomes a homeomorphism by compact-Hausdorff.

Punctured plane versus plane is an invariant proof. `R^2-{0}` deformation retracts to `S^1`, so its `pi_1` is `Z`; `R^2` is contractible, so its `pi_1` is trivial. A homeomorphism would induce an isomorphism of fundamental groups, impossible here. Product versus box is a theorem-scope proof: Tychonoff and coordinate continuity belong to product topology, not box topology.

Decision tree: if the problem gives an identification, try quotient universal property plus compact-Hausdorff. If it gives coordinates on a product, test projection subbasis or finite cylinders. If it asks "same space?", first try construction proof; if the answer is no, choose a topological or homotopy invariant. If it gives a metric, decide whether the desired property is topological or metric.

### Theorem Tools

> [!thm] Synthesis Decision Rule {#thm:topology-synthesis-decision}
> Use definitions for local checks, preservation theorems for transferred properties, and invariants to disprove equivalence.
> [!proof]
> A local check verifies opens directly. A preservation theorem transfers a property after its hypotheses are checked. An invariant separates spaces when a direct construction fails. Choosing the proof goal first prevents mixing tools.

> [!thm] Compact Hausdorff Closed Map Pattern {#thm:topology-compact-hausdorff-closed-map}
> Continuous bijections from compact to Hausdorff spaces are homeomorphisms.
> [!proof]
> Closed sets map to compact sets, which are closed in Hausdorff targets.

> [!thm] Fundamental Group Obstruction {#thm:topology-fundamental-group-obstruction}
> Nonisomorphic fundamental groups obstruct homeomorphism and homotopy equivalence for path-connected spaces.
> [!proof]
> Both equivalences induce group isomorphisms.

> [!thm] Synthesis Verification Test {#thm:topology-topology-synthesis-test}
> A synthesis solution is complete only after it identifies the construction, states the chosen theorem or invariant, checks every hypothesis in order, and explains why the resulting map, property, or obstruction answers the original problem.
> [!proof]
> Mixed topology problems fail by skipping a construction or hypothesis. This checklist forces quotient, product, compactness, Hausdorffness, homotopy, and invariant claims to be verified before the conclusion.

### Worked Examples

> [!example] Synthesis Circle Quotient {#ex:synthesis-circle-quotient}
> **Problem.** Give the full endpoint-quotient proof for `S^1`.
> **Setup.** Use quotient and compact-Hausdorff.
> **Steps.**
> 1. Build `h(t)=exp(2 pi i t)`.
> 2. Factor through `[0,1]/{0~1}`.
> 3. Prove the induced map is bijective, note the quotient domain is compact and `S^1` is Hausdorff, then use compact-to-Hausdorff.
> **Answer.** The quotient is `S^1`.
> **Check.** Three chapters interact.

> [!example] Synthesis Torus {#ex:synthesis-torus}
> **Problem.** Show square edge quotient is `S^1 x S^1`.
> **Setup.** Use exponentials in both coordinates.
> **Steps.**
> 1. Map `(x,y)` to `(exp(2 pi i x), exp(2 pi i y))`.
> 2. Check edge identifications.
> 3. Factor through the quotient, prove bijectivity, and use compact-Hausdorff to get a homeomorphism.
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

The common failure is starting with the desired familiar space instead of the construction given in the problem. Repair it by classifying the construction first: subspace, product, quotient, compactness/separation, metric, homotopy, or invariant.

## Practice Directions

- Build the construction map upstairs first.
- Check product or quotient hypotheses before compact-Hausdorff recognition.
- For obstruction problems, name the invariant and show it is preserved.
- For product/box problems, inspect the index set and basis shape.
- End each proof by stating exactly which hypotheses have been discharged.

## Replies

To the first objection: memorized models help only after the quotient, product, or invariant proof has identified them.

To the second objection: a diagram is not proof; the proof is the chain of induced maps, hypotheses, and preserved invariants.
