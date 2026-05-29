---
title: Lp Spaces
status: tested
sources:
- real-analysis-repo-derived §14
kg_deps:
  def:real-analysis-lp-spaces: []
  def:real-analysis-lp-spaces-norm: []
  def:real-analysis-lp-spaces-essential-sup: []
  def:real-analysis-lp-spaces-finite-measure: []
  thm:real-analysis-lp-spaces-holder-minkowski:
  - def:real-analysis-lp-spaces
  - def:real-analysis-lp-spaces-norm
  thm:real-analysis-lp-spaces-complete:
  - def:real-analysis-lp-spaces
  - def:real-analysis-lp-spaces-norm
  thm:real-analysis-lp-spaces-norm-zero:
  - def:real-analysis-lp-spaces
  - def:real-analysis-lp-spaces-norm
  thm:real-analysis-lp-spaces-inclusion:
  - def:real-analysis-lp-spaces
  - def:real-analysis-lp-spaces-norm
exports:
- def:real-analysis-lp-spaces
- def:real-analysis-lp-spaces-norm
- def:real-analysis-lp-spaces-essential-sup
- def:real-analysis-lp-spaces-finite-measure
- thm:real-analysis-lp-spaces-holder-minkowski
- thm:real-analysis-lp-spaces-complete
- thm:real-analysis-lp-spaces-norm-zero
- thm:real-analysis-lp-spaces-inclusion
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do equivalence classes, p-norms, Holder, Minkowski, and completeness shape Lp spaces?

## Topic-Specific Objections

1. An Lp function is an ordinary pointwise function, not an equivalence class.
2. Norm zero means the formula is broken.
3. Holder and Minkowski are optional inequalities rather than structural tools.

## On The Contrary

A replacement-quality chapter must show the proof route, the hypothesis ledger, the worked method, and the boundary failure. A theorem name alone is not instruction.

## Main Answer

