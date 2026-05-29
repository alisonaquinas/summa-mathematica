---
title: Sequences
status: tested
sources:
- real-analysis-repo-derived §2
kg_deps:
  def:real-analysis-sequences: []
  def:real-analysis-sequences-subsequence: []
  def:real-analysis-sequences-cauchy-def: []
  def:real-analysis-sequences-limsup-liminf: []
  thm:real-analysis-sequences-cauchy:
  - def:real-analysis-sequences
  - def:real-analysis-sequences-subsequence
  thm:real-analysis-sequences-monotone:
  - def:real-analysis-sequences
  - def:real-analysis-sequences-subsequence
  thm:real-analysis-sequences-bolzano:
  - def:real-analysis-sequences
  - def:real-analysis-sequences-subsequence
  thm:real-analysis-sequences-limsup:
  - def:real-analysis-sequences
  - def:real-analysis-sequences-subsequence
exports:
- def:real-analysis-sequences
- def:real-analysis-sequences-subsequence
- def:real-analysis-sequences-cauchy-def
- def:real-analysis-sequences-limsup-liminf
- thm:real-analysis-sequences-cauchy
- thm:real-analysis-sequences-monotone
- thm:real-analysis-sequences-bolzano
- thm:real-analysis-sequences-limsup
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do epsilon-N estimates, subsequences, and Cauchy behavior control numerical sequences?

## Topic-Specific Objections

1. Seeing many terms close to L proves convergence.
2. Every bounded sequence converges.
3. Cauchy is only another word for convergent.

## On The Contrary

A replacement-quality chapter must show the proof route, the hypothesis ledger, the worked method, and the boundary failure. A theorem name alone is not instruction.

## Main Answer

