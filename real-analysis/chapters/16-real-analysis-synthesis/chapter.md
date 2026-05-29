---
title: Real Analysis Synthesis
status: tested
sources:
- real-analysis-repo-derived §16
kg_deps:
  def:real-analysis-real-analysis-synthesis: []
  def:real-analysis-real-analysis-synthesis-mode: []
  def:real-analysis-real-analysis-synthesis-hypothesis: []
  def:real-analysis-real-analysis-synthesis-counterexample: []
  thm:real-analysis-real-analysis-synthesis-selection:
  - def:real-analysis-real-analysis-synthesis
  - def:real-analysis-real-analysis-synthesis-mode
  thm:real-analysis-real-analysis-synthesis-compactness:
  - def:real-analysis-real-analysis-synthesis
  - def:real-analysis-real-analysis-synthesis-mode
  thm:real-analysis-real-analysis-synthesis-integral:
  - def:real-analysis-real-analysis-synthesis
  - def:real-analysis-real-analysis-synthesis-mode
  thm:real-analysis-real-analysis-synthesis-lp:
  - def:real-analysis-real-analysis-synthesis
  - def:real-analysis-real-analysis-synthesis-mode
exports:
- def:real-analysis-real-analysis-synthesis
- def:real-analysis-real-analysis-synthesis-mode
- def:real-analysis-real-analysis-synthesis-hypothesis
- def:real-analysis-real-analysis-synthesis-counterexample
- thm:real-analysis-real-analysis-synthesis-selection
- thm:real-analysis-real-analysis-synthesis-compactness
- thm:real-analysis-real-analysis-synthesis-integral
- thm:real-analysis-real-analysis-synthesis-lp
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a solver choose among completeness, compactness, uniformity, measure, Lp, and convergence-theorem tools?

## Topic-Specific Objections

1. The right theorem is determined by the chapter name only.
2. Checking hypotheses is clerical rather than mathematical.
3. Counterexamples are separate from theorem use.

## On The Contrary

A replacement-quality chapter must show the proof route, the hypothesis ledger, the worked method, and the boundary failure. A theorem name alone is not instruction.

## Main Answer

