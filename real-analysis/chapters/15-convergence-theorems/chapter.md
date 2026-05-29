---
title: Convergence Theorems
status: tested
sources:
- real-analysis-repo-derived §15
kg_deps:
  def:real-analysis-convergence-theorems: []
  def:real-analysis-convergence-theorems-monotone: []
  def:real-analysis-convergence-theorems-domination: []
  def:real-analysis-convergence-theorems-fatou: []
  thm:real-analysis-convergence-theorems-mct-fatou:
  - def:real-analysis-convergence-theorems
  - def:real-analysis-convergence-theorems-monotone
  thm:real-analysis-convergence-theorems-dct:
  - def:real-analysis-convergence-theorems
  - def:real-analysis-convergence-theorems-monotone
  thm:real-analysis-convergence-theorems-bounded:
  - def:real-analysis-convergence-theorems
  - def:real-analysis-convergence-theorems-monotone
  thm:real-analysis-convergence-theorems-l1:
  - def:real-analysis-convergence-theorems
  - def:real-analysis-convergence-theorems-monotone
exports:
- def:real-analysis-convergence-theorems
- def:real-analysis-convergence-theorems-monotone
- def:real-analysis-convergence-theorems-domination
- def:real-analysis-convergence-theorems-fatou
- thm:real-analysis-convergence-theorems-mct-fatou
- thm:real-analysis-convergence-theorems-dct
- thm:real-analysis-convergence-theorems-bounded
- thm:real-analysis-convergence-theorems-l1
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When may limits pass through Lebesgue integrals, and which hypothesis does the work?

## Topic-Specific Objections

1. Pointwise convergence alone permits exchanging limit and integral.
2. Fatou's lemma is the same as dominated convergence.
3. Domination can be checked by the limiting function.

## On The Contrary

A replacement-quality chapter must show the proof route, the hypothesis ledger, the worked method, and the boundary failure. A theorem name alone is not instruction.

## Main Answer