> [!def] Sequence convergence {#def:real-analysis-sequences}
> a_n -> L means for every epsilon > 0 there is N such that n >= N implies |a_n - L| < epsilon.

> [!def] Subsequence {#def:real-analysis-sequences-subsequence}
> A subsequence is a_{n_k} with n_1 < n_2 < ... and n_k tending to infinity.

> [!def] Cauchy sequence {#def:real-analysis-sequences-cauchy-def}
> A sequence is Cauchy when for every epsilon > 0 there is N such that m,n >= N imply |a_m - a_n| < epsilon.

> [!def] Limsup and liminf {#def:real-analysis-sequences-limsup-liminf}
> limsup a_n and liminf a_n are the limiting upper and lower envelopes of the tails of a sequence.

### Epsilon-N Structure

A convergence proof must turn an arbitrary epsilon into an index N. Estimates before N do not matter. The useful habit is to solve the inequality |a_n - L| < epsilon for n, then choose an integer N large enough.

### Subsequences

Subsequences test possible limits and expose nonconvergence. If two subsequences have different limits, the original sequence cannot converge. If every subsequence has a further subsequence converging to L, that often forces the full sequence to converge.

### Cauchy Reasoning

Cauchy proofs avoid guessing the limit. In R, completeness upgrades Cauchy behavior to convergence. In incomplete spaces this upgrade can fail, so the ambient space is part of the theorem.

### Limsup And Liminf

The limsup and liminf separate oscillation from tail size. They are built from tail suprema and infima, not from isolated early spikes. A sequence converges exactly when both envelopes agree at the same finite value.

### Proof Ladders

> [!thm] Cauchy criterion in R {#thm:real-analysis-sequences-cauchy}
> A real sequence converges iff it is Cauchy.
> [!proof]
> 1. Convergent implies Cauchy by the triangle inequality around the limit.
> 2. Cauchy sequences are bounded after one finite initial segment.
> 3. Bolzano-Weierstrass gives a convergent subsequence.
> 4. Cauchy closeness forces the whole sequence to follow that subsequential limit.

> [!thm] Monotone convergence theorem {#thm:real-analysis-sequences-monotone}
> A bounded monotone real sequence converges.
> [!proof]
> 1. Use completeness on the range to get a supremum or infimum.
> 2. Apply the supremum or infimum test with epsilon.
> 3. Use monotonicity to make the estimate persistent after one index.
> 4. Conclude epsilon-N convergence.

> [!thm] Bolzano-Weierstrass {#thm:real-analysis-sequences-bolzano}
> Every bounded real sequence has a convergent subsequence.
> [!proof]
> 1. Place the sequence in a closed bounded interval.
> 2. Bisect and keep a half containing infinitely many terms.
> 3. Repeat to get nested intervals with lengths tending to 0.
> 4. Pick indices increasing through the retained halves and use nested intervals for convergence.

> [!thm] Limsup subsequence test {#thm:real-analysis-sequences-limsup}
> A bounded sequence has subsequences converging to limsup and liminf, and every subsequential limit lies between them.
> [!proof]
> 1. Define tail suprema s_N = sup {a_n : n >= N}.
> 2. The sequence s_N is decreasing, so it converges to its infimum.
> 3. Choose terms nearly attaining s_N to build a subsequence.
> 4. Any subsequential limit cannot exceed every tail supremum or fall below every tail infimum.

## Worked Examples

> [!example] Prove 1/n -> 0. {#ex:02-sequences-1}
> **Problem.** Prove 1/n -> 0.
> **Setup.** Solve 1/n < epsilon.
> **Steps.**
> 1. Given epsilon > 0, choose N > 1/epsilon.
> 2. If n >= N, then 0 < 1/n <= 1/N < epsilon.
> 3. Thus |1/n - 0| < epsilon.
> **Answer.** The limit is 0.
> **Check.** N depends on epsilon, not on n.

> [!example] Show (-1)^n does not converge. {#ex:02-sequences-2}
> **Problem.** Show (-1)^n does not converge.
> **Setup.** Use two subsequences.
> **Steps.**
> 1. Even terms converge to 1.
> 2. Odd terms converge to -1.
> 3. A convergent sequence forces every subsequence to share its limit.
> **Answer.** The sequence diverges.
> **Check.** Boundedness alone is not convergence.

> [!example] Find limsup and liminf of (-1)^n + 1/n. {#ex:02-sequences-3}
> **Problem.** Find limsup and liminf of (-1)^n + 1/n.
> **Setup.** Track tail upper and lower behavior.
> **Steps.**
> 1. Even terms are 1 + 1/(2k), tending to 1.
> 2. Odd terms are -1 + 1/(2k-1), tending to -1.
> 3. No later tail can avoid both families.
> **Answer.** limsup = 1 and liminf = -1.
> **Check.** The small 1/n term does not remove oscillation.

> [!example] Prove a_n = n/(n+1) is Cauchy. {#ex:02-sequences-4}
> **Problem.** Prove a_n = n/(n+1) is Cauchy.
> **Setup.** It is enough to show convergence to 1.
> **Steps.**
> 1. Rewrite |n/(n+1)-1| = 1/(n+1).
> 2. Choose N > 2/epsilon.
> 3. For m,n >= N, triangle inequality gives |a_m-a_n| <= |a_m-1|+|a_n-1| < epsilon.
> **Answer.** The sequence is Cauchy.
> **Check.** Convergence in R implies Cauchy.

## Theorem Selection And Boundary Checks

Before applying a theorem, record the object, domain, convergence mode, size bound, and target conclusion. Then remove one hypothesis and name the standard failure mode. If the failure mode matches the problem, the theorem has not been earned.

## Exercise Set

1. **routine.** Prove 3 + 2/n converges to 3.
   **Solution.** Estimate |3+2/n-3| = 2/n and choose N > 2/epsilon.
2. **routine.** Show every convergent sequence is bounded.
   **Solution.** Put the tail in a unit ball around the limit and bound the finite initial segment separately.
3. **medium.** Prove uniqueness of limits for a real sequence using the epsilon definition.
   **Solution.** If L != M, use epsilon = |L-M|/3 and the triangle inequality contradiction.
4. **medium.** Show a sequence with two subsequential limits cannot converge.
   **Solution.** Every subsequence of a convergent sequence has the same limit.
5. **medium.** Prove bounded increasing sequences are Cauchy.
   **Solution.** Use convergence by monotone completeness, then convergent implies Cauchy.
6. **challenge.** Compute limsup and liminf of sin(n*pi/2).
   **Solution.** The values cycle through 1, 0, -1, 0, so limsup is 1 and liminf is -1.
7. **challenge.** Give a Cauchy sequence in Q that does not converge in Q.
   **Solution.** Use rational decimal truncations of sqrt(2); they are Cauchy in Q but have no rational limit.
8. **challenge.** Prove convergence iff limsup = liminf for a bounded sequence.
   **Solution.** Use tail sup/inf squeezing around their common value.

## Replies

Reply to objection 1: Seeing many terms close to L proves convergence. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 2: Every bounded sequence converges. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 3: Cauchy is only another word for convergent. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.