> [!def] Theorem-selection workflow {#def:real-analysis-real-analysis-synthesis}
> A workflow that identifies object type, domain, convergence mode, size control, and target conclusion before choosing a theorem.

> [!def] Convergence-mode ledger {#def:real-analysis-real-analysis-synthesis-mode}
> A ledger that records whether convergence is pointwise, uniform, a.e., in measure, Lp, monotone, dominated, or Cauchy.

> [!def] Load-bearing hypothesis {#def:real-analysis-real-analysis-synthesis-hypothesis}
> A load-bearing hypothesis is a condition whose removal creates a known failure mode.

> [!def] Boundary counterexample {#def:real-analysis-real-analysis-synthesis-counterexample}
> A counterexample family tests whether the chosen theorem is being used beyond its hypotheses.

### First Diagnostic

Start every problem by classifying the object and conclusion. A set-size problem suggests measure. A global continuity problem suggests compactness or uniform convergence. A limit under an integral asks for convergence-theorem hypotheses.

### Hypothesis Ledger

Write a short ledger: domain, boundedness, compactness, completeness, measurability, convergence mode, domination, finite measure, differentiability. Missing ledger entries are where most false solutions begin.

### Counterexample Bank

Keep standard failures nearby: Q for incompleteness, x^n for pointwise-not-uniform convergence, 1_Q for Riemann failure, moving spikes for DCT failure, and infinite-measure examples for Lp inclusion failure.

### Capstone Method

A synthesis proof often uses several chapters: approximate by simple functions, pass through DCT, estimate with Holder, then use completeness. The method is to verify each transition rather than cite a chain of names.

### Proof Ladders

> [!thm] Selection principle {#thm:real-analysis-real-analysis-synthesis-selection}
> The proof route is determined by the target conclusion and the strongest verified hypothesis, not by surface resemblance.
> [!proof]
> 1. Name the object: sequence, function, set, integral, or Lp class.
> 2. Name the desired operation: pass a limit, prove existence, bound size, or preserve structure.
> 3. Match hypotheses to the theorem with the least extra baggage.
> 4. Before finalizing, remove one hypothesis and identify the standard failure family.

> [!thm] Compactness decision {#thm:real-analysis-real-analysis-synthesis-compactness}
> Use compactness when local information must become global or sequences need convergent subsequences.
> [!proof]
> 1. For extrema or uniform continuity, check compact domain plus continuity.
> 2. For subsequences, check boundedness in R or sequential compactness in metric spaces.
> 3. For fixed points, check completeness rather than compactness.
> 4. Use noncompact counterexamples to test the choice.

> [!thm] Integral-limit decision {#thm:real-analysis-real-analysis-synthesis-integral}
> Use MCT, Fatou, DCT, bounded convergence, or L1 convergence according to monotonicity, nonnegativity, domination, finite measure, or norm control.
> [!proof]
> 1. If functions increase nonnegatively, choose MCT.
> 2. If only nonnegativity remains, choose Fatou.
> 3. If a single integrable envelope exists, choose DCT.
> 4. If L1 norm goes to zero, use the direct norm estimate.

> [!thm] Lp decision {#thm:real-analysis-real-analysis-synthesis-lp}
> Use Holder for products, Minkowski for sums, finite-measure inclusion for p-to-q comparison, and completeness for limits of approximations.
> [!proof]
> 1. Translate pointwise functions to a.e. equivalence classes.
> 2. Choose the norm matching the desired estimate.
> 3. Check finite measure before asserting inclusions.
> 4. Use completeness only after proving the sequence is Cauchy in the Lp norm.

## Worked Examples

> [!example] Choose a theorem for int_0^1 x^n dx -> 0. {#ex:16-real-analysis-synthesis-1}
> **Problem.** Choose a theorem for int_0^1 x^n dx -> 0.
> **Setup.** Classify as limit under integral.
> **Steps.**
> 1. Pointwise a.e. convergence to 0 holds.
> 2. The functions are dominated by 1.
> 3. The domain has finite measure, so 1 is integrable.
> 4. DCT or bounded convergence applies.
> **Answer.** Use DCT/bounded convergence.
> **Check.** MCT is wrong because x^n decreases on (0,1).

> [!example] Choose a theorem for continuous f on [a,b] being uniformly continuous. {#ex:16-real-analysis-synthesis-2}
> **Problem.** Choose a theorem for continuous f on [a,b] being uniformly continuous.
> **Setup.** Local-to-global continuity problem.
> **Steps.**
> 1. The domain [a,b] is compact.
> 2. f is continuous.
> 3. The target is one delta for all points.
> 4. Heine-Cantor applies.
> **Answer.** Use compactness via Heine-Cantor.
> **Check.** On R, x^2 is the boundary failure.

> [!example] Handle an Lp product estimate. {#ex:16-real-analysis-synthesis-3}
> **Problem.** Handle an Lp product estimate.
> **Setup.** Target is integrability of fg.
> **Steps.**
> 1. Identify p and q with 1/p+1/q=1.
> 2. Check f in Lp and g in Lq.
> 3. Apply Holder.
> 4. Conclude fg in L1 with norm bound.
> **Answer.** Use Holder inequality.
> **Check.** Pointwise boundedness is not the relevant hypothesis.

> [!example] Diagnose moving spikes f_n=n 1_(0,1/n). {#ex:16-real-analysis-synthesis-4}
> **Problem.** Diagnose moving spikes f_n=n 1_(0,1/n).
> **Setup.** Test DCT hypotheses.
> **Steps.**
> 1. f_n -> 0 a.e.
> 2. Integrals stay equal to 1.
> 3. Any dominating g would need large values near 0 at infinitely many scales.
> 4. DCT cannot apply.
> **Answer.** Pointwise convergence does not justify exchanging limit and integral.
> **Check.** This is the standard domination failure.

## Theorem Selection And Boundary Checks

Before applying a theorem, record the object, domain, convergence mode, size bound, and target conclusion. Then remove one hypothesis and name the standard failure mode. If the failure mode matches the problem, the theorem has not been earned.

## Exercise Set

1. **routine.** Build a complete hypothesis ledger for applying the extreme value theorem.
   **Solution.** Record compact domain, continuity on that domain, and real-valued output. Then EVT gives both existence and attainment of maximum and minimum values.
2. **routine.** Build a complete hypothesis ledger for applying the dominated convergence theorem.
   **Solution.** Record measurability, almost-everywhere convergence, and a single integrable dominating function independent of n. Without the envelope, moving-spike examples can fail.
3. **medium.** Choose between MCT and DCT for increasing indicators 1_[0,1-1/n].
   **Solution.** MCT is direct; DCT also works on finite measure, but monotonicity is the sharper structure.
4. **medium.** Choose the correct theorem for a uniform limit of continuous functions.
   **Solution.** Use the uniform limit theorem. Verify every f_n is continuous on the same domain and that sup_x |f_n-f| tends to zero. Pointwise convergence alone is not enough because x^n on [0,1] gives a discontinuous pointwise limit.
5. **medium.** Identify the missing hypothesis in claiming L2 subset L1 on R.
   **Solution.** Finite measure is missing. On R, L2 does not automatically sit inside L1 because the constant function used in the Holder inclusion proof is not integrable.
6. **challenge.** Solve a capstone: prove int f_n g -> int f g when f_n -> f in Lp and g in Lq.
   **Solution.** Use Holder on |f_n-f||g|. The bound is |int (f_n-f)g| <= ||f_n-f||_p ||g||_q, and the first factor tends to 0.
7. **challenge.** Create a counterexample for pointwise convergence under integrals.
   **Solution.** Use moving spikes f_n=n 1_(0,1/n). They converge to 0 almost everywhere but have integral 1 for every n, so pointwise convergence is insufficient.
8. **challenge.** Design a proof route from simple approximation to Lp convergence.
   **Solution.** Approximate the measurable target by simple functions, estimate the Lp error of the approximation, then use completeness of Lp to pass from Cauchy approximants to an Lp limit.

## Replies

Reply to objection 1: The right theorem is determined by the chapter name only. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 2: Checking hypotheses is clerical rather than mathematical. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 3: Counterexamples are separate from theorem use. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.
