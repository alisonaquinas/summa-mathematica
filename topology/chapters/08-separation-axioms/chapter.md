---
title: Separation Axioms
status: tested
sources:
  - topology-repo-derived separation-axioms lane
kg_deps:
  def:topology-separation-axioms: []
  def:topology-tzero-tone:
    - def:topology-separation-axioms
  def:topology-hausdorff:
    - def:topology-separation-axioms
  def:topology-regular-normal:
    - def:topology-separation-axioms
  def:topology-countability:
    - def:topology-separation-axioms
  thm:topology-separation-hierarchy:
    - def:topology-separation-axioms
    - def:topology-tzero-tone
    - def:topology-hausdorff
    - def:topology-regular-normal
    - def:topology-countability
  thm:topology-compact-hausdorff-normal:
    - def:topology-separation-axioms
    - def:topology-tzero-tone
    - def:topology-hausdorff
    - def:topology-regular-normal
    - def:topology-countability
  thm:topology-second-countable-lindelof:
    - def:topology-separation-axioms
    - def:topology-tzero-tone
    - def:topology-hausdorff
    - def:topology-regular-normal
    - def:topology-countability
  thm:topology-urysohn-tietze-placement:
    - def:topology-separation-axioms
    - def:topology-tzero-tone
    - def:topology-hausdorff
    - def:topology-regular-normal
    - def:topology-countability
exports:
  - def:topology-separation-axioms
  - def:topology-tzero-tone
  - def:topology-hausdorff
  - def:topology-regular-normal
  - def:topology-countability
  - thm:topology-separation-hierarchy
  - thm:topology-compact-hausdorff-normal
  - thm:topology-second-countable-lindelof
  - thm:topology-urysohn-tietze-placement
  - thm:topology-separation-axioms-test

---
<!-- markdownlint-disable MD028 MD029 -->

## Question

Which hypotheses let topology separate points, closed sets, and neighborhoods?

## Objections

One objection says Hausdorff is the only separation axiom worth naming.

Another objection says normality and countability are decorative.

## On The Contrary

Separation and countability axioms are theorem hypotheses; removing them changes limits, compactness, metrization, and extension theorems.

## Main Answer