> [!def] Lp space {#def:real-analysis-lp-spaces}
> For 1 <= p < infinity, Lp consists of measurable functions with int |f|^p < infinity, identified up to almost-everywhere equality.

> [!def] Lp norm {#def:real-analysis-lp-spaces-norm}
> ||f||_p = (int |f|^p)^{1/p} on equivalence classes, so norm zero means f=0 almost everywhere.

> [!def] Essential supremum {#def:real-analysis-lp-spaces-essential-sup}
> ||f||_infty is the infimum of M such that |f| <= M almost everywhere.

> [!def] Finite-measure inclusion {#def:real-analysis-lp-spaces-finite-measure}
> On finite measure spaces, larger p-integrability controls smaller q-integrability for 1 <= q <= p.

### Equivalence Classes

Lp spaces identify functions that differ only on null sets. This is necessary because the norm cannot see null-set changes. Statements about point values must be translated into almost-everywhere statements.

### Norm And Essential Supremum

For finite p, size is measured by an integral of |f|^p. For p=infinity, size is measured by an almost-everywhere bound. Essential supremum ignores null spikes.

### Holder And Minkowski

Holder controls products and dual pairing. Minkowski is the triangle inequality for the Lp norm. Without these, Lp would be a set but not a useful normed vector space.

### Completeness

Completeness means every Lp-Cauchy approximation has an Lp limit. This is the bridge from integration to functional analysis and justifies solving problems by limits of approximations.

### Proof Ladders

> [!thm] Holder and Minkowski inequalities {#thm:real-analysis-lp-spaces-holder-minkowski}
> If 1/p+1/q=1, then int |fg| <= ||f||_p||g||_q, and ||f+g||_p <= ||f||_p+||g||_p.
> [!proof]
> 1. Prove Young's inequality for normalized nonnegative numbers.
> 2. Apply it pointwise to |f|/||f||_p and |g|/||g||_q, then integrate for Holder.
> 3. For Minkowski, write |f+g|^p <= |f||f+g|^{p-1}+|g||f+g|^{p-1}.
> 4. Apply Holder to the two terms and divide by the appropriate norm.

> [!thm] Riesz-Fischer completeness {#thm:real-analysis-lp-spaces-complete}
> Lp is complete for 1 <= p <= infinity.
> [!proof]
> 1. From a Cauchy sequence choose a subsequence whose successive norm gaps are summable.
> 2. The pointwise series of absolute increments has finite Lp norm by Minkowski.
> 3. This gives an almost-everywhere finite limit function.
> 4. The original sequence converges to that limit in Lp norm.

> [!thm] Norm-zero identification {#thm:real-analysis-lp-spaces-norm-zero}
> ||f||_p=0 iff f=0 almost everywhere.
> [!proof]
> 1. If f=0 a.e., the integral of |f|^p is 0.
> 2. If the integral is 0, sets {|f|>1/n} must have measure zero.
> 3. The set {|f|>0} is the countable union of those sets.
> 4. Thus f=0 outside a null set.

> [!thm] Finite measure inclusion {#thm:real-analysis-lp-spaces-inclusion}
> If mu(X)<infinity and 1 <= q <= p, then Lp subset Lq with ||f||_q <= mu(X)^{1/q-1/p}||f||_p.
> [!proof]
> 1. Apply Holder to |f|^q times 1.
> 2. Use conjugate exponents p/q and p/(p-q).
> 3. The integral of 1 contributes a power of mu(X).
> 4. Take q-th roots.

## Worked Examples

> [!example] Show 1_Q represents zero in Lp([0,1]). {#ex:14-lp-spaces-1}
> **Problem.** Show 1_Q represents zero in Lp([0,1]).
> **Setup.** Use a.e. equality.
> **Steps.**
> 1. Q cap [0,1] is null.
> 2. 1_Q=0 almost everywhere.
> 3. int |1_Q|^p = m(Q cap [0,1]) = 0.
> 4. Thus its Lp norm is 0.
> **Answer.** 1_Q is the zero Lp class.
> **Check.** Pointwise nonzero on a dense set can still be zero in Lp.

> [!example] Test x^{-alpha} in Lp(0,1). {#ex:14-lp-spaces-2}
> **Problem.** Test x^{-alpha} in Lp(0,1).
> **Setup.** Integrate |f|^p.
> **Steps.**
> 1. |x^{-alpha}|^p=x^{-alpha p}.
> 2. int_0^1 x^{-alpha p} dx converges iff alpha p < 1.
> 3. Thus f is in Lp iff alpha < 1/p.
> 4. At equality the integral diverges logarithmically.
> **Answer.** x^{-alpha} belongs to Lp(0,1) exactly when alpha < 1/p.
> **Check.** Endpoint singularities are measured by integrability.

> [!example] Use finite-measure inclusion on [0,1]. {#ex:14-lp-spaces-3}
> **Problem.** Use finite-measure inclusion on [0,1].
> **Setup.** Let q <= p.
> **Steps.**
> 1. The measure of [0,1] is 1.
> 2. The inclusion theorem gives ||f||_q <= ||f||_p.
> 3. Thus Lp([0,1]) subset Lq([0,1]).
> 4. The conclusion can fail on infinite measure spaces.
> **Answer.** Higher p controls lower q on [0,1].
> **Check.** Finite measure is load-bearing.

> [!example] Compute an essential supremum with a null spike. {#ex:14-lp-spaces-4}
> **Problem.** Compute an essential supremum with a null spike.
> **Setup.** Let f=0 except f(0)=100.
> **Steps.**
> 1. The set where |f|>0 is {0}.
> 2. {0} is null.
> 3. |f| <= 0 almost everywhere.
> 4. The essential supremum is 0.
> **Answer.** ||f||_infty=0.
> **Check.** Essential bounds ignore null sets.

## Theorem Selection And Boundary Checks

Before applying a theorem, record the object, domain, convergence mode, size bound, and target conclusion. Then remove one hypothesis and name the standard failure mode. If the failure mode matches the problem, the theorem has not been earned.

## Exercise Set

1. **routine.** Show that Lp norm zero implies the function is zero almost everywhere.
   **Solution.** If ||f||_p=0, then int |f|^p=0. Each set {|f|>1/n} must have measure zero, and {|f|>0} is their countable union, so f=0 almost everywhere.
2. **routine.** Compute the Lp norm of the indicator 1_[0,a] on the interval [0,1].
   **Solution.** The p-th power of the norm is int_0^1 1_[0,a] dx = a. Taking p-th roots gives ||1_[0,a]||_p = a^{1/p}.
3. **medium.** State Holder inequality with conjugate exponents and the required Lp memberships.
   **Solution.** If 1/p+1/q=1, f is in Lp, and g is in Lq, then int |fg| <= ||f||_p||g||_q. The inequality makes fg integrable.
4. **medium.** Use Holder inequality to prove the finite-measure Lp-to-Lq inclusion.
   **Solution.** Apply Holder to |f|^q times 1, using conjugate exponents p/q and p/(p-q). The integral of 1 contributes the finite-measure factor.
5. **medium.** Explain why Lp uses equivalence classes.
   **Solution.** Null-set changes have norm zero, so a pointwise function model would violate positive definiteness.
6. **challenge.** Outline the proof of Minkowski inequality from Holder inequality.
   **Solution.** For p>1, expand |f+g|^p as |f+g|^{p-1}|f+g| and bound by terms involving |f| and |g|. Holder controls each term, then divide by ||f+g||_p^{p-1}.
7. **challenge.** Give an infinite-measure counterexample to Lp subset Lq.
   **Solution.** On [1,infinity), power functions can belong to one Lp and not another depending on decay.
8. **challenge.** Outline the Riesz-Fischer completeness proof for Lp spaces.
   **Solution.** Choose a summable-gap subsequence, build an a.e. limit, then return to the full Cauchy sequence.

## Replies

Reply to objection 1: An Lp function is an ordinary pointwise function, not an equivalence class. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 2: Norm zero means the formula is broken. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 3: Holder and Minkowski are optional inequalities rather than structural tools. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.
