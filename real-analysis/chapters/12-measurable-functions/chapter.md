---
title: Measurable Functions
status: tested
sources:
- real-analysis-repo-derived §12
kg_deps:
  def:real-analysis-measurable-functions: []
  def:real-analysis-measurable-functions-simple: []
  thm:real-analysis-measurable-functions-closure:
  - def:real-analysis-measurable-functions
  thm:real-analysis-measurable-functions-approximation:
  - def:real-analysis-measurable-functions
exports:
- def:real-analysis-measurable-functions
- def:real-analysis-measurable-functions-simple
- thm:real-analysis-measurable-functions-closure
- thm:real-analysis-measurable-functions-approximation
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do preimage tests and simple functions make functions compatible with measure?

## Topic-Specific Objections

1. Measurability is continuity.
2. Testing one level set is enough.
3. Changing a function on a null set changes its measure-theoretic role.

## On The Contrary

Definitions, theorem hypotheses, examples, and boundary cases must stay visible. This chapter teaches when a theorem is available and what fails when a hypothesis is missing.

## Main Answer

> [!def] Measurable function {#def:real-analysis-measurable-functions}
> f:X->Rbar is measurable when preimages of Borel sets, equivalently ray preimages, are measurable.

> [!def] Simple function {#def:real-analysis-measurable-functions-simple}
> A simple function is a finite linear combination of indicators of measurable sets.

### Preimage criteria

A real-valued f is measurable when Borel preimages are measurable; it suffices to test ray preimages such as {f>a} for every a.

### Closure operations

Measurable functions are closed under algebraic operations, countable suprema and infima, and pointwise limits when undefined expressions are avoided.

### Simple approximation

Simple functions are finite sums of constants times indicators of measurable sets. Nonnegative measurable functions are increasing limits of simple functions.

### Almost everywhere

A property holding outside a null set is enough for integration and Lp theory; a.e. equality becomes the correct equivalence relation.

> [!thm] Closure under limits and algebra {#thm:real-analysis-measurable-functions-closure}
> Measurable functions are closed under sums, products, pointwise suprema, infima, and limits where the operations are defined.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

> [!thm] Simple approximation theorem {#thm:real-analysis-measurable-functions-approximation}
> Every nonnegative measurable function is the pointwise increasing limit of nonnegative simple functions.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

## Worked Examples

> [!example] Show 1_E is measurable iff E is measurable. {#ex:12-measurable-indicator}
> **Problem.** Show 1_E is measurable iff E is measurable.
> **Setup.** Compute ray preimages.
> **Steps.**
> 1. If E is measurable, ray preimages are E, X, or empty.
> 2. If 1_E is measurable, E={1_E>1/2}.
> 3. Thus the conditions are equivalent.
> **Answer.** Indicators translate set measurability into function measurability.
> **Check.** This is the set-function bridge.

> [!example] Show pointwise limits of measurable functions are measurable. {#ex:12-measurable-limit}
> **Problem.** Show pointwise limits of measurable functions are measurable.
> **Setup.** Use limsup and countable operations.
> **Steps.**
> 1. sup_{n>=N} f_n is measurable.
> 2. inf_N sup_{n>=N} f_n is measurable.
> 3. For a convergent sequence this equals the limit.
> **Answer.** The pointwise limit is measurable.
> **Check.** Countable closure is essential.

## Review And Boundary Checks

Before applying a theorem, name the domain, codomain, convergence mode, boundedness, compactness, measurability, domination, differentiability, or finite-measure condition doing the work. Then remove one hypothesis and identify the failure mode.

## Exercise Set

1. **routine.** Prove constant functions are measurable.
   **Solution.** Borel preimages are X or empty.
2. **medium.** Show max(f,g) is measurable.
   **Solution.** {max(f,g)>a}={f>a} union {g>a}.
3. **medium.** Build simple functions increasing to x on [0,1].
   **Solution.** Use dyadic lower step functions 2^-n floor(2^n x).
4. **challenge.** Prove a.e. equality is transitive.
   **Solution.** Unite the two null exceptional sets.
5. **challenge.** Why do extended values need care?
   **Solution.** Operations such as infinity minus infinity are undefined.

## Replies

Reply to objection 1: Measurability is continuity. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 2: Testing one level set is enough. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 3: Changing a function on a null set changes its measure-theoretic role. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.
