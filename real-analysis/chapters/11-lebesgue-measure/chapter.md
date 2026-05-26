---
title: Lebesgue Measure
status: tested
sources:
- real-analysis-repo-derived §11
kg_deps:
  def:real-analysis-lebesgue-measure: []
  def:real-analysis-lebesgue-measure-caratheodory: []
  thm:real-analysis-lebesgue-measure-sigma:
  - def:real-analysis-lebesgue-measure
  thm:real-analysis-lebesgue-measure-properties:
  - def:real-analysis-lebesgue-measure
exports:
- def:real-analysis-lebesgue-measure
- def:real-analysis-lebesgue-measure-caratheodory
- thm:real-analysis-lebesgue-measure-sigma
- thm:real-analysis-lebesgue-measure-properties
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How is Lebesgue measure built from outer covers and Caratheodory measurability?

## Topic-Specific Objections

1. Outer measure is additive on all subsets.
2. Every subset of R is safely measurable.
3. Borel and Lebesgue measurable mean the same thing.

## On The Contrary

Definitions, theorem hypotheses, examples, and boundary cases must stay visible. This chapter teaches when a theorem is available and what fails when a hypothesis is missing.

## Main Answer

> [!def] Lebesgue outer measure {#def:real-analysis-lebesgue-measure}
> m*(E) is the infimum of sums of interval lengths over countable interval covers of E.

> [!def] Caratheodory measurable set {#def:real-analysis-lebesgue-measure-caratheodory}
> E is measurable when m*(A)=m*(A cap E)+m*(A\E) for every A subset R.

### Outer measure

For E subset R, m*(E) is the infimum of total lengths of countable interval covers. This gives monotonicity and countable subadditivity before measurability is introduced.

### Caratheodory criterion

E is measurable when every test set A splits exactly: m*(A)=m*(A cap E)+m*(A\E). This is the gate from outer measure to countable additivity.

### Borel sets and completion

Intervals are measurable, hence Borel sets are measurable. Lebesgue measurable sets also include subsets of null measurable sets.

### Nonmeasurable boundary

Nonmeasurable sets are a boundary of the theory. This chapter records the boundary without importing restricted source prose.

> [!thm] Measurable sets form a complete sigma-algebra {#thm:real-analysis-lebesgue-measure-sigma}
> Lebesgue measurable sets are closed under complements and countable unions and contain all subsets of null measurable sets.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

> [!thm] Measure properties {#thm:real-analysis-lebesgue-measure-properties}
> Lebesgue measure is countably additive on disjoint measurable sets, translation invariant, and agrees with interval length.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

## Worked Examples

> [!example] Prove countable subsets of R have measure zero. {#ex:11-measure-countable}
> **Problem.** Prove countable subsets of R have measure zero.
> **Setup.** Use interval covers with summable lengths.
> **Steps.**
> 1. Enumerate E as x_n.
> 2. Cover x_n by an interval of length epsilon/2^n.
> 3. The total cover length is at most epsilon.
> **Answer.** m*(E)=0, so E is null.
> **Check.** The proof uses covers, not density.

> [!example] Explain why open subsets of R are measurable. {#ex:11-measure-open}
> **Problem.** Explain why open subsets of R are measurable.
> **Setup.** Use interval structure and sigma closure.
> **Steps.**
> 1. Open subsets of R decompose into countably many disjoint open intervals.
> 2. Intervals are measurable.
> 3. Countable unions of measurable sets are measurable.
> **Answer.** Open sets, hence Borel sets, are measurable.
> **Check.** This separates Borel generation from Lebesgue completion.

## Review And Boundary Checks

Before applying a theorem, name the domain, codomain, convergence mode, boundedness, compactness, measurability, domination, differentiability, or finite-measure condition doing the work. Then remove one hypothesis and identify the failure mode.

## Exercise Set

1. **routine.** Show m*(empty set)=0.
   **Solution.** The empty cover has total length 0 and outer measure is nonnegative.
2. **medium.** Prove monotonicity of outer measure.
   **Solution.** Every cover of B covers A when A subset B.
3. **medium.** Prove countable subadditivity of outer measure.
   **Solution.** Combine nearly optimal covers with epsilon/2^n errors.
4. **challenge.** Explain why finite outer measure does not imply Caratheodory measurability.
   **Solution.** A number from covers does not guarantee exact splitting of every test set.
5. **challenge.** State the Borel/Lebesgue distinction.
   **Solution.** Lebesgue sets complete Borel measure by adding subsets of null Borel sets.

## Replies

Reply to objection 1: Outer measure is additive on all subsets. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 2: Every subset of R is safely measurable. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 3: Borel and Lebesgue measurable mean the same thing. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.
