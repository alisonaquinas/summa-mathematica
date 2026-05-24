---
title: Separation Axioms
status: tested
sources:
  - topology-repo-derived section 1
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

Regular and normal require convention control. Some texts include `T1` in the word; others write `T3` and `T4` for the `T1` versions. Urysohn's lemma and Tietze extension theorem use normality.

Countability controls how much topology is captured by countable data. Metric spaces are first countable. Second countability implies Lindelof and supports many metrization theorems when paired with separation hypotheses.

### Theorem Tools

> [!thm] Separation Hierarchy {#thm:topology-separation-hierarchy}
> With common `T1` conventions, normal implies regular, regular implies Hausdorff, Hausdorff implies `T1`, and `T1` implies `T0`.
> [!proof]
> Each stronger axiom separates more complicated objects; singleton closedness supplies point cases.

> [!thm] Compact Hausdorff Normal {#thm:topology-compact-hausdorff-normal}
> Every compact Hausdorff space is normal.
> [!proof]
> Separate points from compact closed sets, then separate two compact closed sets finitely.

> [!thm] Second Countable Lindelof {#thm:topology-second-countable-lindelof}
> Every second-countable space is Lindelof.
> [!proof]
> Choose cover members indexed by countably many basis elements.

> [!thm] Urysohn And Tietze Placement {#thm:topology-urysohn-tietze-placement}
> Urysohn and Tietze require normality-type hypotheses.
> [!proof]
> They construct continuous functions from closed-set separation data.

> [!thm] Chapter Verification Test {#thm:topology-separation-axioms-test}
> A solution in this chapter is complete only after it names the topology or construction, states the governing definition, checks all hypotheses, performs the relevant open-set, cover, path, quotient, product, metric, or invariant test, and explains why the conclusion follows in this setting.
> [!proof]
> The named topology fixes the legal open sets. The definition supplies the test. Hypothesis checks prevent importing stronger metric, Hausdorff, compactness, or path assumptions. The final verification connects the computed test to the claimed conclusion.

### Worked Examples

> [!example] Sierpinski Tzero {#ex:sierpinski-tzero}
> **Problem.** Show Sierpinski is `T0` but not `T1`.
> **Setup.** Check open distinguishability and singleton closedness.
> **Steps.**
> 1. `{1}` distinguishes `1` from `0`.
> 2. `{1}` is not closed because `{0}` is not open.
> 3. So `T1` fails.
> **Answer.** It is `T0` not `T1`.
> **Check.** Minimal separation example.

> [!example] Cofinite T One Not Hausdorff {#ex:cofinite-t-one-not-hausdorff}
> **Problem.** Show infinite cofinite space is `T1` but not Hausdorff.
> **Setup.** Use finite complements.
> **Steps.**
> 1. Singletons are closed.
> 2. Any two nonempty opens have finite complements.
> 3. They must intersect.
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

The common failure is using a familiar theorem before its hypotheses have been checked. Repair it by naming the topology or construction, stating the exact theorem, and verifying each hypothesis before drawing the conclusion.

## Practice Directions

- Do the routine definition check first.
- Then prove one theorem using only the chapter hypotheses.
- Then build or diagnose a counterexample.
- Finish with the synthesis exercise, where at least two chapters interact.

## Replies

To the first objection: the familiar shortcut is valid only under its stated hypotheses.

To the second objection: the stronger conclusion needs extra structure; topology keeps those requirements explicit.
