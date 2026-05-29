---
title: Maximal Functions
status: tested
sources:
  - harmonic-analysis-repo-derived ch.6
kg_deps:
  def:harmonic-analysis-maximal-functions: []
  thm:harmonic-analysis-maximal-functions-test:
    - def:harmonic-analysis-maximal-functions
    - 04-convolution
    - 05-l2-methods
exports:
  - def:harmonic-analysis-maximal-functions
  - thm:harmonic-analysis-maximal-functions-test
  - def:06-maximal-functions:1
  - def:06-maximal-functions:2
  - def:06-maximal-functions:3
  - def:06-maximal-functions:4
  - thm:06-maximal-functions:1
  - thm:06-maximal-functions:2
  - thm:06-maximal-functions:3
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can averages over all balls prove pointwise differentiation without assuming pointwise control?

## Objections

One objection says the familiar formula is enough. Another says theorem names can be used without restating their hypotheses. A third says endpoint cases, constants, and topology can be repaired after the computation.

## On The Contrary

Maximal functions convert local averaging questions into level-set estimates.

## Main Answer

> [!def] Maximal Functions {#def:harmonic-analysis-maximal-functions}
> This chapter studies Hardy-Littlewood maximal operators, centered and uncentered averages, covering lemmas, weak endpoint bounds, strong `Lp` bounds, and differentiation. The working object is not a bare formula; it is a formula plus domain, measure normalization, function space, and output type.

> [!thm] Maximal Functions Working Test {#thm:harmonic-analysis-maximal-functions-test}
> A solution in this chapter is valid when it identifies the object, applies a theorem with its real hypotheses, performs the estimate or computation, and returns an answer in the original variables.
> [!proof]
> The proof strategy is local to maximal functions: choose the correct representation, use the structural estimate, and check the endpoint or normalization before interpreting the result.

Source alignment: Murphy 6.3 supplies the modern maximal-function ladder; Katznelson III.2 supplies classical differentiation and covering discipline.

### Load-Bearing Objects

> [!def] Uncentered maximal function {#def:06-maximal-functions:1}
> `Mf(x)=sup_{B contains x} |B|^{-1} integral_B |f(y)| dy`.

> [!def] Centered maximal function {#def:06-maximal-functions:2}
> `M_c f(x)=sup_{r>0} |B(x,r)|^{-1} integral_{B(x,r)} |f|`; it is comparable to `M` up to dimensional constants.

> [!def] Weak type {#def:06-maximal-functions:3}
> `measure{x:Mf(x)>lambda}<=C_n||f||_1/lambda`; this is endpoint level-set control, not `L1` boundedness.

> [!def] Lebesgue point {#def:06-maximal-functions:4}
> A point where averages of `|f(y)-f(x)|` over shrinking balls tend to zero.

### Theorem Shelf

> [!thm] Weak `(1,1)` theorem {#thm:06-maximal-functions:1}
> For `f in L1(R^n)` and `lambda>0`, the bad set `{Mf>lambda}` has measure at most `C_n||f||_1/lambda`.

> [!thm] Strong `Lp` theorem {#thm:06-maximal-functions:2}
> For `1<p<=infinity`, `||Mf||_p<=C_{p,n}||f||_p`.

> [!thm] Differentiation theorem {#thm:06-maximal-functions:3}
> If `f` is locally integrable, averages over shrinking balls recover `f(x)` at almost every point.

### Proof Architecture

- For each bad point choose a ball whose average exceeds `lambda`; a Vitali selection gives disjoint balls whose fixed dilates cover the bad set.
- The average condition gives `lambda |B_j| < integral_{B_j}|f|`; summing disjoint balls controls total bad measure.
- Marcinkiewicz interpolation upgrades weak `(1,1)` plus `L_infinity` boundedness to strong `Lp`; differentiation follows by approximating `f` with a continuous compactly supported `g` and controlling `f-g` by `M`.

### Working Method

1. State the domain and normalization.
2. State the object class and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation, estimate, or limiting argument.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Estimate `M 1_[0,1](x)` for large `x>1`. {#ex:06-maximal-functions-indicator}
> **Problem.** Estimate `M 1_[0,1](x)` for large `x>1`.
>
> **Setup.** Intervals must reach `[0,1]`.
>
> **Steps.**
> 1. Captured mass is at most one.
> 2. Any useful interval has length comparable to `x`.
> 3. Choose an interval from `0` to `x` to get the matching lower scale.
>
> **Answer.** The maximal function decays like a constant times `1/x`.
>
> **Check.** A compactly supported function can have a maximal function with long tails.

> [!example] If `||f||_1=3`, bound `{Mf>10}`. {#ex:06-maximal-functions-weak}
> **Problem.** If `||f||_1=3`, bound `{Mf>10}`.
>
> **Setup.** Apply weak type `(1,1)`.
>
> **Steps.**
> 1. Set `lambda=10` in the weak `(1,1)` level-set estimate.
> 2. Insert the `L1` norm `||f||_1=3` into the numerator.
> 3. Keep the dimensional constant because it comes from the covering lemma, not from `f`.
>
> **Answer.** `measure{Mf>10}<=3C_n/10`.
>
> **Check.** This is weak endpoint control, not `L1` boundedness.

> [!example] Carry out the covering estimate for a finite bad family. {#ex:06-maximal-functions-covering}
> **Problem.** Carry out the covering estimate for a finite bad family.
>
> **Setup.** Assume selected disjoint balls `B_j` have averages above `lambda` and `5B_j` cover the bad set.
>
> **Steps.**
> 1. Bound bad measure by `sum |5B_j|`.
> 2. Use `|5B_j|=5^n|B_j|`.
> 3. Use `lambda |B_j|< integral_{B_j}|f|` and disjointness.
>
> **Answer.** `|E_lambda|<=5^n||f||_1/lambda`.
>
> **Check.** Constants vary with covering lemma, not with `f` or `lambda`.

> [!example] Explain the approximation step in differentiation. {#ex:06-maximal-functions-differentiation}
> **Problem.** Explain the approximation step in differentiation.
>
> **Setup.** Write `f=g+h` with `g` continuous and `||h||_1` small locally.
>
> **Steps.**
> 1. Averages of `g` converge by continuity.
> 2. Bad oscillation from `h` is bounded by `Mh`.
> 3. Weak type makes the bad set small.
>
> **Answer.** Almost every point is a Lebesgue point.
>
> **Check.** The proof is quantitative measure control, not pointwise domination by `|f|`.

## Solved Proof Practice

**Weak type from a finite covering.** Let `E_lambda={x:Mf(x)>lambda}` and suppose a finite Vitali selection gives disjoint balls `B_j` with `5B_j` covering `E_lambda`. Since each selected average exceeds `lambda`, `lambda |B_j| < integral_{B_j}|f|`. Therefore `|E_lambda| <= sum_j |5B_j| = 5^n sum_j |B_j| <= 5^n lambda^{-1} sum_j integral_{B_j}|f| <= 5^n lambda^{-1}||f||_1`. This proves the finite-family weak estimate; the full theorem follows by the standard finite approximation or outer-regular limiting step.

**Differentiation by approximation.** Write `f=g+h` with `g` continuous compactly supported and `||h||_1` small. Averages of `g` over shrinking balls converge to `g(x)` at every continuity point. The error is bounded by averages of `|h|`, and the set where the limsup error exceeds `eta` is controlled by `|{Mh>eta}| <= C||h||_1/eta`. Let `||h||_1 -> 0`; the exceptional measure tends to zero.

## Edge Cases And Repairs

The false inequality `Mf(x)<=|f(x)|` reverses the logic. `M` is a supremum over all radii, so distant mass and large intervals can matter.

## Verification Lab

- Choose centered or uncentered version.
- State `L1`, `Lp`, or local integrability hypotheses.
- Write the level set and `lambda`.
- Use covering before interpolation or differentiation.

## Practice Prompts

- Define centered and uncentered maximal functions and compare them.
- Prove the finite-family weak-type estimate from selected disjoint balls.
- Explain why weak `(1,1)` is not `L1` boundedness.
- Use approximation by continuous functions to outline the differentiation theorem.
- Diagnose the error: because balls shrink to `x`, `Mf(x)` only uses small balls.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the keyword is legal. Repair it by writing: `domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide whether they describe functions, norm limits, distributions, or operators. To the second: theorem names carry side conditions. To the third: endpoints and normalizations change the answer, so they must be fixed before computing.
