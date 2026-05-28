---
title: Generating Functions
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §2
kg_deps:
  def:graph-theory-combinatorics-generating-functions: []
  thm:graph-theory-combinatorics-generating-functions-test:
    - def:graph-theory-combinatorics-generating-functions
  thm:graph-theory-combinatorics-generating-functions-method:
    - def:graph-theory-combinatorics-generating-functions
exports:
  - def:graph-theory-combinatorics-generating-functions
  - thm:graph-theory-combinatorics-generating-functions-test
  - thm:graph-theory-combinatorics-generating-functions-method
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a power series store a whole counting sequence and make operations visible?

## Objections

1. A generating function may look like analytic calculus rather than counting.
2. Ordinary and exponential generating functions may look interchangeable.
3. Coefficient extraction can hide the combinatorial operation being used.

## On The Contrary

A reliable solution begins by naming the object, the hypotheses, and the certificate the final line must provide.

## Main Answer

> [!def] Generating Functions Core Definition {#def:graph-theory-combinatorics-generating-functions}
> An ordinary generating function for a sequence `a_n` is `A(x)=sum a_n x^n`; an exponential generating function is `sum a_n x^n/n!` and is used when labels are distributed among components.

> [!thm] Generating Functions Main Theorem {#thm:graph-theory-combinatorics-generating-functions-test}
> If `A(x)=sum a_n x^n` and `B(x)=sum b_n x^n`, then the coefficient of `x^n` in `A(x)B(x)` is `sum_{i=0}^n a_i b_{n-i}`.
> [!proof]
> A term of degree n in the product must choose degree i from A and degree n-i from B. For each i this contributes `a_i b_{n-i}` choices. The possible i are disjoint, so the coefficient is their sum.

> [!thm] Generating Functions Method Check {#thm:graph-theory-combinatorics-generating-functions-method}
> A method is valid only when its output certificate proves the requested direction.
> [!proof]
> The final certificate must imply the claim. A construction, obstruction, equality, upper bound, lower bound, or existence proof has a specific logical direction; using the wrong type leaves a gap.

Load-bearing ideas:

- OGFs track unlabelled size addition and ordered decomposition.
- EGFs track labelled decomposition where labels are split among components.
- Multiplication means combine structures whose sizes add.
- Division by `1-x` forms partial sums.
- A recurrence often becomes an algebraic equation for the generating function.

Teaching development:

The series is formal unless analytic convergence is part of the problem. Algebraic manipulation is justified coefficient by coefficient, so finite coefficient extraction remains meaningful even when no numeric value for x is chosen.

The OGF for weak compositions into k parts is `(1-x)^{-k}` because each part contributes `1+x+x^2+...`. Thus `[x^n](1-x)^{-k}=binomial(n+k-1,k-1)`.

For labelled sets of components, EGFs carry label choices automatically. This book uses the EGF idea only at entry level; deeper species theory and symmetric functions are flagged as boundary topics.

A structural picture for the workflow:

```mermaid
flowchart LR
  A[Sequence a_n] --> B[OGF A(x)]
  B --> C[Algebraic operation]
  C --> D[Coefficient extraction]
  D --> E[Count or recurrence]
```

Worked examples:

> [!example] Find `[x^9] 1/(1-x)^4`. {#ex:02-generating-functions-generating-functions-weak-compositions}
> **Problem.** Find `[x^9] 1/(1-x)^4`.
>
> **Setup.** Use the weak-composition OGF with four parts.
>
> **Answer.** The coefficient is `binomial(12,3)=220`.
>
> **Check.** It counts four nonnegative parts summing to 9.

> [!example] How many ways split weight 6 into a red part counted by `a_i=i+1` and blue part counted by `b_j=1`? {#ex:02-generating-functions-generating-functions-convolution}
> **Problem.** How many ways split weight 6 into a red part counted by `a_i=i+1` and blue part counted by `b_j=1`?
>
> **Setup.** Use the product coefficient `sum_{i=0}^6 (i+1)`.
>
> **Answer.** The answer is 28.
>
> **Check.** The index split is ordered: red size first, blue size second.

> [!example] Solve `a_n=a_{n-1}+1`, `a_0=2`, by OGF. {#ex:02-generating-functions-generating-functions-recurrence}
> **Problem.** Solve `a_n=a_{n-1}+1`, `a_0=2`, by OGF.
>
> **Setup.** Let `A=sum a_n x^n`. Then `A-2=xA+x/(1-x)`.
>
> **Answer.** Thus `A=2/(1-x)+x/(1-x)^2`, so `a_n=n+2`.
>
> **Check.** Check small values: 2,3,4.

> [!example] Which generating function suits labelled sets of labelled blocks? {#ex:02-generating-functions-generating-functions-egf-choice}
> **Problem.** Which generating function suits labelled sets of labelled blocks?
>
> **Setup.** Labels must be split among blocks; ordinary multiplication would not account for label choices.
>
> **Answer.** Use an EGF model.
>
> **Check.** This is a modeling decision before algebra.

## Teaching Audit Deepening

The 2026-05-28 teaching audit asked this chapter to move beyond primer coverage. The examples below add one proof certificate and one procedural workflow with the checks a student must learn to perform.

> [!example] Convolution coefficient proof {#ex:02-generating-functions-audit-proof}
> **Problem.** Prove that the coefficient of x^n in A(x)B(x) is sum a_i b_{n-i}.
>
> **Setup.** Multiply formal series and group by total exponent.
>
> **Steps.**
> 1. Expand all term pairs.
> 2. Keep exactly pairs with exponents adding to n.
> 3. Rename the second exponent as n-i.
>
> **Answer.** The coefficient is the convolution sum.
> **Check.** For n=0 only the constant terms contribute.

> [!example] EGF for labelled pairings {#ex:02-generating-functions-audit-procedure}
> **Problem.** Count perfect matchings on 2m labelled points with an EGF.
>
> **Setup.** A matching is a set of unordered labelled pairs.
>
> **Steps.**
> 1. Use x^2/2! for one pair.
> 2. Use exp(x^2/2) for a set of pairs.
> 3. Extract the x^(2m) coefficient and multiply by (2m)!.
>
> **Answer.** The count is (2m)!/(2^m m!), with zero for odd sizes.
> **Check.** For four labelled points the formula gives 3.

## Working Method

1. Classify the object and the requested certificate.
1. State the hypotheses before using a theorem or formula.
1. Compute or construct with labels, order, and boundary cases visible.
1. Verify that the certificate proves the requested direction.
1. Test a small case or known obstruction.

## Common Failure Mode

The recurring failure is a type mismatch: a computation is correct, but it proves a different claim. Repair it by naming the certificate type before the final line.

## Replies

Formula lists are secondary to object models. Theorem names are useful only with hypotheses. Boundary cases are part of the proof, because they expose hidden assumptions.