> [!def] Separation Axioms {#def:topology-separation-axioms}
> Axioms measuring how well open sets distinguish points and closed sets.

> [!def] T0 And T1 {#def:topology-tzero-tone}
> `T0` distinguishes points one way; `T1` makes singletons closed.

> [!def] Hausdorff {#def:topology-hausdorff}
> Distinct points have disjoint open neighborhoods.

> [!def] Regular And Normal {#def:topology-regular-normal}
> Regular separates points from closed sets; normal separates disjoint closed sets, with `T1` convention varying by text.

> [!def] Countability Axioms {#def:topology-countability}
> First countable has countable local bases; second countable has a countable basis; Lindelof has countable subcovers.

Separation axioms decide uniqueness of limits, closedness of compact subsets, and whether real-valued functions can separate closed sets. Sierpinski is `T0` but not `T1`. Infinite cofinite spaces are `T1` but not Hausdorff.

Regular and normal require convention control. This book uses the descriptive words without silently adding `T1`: regular means points and closed sets can be separated by disjoint neighborhoods, and normal means disjoint closed sets can be separated by disjoint neighborhoods. When a text writes `T3`, read "regular plus `T1`"; when it writes `T4`, read "normal plus `T1`." Urysohn's lemma and Tietze extension theorem use normality, usually in the `T1`/normal setting.

Convention table:

| Name | Separation demand | Common strengthened name |
| --- | --- | --- |
| `T0` | one point has a neighborhood missing the other | Kolmogorov |
| `T1` | each point has a neighborhood missing the other; singletons closed | Frechet in older usage |
| Hausdorff / `T2` | two points have disjoint neighborhoods | unique limits in Hausdorff spaces |
| regular | point and closed set separated by neighborhoods | `T3` when `T1` included |
| normal | disjoint closed sets separated by neighborhoods | `T4` when `T1` included |

Countability controls how much topology is captured by countable data. Metric spaces are first countable. Second countability implies Lindelof and supports many metrization theorems when paired with separation hypotheses.

When using advanced separation tools, state the input and output. Urysohn starts with disjoint closed sets `A` and `B` in a normal space and returns a continuous function with value `0` on `A` and `1` on `B`. Tietze starts with a closed subspace and a bounded continuous real-valued function on it, then extends the function to the whole normal space. These theorems are applications of normality, not replacements for proving normality.

### Theorem Tools

> [!thm] Separation Hierarchy {#thm:topology-separation-hierarchy}
> With common `T1` conventions, normal implies regular, regular implies Hausdorff, Hausdorff implies `T1`, and `T1` implies `T0`.
> [!proof]
> Each stronger axiom separates more complicated objects; singleton closedness supplies point cases.

> [!thm] Compact Hausdorff Normal {#thm:topology-compact-hausdorff-normal}
> Every compact Hausdorff space is normal.
> [!proof]
> First prove compact subsets of Hausdorff spaces are closed. For a point outside a compact closed set, separate the point from each set point and use compactness to choose finitely many neighborhoods. Then repeat with two disjoint closed subsets, using compactness of one closed subset inside the compact space.

> [!thm] Second Countable Lindelof {#thm:topology-second-countable-lindelof}
> Every second-countable space is Lindelof.
> [!proof]
> Choose cover members indexed by countably many basis elements.

> [!thm] Urysohn And Tietze Placement {#thm:topology-urysohn-tietze-placement}
> Urysohn and Tietze require normality-type hypotheses.
> [!proof]
> Urysohn turns separated closed sets into a continuous function with prescribed values `0` and `1`; Tietze extends bounded continuous functions from a closed subspace. Both are function-building consequences of normal closed-set separation, not consequences of Hausdorffness alone.

> [!thm] Separation Verification Test {#thm:topology-separation-axioms-test}
> A separation-axiom solution is complete only after it states the convention being used, identifies whether points, point-closed-set pairs, or closed-set pairs must be separated, and gives either the separating open neighborhoods or the counterexample blocking them.
> [!proof]
> The axioms differ by the objects they separate. Naming the convention prevents false hierarchy claims, and constructing the required neighborhoods verifies the exact axiom.

### Worked Examples

> [!example] Sierpinski Tzero {#ex:sierpinski-tzero}
> **Problem.** Show Sierpinski is `T0` but not `T1`.
> **Setup.** Check open distinguishability and singleton closedness.
> **Steps.**
> 1. `{1}` distinguishes `1` from `0`.
> 2. `{1}` is not closed because its complement `{0}` is not open.
> 3. So `T1` fails.
> **Answer.** It is `T0` not `T1`.
> **Check.** Minimal separation example.

> [!example] Cofinite T One Not Hausdorff {#ex:cofinite-t-one-not-hausdorff}
> **Problem.** Show infinite cofinite space is `T1` but not Hausdorff.
> **Setup.** Use finite complements.
> **Steps.**
> 1. Singletons are closed.
> 2. Any two nonempty opens have finite complements.
> 3. Their intersection has finite complement equal to the union of two finite sets, so it is nonempty.
> **Answer.** `T1` does not imply Hausdorff.
> **Check.** This blocks a common false implication.

> [!example] Second Countable Lindelof {#ex:second-countable-lindelof}
> **Problem.** Sketch second countable implies Lindelof.
> **Setup.** Use a countable basis.
> **Steps.**
> 1. For each basis element inside some cover member, choose one such member.
> 2. Only countably many choices occur.
> 3. Every point is covered by one chosen member.
> **Answer.** The space is Lindelof.
> **Check.** Basis data reduces the cover.

## Common Failure Mode

The common failure is mixing convention-dependent labels. Repair it by saying whether `T3` means regular plus `T1` and whether `T4` means normal plus `T1`.

## Practice Directions

- Translate numbered axioms into point/closed-set separation conditions.
- Prove one implication in the hierarchy.
- Give one counterexample blocking a converse.
- Use a countable basis to extract a countable subcover.
- Invoke Urysohn or Tietze only after normality and closed-set hypotheses are present.

## Replies

To the first objection: Hausdorff is not the whole hierarchy; weaker and stronger separation properties answer different problems.

To the second objection: normal-space theorems need normality, not merely Hausdorffness.
