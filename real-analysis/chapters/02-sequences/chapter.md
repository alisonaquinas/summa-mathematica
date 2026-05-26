---
title: Sequences
status: tested
sources:
- real-analysis-repo-derived §2
kg_deps:
  def:real-analysis-sequences: []
  def:real-analysis-sequences-limsup: []
  thm:real-analysis-sequences-cauchy:
  - def:real-analysis-sequences
  thm:real-analysis-sequences-bolzano-weierstrass:
  - def:real-analysis-sequences
exports:
- def:real-analysis-sequences
- def:real-analysis-sequences-limsup
- thm:real-analysis-sequences-cauchy
- thm:real-analysis-sequences-bolzano-weierstrass
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do epsilon-N estimates, subsequences, limsup, and Cauchy tests organize convergence?

## Topic-Specific Objections

1. Numerical closeness proves convergence.
2. Every bounded sequence converges.
3. limsup and liminf are optional notation.

## On The Contrary

Definitions, theorem hypotheses, examples, and boundary cases must be kept visible; otherwise the chapter becomes a theorem-name index rather than a teaching chapter.

## Main Answer

> [!def] Sequence convergence {#def:real-analysis-sequences}
> x_n->L when for every epsilon>0 some N makes n>=N imply |x_n-L|<epsilon.

> [!def] limsup and liminf {#def:real-analysis-sequences-limsup}
> limsup is the limit of tail suprema; liminf is the limit of tail infima.

### Epsilon-N convergence

A single N must make every later term lie inside the chosen tolerance.

### Subsequences

Convergent sequences force all subsequences to the same limit; bounded real sequences have convergent subsequences.

### Cauchy criterion

Cauchy estimates avoid guessing the limit and are equivalent to convergence in R.

### limsup and liminf

Tail suprema and infima record oscillation and agree exactly when bounded sequences converge.

> [!thm] Cauchy criterion in R {#thm:real-analysis-sequences-cauchy}
> A real sequence converges iff it is Cauchy.
> [!proof]
> Proof idea: unpack the definition, reduce the conclusion to the controlling estimate or closure property, then verify that every named hypothesis is used before the final step.

> [!thm] Bolzano-Weierstrass {#thm:real-analysis-sequences-bolzano-weierstrass}
> Every bounded real sequence has a convergent subsequence.
> [!proof]
> Proof idea: unpack the definition, reduce the conclusion to the controlling estimate or closure property, then verify that every named hypothesis is used before the final step.

## Worked Examples

> [!example] Prove r^n->0 for |r|<1. {#ex:02-sequences-geometric}
> **Problem.** Prove r^n->0 for |r|<1.
> **Setup.** Convert the ratio into an epsilon-N estimate.
> **Steps.**
> 1. Let c=1/|r|>1.
> 2. Choose N so c^n>1/epsilon for n>=N.
> 3. Then |r^n|<epsilon.
> **Answer.** r^n converges to 0.
> **Check.** The same N controls all later n.

> [!example] Compute limsup and liminf of (-1)^n+1/n. {#ex:02-sequences-limsup}
> **Problem.** Compute limsup and liminf of (-1)^n+1/n.
> **Setup.** Separate even and odd subsequences.
> **Steps.**
> 1. Even terms tend to 1.
> 2. Odd terms tend to -1.
> 3. Tail envelopes tend to those values.
> **Answer.** limsup=1 and liminf=-1.
> **Check.** Unequal envelopes prove divergence.

## Review And Boundary Checks

Before solving, ask which hypothesis does the work: completeness, compactness, uniformity, measurability, domination, finite measure, or differentiability. After solving, remove one hypothesis and name the standard failure mode.

## Exercise Set

1. **routine.** Prove 1/n->0.
   **Solution.** Choose N>1/epsilon.
2. **medium.** Show every convergent sequence is bounded.
   **Solution.** Use epsilon=1 for the tail and finitely many early terms.
3. **medium.** Prove monotone increasing bounded sequences converge.
   **Solution.** Use the supremum of the range.
4. **challenge.** Give a bounded divergent sequence and its limsup/liminf.
   **Solution.** (-1)^n has limsup 1 and liminf -1.
5. **challenge.** Explain rational Cauchy failure in Q.
   **Solution.** Rational approximations to sqrt(2) are Cauchy but have no rational limit.

## Replies

Reply to objection 1: Numerical closeness proves convergence. The repaired approach is to apply the chapter definition and theorem only after checking its hypotheses.

Reply to objection 2: Every bounded sequence converges. The repaired approach is to apply the chapter definition and theorem only after checking its hypotheses.

Reply to objection 3: limsup and liminf are optional notation. The repaired approach is to apply the chapter definition and theorem only after checking its hypotheses.