> [!def] Integral-limit problem {#def:real-analysis-convergence-theorems}
> The central question is whether int lim f_n equals lim int f_n, and which convergence and boundedness hypotheses justify it.

> [!def] Monotone sequence {#def:real-analysis-convergence-theorems-monotone}
> A nonnegative sequence f_n is monotone increasing when 0 <= f_n <= f_{n+1} pointwise almost everywhere.

> [!def] Domination {#def:real-analysis-convergence-theorems-domination}
> A sequence is dominated when |f_n| <= g almost everywhere for one integrable g independent of n.

> [!def] Fatou lower bound {#def:real-analysis-convergence-theorems-fatou}
> Fatou's lemma compares int liminf f_n with liminf int f_n for nonnegative measurable functions.

### The Selection Problem

Limit-integral exchange is not one theorem. Monotone convergence uses increasing nonnegative structure. Fatou gives a one-sided lower-semicontinuity statement. Dominated convergence uses one integrable envelope. L1 convergence uses norm control.

### MCT

MCT allows infinite limits and infinite integral values. It is built for increasing approximations such as simple-function constructions and expanding domains.

### Fatou

Fatou is the fallback when only nonnegativity is known. It usually gives an inequality, not equality. It detects lost mass in moving-spike examples.

### DCT And Counterexamples

DCT is the main equality theorem, but domination must be uniform in n and integrable. Moving spikes and escaping mass show why pointwise convergence alone is too weak.

### Proof Ladders

> [!thm] MCT and Fatou {#thm:real-analysis-convergence-theorems-mct-fatou}
> If 0 <= f_n increases to f, then int f_n -> int f; for f_n >= 0, int liminf f_n <= liminf int f_n.
> [!proof]
> 1. MCT follows from the definition of the nonnegative integral and simple approximation from below.
> 2. For Fatou, set g_n=inf_{k>=n} f_k.
> 3. Then g_n increases to liminf f_n.
> 4. Apply MCT to g_n and use g_n <= f_k for all k>=n.

> [!thm] Dominated convergence theorem {#thm:real-analysis-convergence-theorems-dct}
> If f_n -> f a.e. and |f_n| <= g for one integrable g, then f is integrable and int f_n -> int f.
> [!proof]
> 1. The a.e. limit satisfies |f| <= g.
> 2. Apply Fatou to nonnegative functions g+f_n and g-f_n.
> 3. These inequalities bound limsup and liminf of int f_n by int f.
> 4. The squeeze gives convergence of integrals.

> [!thm] Bounded convergence theorem {#thm:real-analysis-convergence-theorems-bounded}
> On finite measure spaces, a.e. convergence plus a uniform bound by M implies integral convergence.
> [!proof]
> 1. Use domination by the constant function M.
> 2. The constant is integrable because the measure space is finite.
> 3. Apply DCT.
> 4. The finite-measure condition is exactly what makes M integrable.

> [!thm] L1 convergence implication {#thm:real-analysis-convergence-theorems-l1}
> If ||f_n-f||_1 -> 0, then int f_n -> int f.
> [!proof]
> 1. Write |int f_n - int f| <= int |f_n-f|.
> 2. The right side is the L1 norm.
> 3. Norm convergence makes it tend to zero.
> 4. No pointwise convergence is needed for this conclusion.

## Worked Examples

> [!example] Apply MCT to f_n=1_[0,1-1/n]. {#ex:15-convergence-theorems-1}
> **Problem.** Apply MCT to f_n=1_[0,1-1/n].
> **Setup.** The functions increase to 1_[0,1).
> **Steps.**
> 1. 0 <= f_n <= f_{n+1}.
> 2. The pointwise limit is 1_[0,1).
> 3. int f_n = 1-1/n.
> 4. MCT gives int limit = lim int f_n = 1.
> **Answer.** The limit integral is 1.
> **Check.** Monotonicity does the work.

> [!example] Use DCT for f_n(x)=x^n on [0,1]. {#ex:15-convergence-theorems-2}
> **Problem.** Use DCT for f_n(x)=x^n on [0,1].
> **Setup.** Find an integrable dominating function.
> **Steps.**
> 1. x^n -> 0 for x in [0,1) and equals 1 at x=1.
> 2. The a.e. limit is 0.
> 3. 0 <= x^n <= 1.
> 4. The constant 1 is integrable on [0,1].
> **Answer.** int_0^1 x^n dx -> 0.
> **Check.** Point x=1 is null, and domination is integrable.

> [!example] Moving spike counterexample. {#ex:15-convergence-theorems-3}
> **Problem.** Moving spike counterexample.
> **Setup.** Let f_n=n 1_(0,1/n).
> **Steps.**
> 1. f_n -> 0 almost everywhere.
> 2. int f_n = 1 for every n.
> 3. No integrable dominating function exists.
> 4. The integral limit is not the integral of the pointwise limit.
> **Answer.** Pointwise convergence alone fails.
> **Check.** The spike keeps mass while moving into a small set.

> [!example] Use Fatou on arbitrary nonnegative f_n. {#ex:15-convergence-theorems-4}
> **Problem.** Use Fatou on arbitrary nonnegative f_n.
> **Setup.** Extract the safe inequality.
> **Steps.**
> 1. Define h=liminf f_n.
> 2. Fatou says int h <= liminf int f_n.
> 3. Equality is not promised.
> 4. Use it when monotone or dominated hypotheses are absent.
> **Answer.** Fatou gives a lower bound.
> **Check.** It is not DCT.

## Theorem Selection And Boundary Checks

Before applying a theorem, record the object, domain, convergence mode, size bound, and target conclusion. Then remove one hypothesis and name the standard failure mode. If the failure mode matches the problem, the theorem has not been earned.

## Exercise Set

1. **routine.** State MCT with all sign and monotonicity hypotheses.
   **Solution.** Require measurable nonnegative functions f_n with f_n increasing pointwise almost everywhere to f. Then monotone convergence gives int f_n increasing to int f, possibly infinity.
2. **routine.** State the dominated convergence theorem with domination independent of n.
   **Solution.** Require f_n -> f almost everywhere and one integrable function g such that |f_n| <= g for every n. The same g must dominate the whole sequence.
3. **medium.** Apply bounded convergence on a finite measure space using DCT.
   **Solution.** If |f_n| <= M and the measure space has finite measure, then the constant M is integrable. Dominated convergence applies with g=M.
4. **medium.** Explain why bounded convergence can fail on infinite measure spaces.
   **Solution.** The constant bound may not be integrable.
5. **medium.** Compute the integral of the moving spike n 1_(0,1/n) and interpret it.
   **Solution.** The integral equals n times the length of (0,1/n), hence n*(1/n)=1. Since the pointwise a.e. limit is 0, this shows pointwise convergence alone does not pass through integrals.
6. **challenge.** Prove Fatou's lemma from the monotone convergence theorem.
   **Solution.** Set g_n=inf_{k>=n} f_k. Then g_n increases to liminf f_n, so MCT applies to g_n; since g_n <= f_k for k>=n, the integral inequality follows.
7. **challenge.** Prove the dominated convergence theorem from Fatou's lemma.
   **Solution.** Apply Fatou to g+f_n and g-f_n, both nonnegative because |f_n| <= g. The two inequalities squeeze limsup and liminf of int f_n to int f.
8. **challenge.** Distinguish a.e. convergence, L1 convergence, and convergence in measure by examples.
   **Solution.** Moving spikes separate a.e. convergence from integral convergence; shrinking supports can give convergence in measure; L1 convergence requires the integral of |f_n-f| to tend to 0.

## Replies

Reply to objection 1: Pointwise convergence alone permits exchanging limit and integral. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 2: Fatou's lemma is the same as dominated convergence. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 3: Domination can be checked by the limiting function. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.
