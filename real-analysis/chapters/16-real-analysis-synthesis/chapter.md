---
title: Real Analysis Synthesis
status: tested
sources:
- real-analysis-repo-derived §16
kg_deps:
  def:real-analysis-real-analysis-synthesis: []
  def:real-analysis-real-analysis-synthesis-convergence-map: []
  thm:real-analysis-real-analysis-synthesis-selection:
  - def:real-analysis-real-analysis-synthesis
  thm:real-analysis-real-analysis-synthesis-diagnostics:
  - def:real-analysis-real-analysis-synthesis
exports:
- def:real-analysis-real-analysis-synthesis
- def:real-analysis-real-analysis-synthesis-convergence-map
- thm:real-analysis-real-analysis-synthesis-selection
- thm:real-analysis-real-analysis-synthesis-diagnostics
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner choose among completeness, compactness, uniform convergence, integration, and measure tools?

## Topic-Specific Objections

1. A familiar conclusion justifies theorem use.
2. All convergence modes behave alike.
3. Measure tools replace earlier analysis instead of extending it.

## On The Contrary

Definitions, theorem hypotheses, examples, and boundary cases must stay visible. This chapter teaches when a theorem is available and what fails when a hypothesis is missing.

## Main Answer

> [!def] Theorem-selection workflow {#def:real-analysis-real-analysis-synthesis}
> A synthesis proof names the object, hypotheses, convergence mode, intended conclusion, and boundary failure.

> [!def] Convergence map {#def:real-analysis-real-analysis-synthesis-convergence-map}
> Different convergence modes answer different questions and cannot be substituted without a theorem.

### Completeness vs compactness

Completeness solves Cauchy and fixed-point questions; compactness gives subsequences, extrema, and uniform continuity.

### Convergence modes

Pointwise, uniform, a.e., in measure, and Lp convergence preserve different structures.

### Riemann vs Lebesgue

Riemann integration uses partition oscillation; Lebesgue integration uses measurable sets and null-set stability.

### Workflow

State object, topology or sigma-algebra, convergence mode, hypotheses, conclusion, and a counterexample for a missing hypothesis.

> [!thm] Selection principle {#thm:real-analysis-real-analysis-synthesis-selection}
> Use completeness for Cauchy tasks, compactness for extrema/subsequences, uniform convergence for continuity/integral preservation, and MCT/Fatou/DCT for Lebesgue limits.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

> [!thm] Wrong-theorem diagnostic {#thm:real-analysis-real-analysis-synthesis-diagnostics}
> If a named hypothesis fails, strengthen assumptions, weaken the conclusion, or give a counterexample.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

## Worked Examples

> [!example] Justify exchanging int_0^1 and sum x^n/2^n. {#ex:16-synthesis-series}
> **Problem.** Justify exchanging int_0^1 and sum x^n/2^n.
> **Setup.** Use M-test then uniform integral interchange.
> **Steps.**
> 1. |x^n/2^n|<=1/2^n.
> 2. The M-test gives uniform convergence.
> 3. Uniform convergence on [0,1] permits integration term by term.
> **Answer.** The exchange is valid.
> **Check.** The selected tool is uniform convergence.

> [!example] Diagnose false claim: pointwise f_n->0 implies int f_n->0. {#ex:16-synthesis-spike}
> **Problem.** Diagnose false claim: pointwise f_n->0 implies int f_n->0.
> **Setup.** Use spike functions.
> **Steps.**
> 1. Let f_n=n1_(0,1/n).
> 2. Then f_n->0 pointwise a.e.
> 3. But int f_n=1.
> **Answer.** Pointwise convergence alone is insufficient.
> **Check.** DCT lacks an integrable dominator.

## Review And Boundary Checks

Before applying a theorem, name the domain, codomain, convergence mode, boundedness, compactness, measurability, domination, differentiability, or finite-measure condition doing the work. Then remove one hypothesis and identify the failure mode.

## Exercise Set

1. **routine.** Choose the theorem for a Cauchy real sequence.
   **Solution.** Use completeness of R.
2. **medium.** Choose the theorem for maximum of continuous f on [a,b].
   **Solution.** Use EVT on compact interval.
3. **medium.** Choose the theorem for continuous f_n converging uniformly.
   **Solution.** Use uniform limit theorem.
4. **challenge.** List failed convergence theorems for n1_(0,1/n).
   **Solution.** MCT not monotone; DCT lacks dominator; Fatou gives only an inequality.
5. **challenge.** Build a limit-through-integral checklist.
   **Solution.** Check nonnegativity/monotonicity for MCT, domination for DCT, or L1 convergence directly.

## Replies

Reply to objection 1: A familiar conclusion justifies theorem use. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 2: All convergence modes behave alike. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 3: Measure tools replace earlier analysis instead of extending it. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.
