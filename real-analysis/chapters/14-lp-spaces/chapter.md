---
title: Lp Spaces
status: tested
sources:
- real-analysis-repo-derived §14
kg_deps:
  def:real-analysis-lp-spaces: []
  def:real-analysis-lp-spaces-essential-supremum: []
  thm:real-analysis-lp-spaces-holder-minkowski:
  - def:real-analysis-lp-spaces
  thm:real-analysis-lp-spaces-completeness:
  - def:real-analysis-lp-spaces
exports:
- def:real-analysis-lp-spaces
- def:real-analysis-lp-spaces-essential-supremum
- thm:real-analysis-lp-spaces-holder-minkowski
- thm:real-analysis-lp-spaces-completeness
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do almost-everywhere equivalence, norms, Holder, Minkowski, and completeness define Lp spaces?

## Topic-Specific Objections

1. Norm zero means pointwise zero.
2. Holder and Minkowski ignore integrability hypotheses.
3. Lp convergence is pointwise convergence everywhere.

## On The Contrary

Definitions, theorem hypotheses, examples, and boundary cases must stay visible. This chapter teaches when a theorem is available and what fails when a hypothesis is missing.

## Main Answer

> [!def] Lp space {#def:real-analysis-lp-spaces}
> L^p consists of measurable functions with finite p-norm modulo equality almost everywhere.

> [!def] Essential supremum {#def:real-analysis-lp-spaces-essential-supremum}
> ||f||_infinity is the least M such that |f|<=M almost everywhere.

### Equivalence classes

Functions equal almost everywhere represent the same Lp element; null-set differences have norm zero.

### Norms

For 1<=p<infinity, ||f||_p=(int |f|^p)^(1/p). For p=infinity, use essential supremum.

### Inequalities

Holder controls products with conjugate exponents, and Minkowski gives the triangle inequality.

### Completeness

Lp is complete for 1<=p<=infinity. Norm convergence is not the same as pointwise convergence.

> [!thm] Holder and Minkowski {#thm:real-analysis-lp-spaces-holder-minkowski}
> Holder gives int |fg|<=||f||_p||g||_q; Minkowski gives ||f+g||_p<=||f||_p+||g||_p.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

> [!thm] Riesz-Fischer completeness {#thm:real-analysis-lp-spaces-completeness}
> For 1<=p<=infinity, L^p is complete.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

## Worked Examples

> [!example] Show 1_Q is the zero element of Lp on [0,1]. {#ex:14-lp-null}
> **Problem.** Show 1_Q is the zero element of Lp on [0,1].
> **Setup.** Use that Q is null.
> **Steps.**
> 1. int |1_Q|^p=0 for finite p.
> 2. 1_Q=0 almost everywhere.
> 3. Thus its equivalence class is zero.
> **Answer.** A nonzero pointwise function can be zero in Lp.
> **Check.** Lp equality is a.e. equality.

> [!example] On [0,1], show L^q subset L^p for q>p. {#ex:14-lp-inclusion}
> **Problem.** On [0,1], show L^q subset L^p for q>p.
> **Setup.** Use Holder and finite measure.
> **Steps.**
> 1. Write |f|^p times 1.
> 2. Apply Holder with exponent q/p.
> 3. The measure factor is finite.
> **Answer.** Finite measure gives the inclusion.
> **Check.** This can fail on infinite measure spaces.

## Review And Boundary Checks

Before applying a theorem, name the domain, codomain, convergence mode, boundedness, compactness, measurability, domination, differentiability, or finite-measure condition doing the work. Then remove one hypothesis and identify the failure mode.

## Exercise Set

1. **routine.** Prove ||cf||_p=|c|||f||_p.
   **Solution.** Pull |c|^p out of the integral.
2. **medium.** Show norm zero implies f=0 a.e.
   **Solution.** Use sets {|f|>1/n}.
3. **medium.** Use Holder to prove fg is integrable.
   **Solution.** Holder bounds int |fg| by finite norms.
4. **challenge.** Give an infinite-measure warning for Lq subset Lp.
   **Solution.** Finite-measure inclusions can fail on R.
5. **challenge.** Explain why completeness is about equivalence classes.
   **Solution.** The norm limit is an Lp class, not a chosen pointwise representative everywhere.

## Replies

Reply to objection 1: Norm zero means pointwise zero. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 2: Holder and Minkowski ignore integrability hypotheses. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 3: Lp convergence is pointwise convergence everywhere. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.
