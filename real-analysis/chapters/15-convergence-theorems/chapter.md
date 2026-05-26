---
title: Convergence Theorems
status: tested
sources:
- real-analysis-repo-derived §15
kg_deps:
  def:real-analysis-convergence-theorems: []
  def:real-analysis-convergence-theorems-domination: []
  thm:real-analysis-convergence-theorems-mct-fatou:
  - def:real-analysis-convergence-theorems
  thm:real-analysis-convergence-theorems-dct:
  - def:real-analysis-convergence-theorems
exports:
- def:real-analysis-convergence-theorems
- def:real-analysis-convergence-theorems-domination
- thm:real-analysis-convergence-theorems-mct-fatou
- thm:real-analysis-convergence-theorems-dct
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When do limits pass through Lebesgue integrals, and which theorem matches which hypothesis?

## Topic-Specific Objections

1. Pointwise convergence alone implies integral convergence.
2. Fatou is an equality theorem.
3. DCT works with nonintegrable dominators.

## On The Contrary

Definitions, theorem hypotheses, examples, and boundary cases must stay visible. This chapter teaches when a theorem is available and what fails when a hypothesis is missing.

## Main Answer

> [!def] Integral convergence problem {#def:real-analysis-convergence-theorems}
> The question is when f_n->f implies int f_n->int f; hypotheses decide the answer.

> [!def] Dominating function {#def:real-analysis-convergence-theorems-domination}
> A dominating function g is integrable and satisfies |f_n|<=g almost everywhere for all n.

### MCT

Monotone convergence applies to nonnegative measurable f_n increasing pointwise to f and allows infinite limits.

### Fatou

Fatou gives int liminf f_n <= liminf int f_n for nonnegative functions; equality can fail.

### DCT

Dominated convergence requires a.e. convergence plus an integrable g with |f_n|<=g.

### Counterexample selection

Spikes and moving bumps show which hypothesis is missing: monotonicity, domination, or nonnegativity.

> [!thm] MCT and Fatou {#thm:real-analysis-convergence-theorems-mct-fatou}
> If 0<=f_n increases to f, integrals increase to int f. If f_n>=0, int liminf f_n <= liminf int f_n.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

> [!thm] Dominated convergence theorem {#thm:real-analysis-convergence-theorems-dct}
> If f_n->f a.e. and |f_n|<=g with g integrable, then int |f_n-f|->0 and int f_n->int f.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

## Worked Examples

> [!example] Apply MCT to 1_[0,n] on [0,infinity). {#ex:15-convergence-mct}
> **Problem.** Apply MCT to 1_[0,n] on [0,infinity).
> **Setup.** Check monotone nonnegative convergence.
> **Steps.**
> 1. The sequence increases to 1.
> 2. The integrals are n.
> 3. The limit integral is infinity.
> **Answer.** MCT gives n->infinity.
> **Check.** Infinite values are allowed.

> [!example] Show pointwise convergence need not imply integral convergence. {#ex:15-convergence-spike}
> **Problem.** Show pointwise convergence need not imply integral convergence.
> **Setup.** Use f_n=n1_(0,1/n).
> **Steps.**
> 1. f_n->0 pointwise a.e.
> 2. Each integral equals 1.
> 3. No integrable dominator exists.
> **Answer.** The integrals do not converge to 0.
> **Check.** DCT hypothesis is missing.

## Review And Boundary Checks

Before applying a theorem, name the domain, codomain, convergence mode, boundedness, compactness, measurability, domination, differentiability, or finite-measure condition doing the work. Then remove one hypothesis and identify the failure mode.

## Exercise Set

1. **routine.** State DCT hypotheses.
   **Solution.** Measurable functions, a.e. convergence, and an integrable dominating function.
2. **medium.** Use MCT for min(f,n) when f>=0.
   **Solution.** The truncations increase to f.
3. **medium.** Give strict Fatou example.
   **Solution.** Use n1_(0,1/n).
4. **challenge.** Why cannot g=1/x dominate on (0,1) for DCT?
   **Solution.** It is not integrable.
5. **challenge.** Compare a.e. convergence and L1 convergence in DCT.
   **Solution.** DCT upgrades a.e. convergence under domination to L1 convergence.

## Replies

Reply to objection 1: Pointwise convergence alone implies integral convergence. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 2: Fatou is an equality theorem. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 3: DCT works with nonintegrable dominators. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.
