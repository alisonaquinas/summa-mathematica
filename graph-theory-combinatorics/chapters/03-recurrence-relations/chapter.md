---
title: Recurrence Relations
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §3
kg_deps:
  def:graph-theory-combinatorics-recurrence-relations: []
  thm:graph-theory-combinatorics-recurrence-relations-test:
    - def:graph-theory-combinatorics-recurrence-relations
  thm:graph-theory-combinatorics-recurrence-relations-method:
    - def:graph-theory-combinatorics-recurrence-relations
exports:
  - def:graph-theory-combinatorics-recurrence-relations
  - thm:graph-theory-combinatorics-recurrence-relations-test
  - thm:graph-theory-combinatorics-recurrence-relations-method
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a recurrence determine a sequence, and how can we solve or verify it?

## Objections

1. Initial values look like bookkeeping rather than hypotheses.
2. The characteristic equation may seem to solve every recurrence.
3. A closed form may look correct without small-value checks.

## On The Contrary

A reliable solution begins by naming the object, the hypotheses, and the certificate the final line must provide.

## Main Answer

> [!def] Recurrence Relations Core Definition {#def:graph-theory-combinatorics-recurrence-relations}
> A recurrence relation defines later terms from earlier terms; its order and initial conditions are part of the data, not afterthoughts.

> [!thm] Recurrence Relations Main Theorem {#thm:graph-theory-combinatorics-recurrence-relations-test}
> For `a_n=c_1 a_{n-1}+c_2 a_{n-2}` with distinct characteristic roots r and s, every solution has form `A r^n+B s^n`, with A and B fixed by two initial values.
> [!proof]
> Substituting `r^n` gives the characteristic equation `r^2-c_1 r-c_2=0`, so each root gives a solution. Linearity lets combinations remain solutions. Two initial values determine A and B because the resulting two-by-two system has determinant `s-r`, nonzero for distinct roots.

> [!thm] Recurrence Relations Method Check {#thm:graph-theory-combinatorics-recurrence-relations-method}
> A method is valid only when its output certificate proves the requested direction.
> [!proof]
> The final certificate must imply the claim. A construction, obstruction, equality, upper bound, lower bound, or existence proof has a specific logical direction; using the wrong type leaves a gap.

Load-bearing ideas:

- Order tells how many initial conditions are required.
- Repeated roots require polynomial factors such as `n r^n`.
- Nonhomogeneous recurrences need a particular solution plus the homogeneous solution.
- Combinatorial recurrences should come from a last-step or first-step decomposition.
- OGFs turn many recurrences into algebraic equations.

Teaching development:

A recurrence is not complete until its starting window is fixed. The same rule `a_n=a_{n-1}+a_{n-2}` gives many sequences depending on `a_0,a_1`.

Repeated roots are a common boundary case. If the characteristic polynomial has `(t-r)^2`, the homogeneous solutions are `r^n` and `n r^n`, not two copies of `r^n`.

For `a_n=a_{n-1}+n`, summing first differences may be cleaner than characteristic roots. Method selection follows the structure of the recurrence.

Worked examples:

> [!example] Solve `a_n=3a_{n-1}-2a_{n-2}`, `a_0=1`, `a_1=4`. {#ex:03-recurrence-relations-recurrences-fibonacci-style}
> **Problem.** Solve `a_n=3a_{n-1}-2a_{n-2}`, `a_0=1`, `a_1=4`.
>
> **Setup.** Roots are 1 and 2, so `a_n=A+B2^n`. Initial values give `A+B=1`, `A+2B=4`.
>
> **Answer.** `B=3`, `A=-2`; hence `a_n=-2+3*2^n`.
>
> **Check.** Check `a_2=10`, matching `3*4-2*1`.

> [!example] Solve homogeneous shape with characteristic `(t-2)^2`. {#ex:03-recurrence-relations-recurrences-repeated-root}
> **Problem.** Solve homogeneous shape with characteristic `(t-2)^2`.
>
> **Setup.** Use `a_n=(A+Bn)2^n`.
>
> **Answer.** Initial values determine A and B.
>
> **Check.** The extra factor n replaces the missing second root.

> [!example] Let `a_n` count binary strings of length n with no adjacent 1s. {#ex:03-recurrence-relations-recurrences-modeling}
> **Problem.** Let `a_n` count binary strings of length n with no adjacent 1s.
>
> **Setup.** A valid string ends in 0 after any valid length `n-1` string, or ends in 10 after any valid length `n-2` string.
>
> **Answer.** `a_n=a_{n-1}+a_{n-2}` with `a_0=1`, `a_1=2`.
>
> **Check.** The two cases are disjoint and exhaustive.

> [!example] Find the OGF for `a_n=2a_{n-1}`, `a_0=3`. {#ex:03-recurrence-relations-recurrences-ogf}
> **Problem.** Find the OGF for `a_n=2a_{n-1}`, `a_0=3`.
>
> **Setup.** Let `A=sum a_n x^n`; then `A-3=2xA`.
>
> **Answer.** `A=3/(1-2x)`.
>
> **Check.** Coefficient extraction gives `a_n=3*2^n`.

## Teaching Audit Deepening

The 2026-05-28 teaching audit asked this chapter to move beyond primer coverage. The examples below add one proof certificate and one procedural workflow with the checks a student must learn to perform.

> [!example] Repeated-root check {#ex:03-recurrence-relations-audit-proof}
> **Problem.** Verify that (c+dn)r^n solves a recurrence with repeated root r.
>
> **Setup.** Substitute the shifted terms into a_n - 2r a_{n-1} + r^2 a_{n-2}.
>
> **Steps.**
> 1. Write the n, n-1, and n-2 terms.
> 2. Factor out r^n.
> 3. Collect constants and n terms and see both cancel.
>
> **Answer.** Both r^n and n r^n belong in the solution family.
> **Check.** The check uses the recurrence, not pattern matching.

> [!example] Nonhomogeneous solve {#ex:03-recurrence-relations-audit-procedure}
> **Problem.** Solve a_n=2a_{n-1}+3 with a_0=1.
>
> **Setup.** Use a constant particular solution plus the homogeneous solution.
>
> **Steps.**
> 1. Solve A=2A+3 to get A=-3.
> 2. Add C2^n for the homogeneous part.
> 3. Use a_0=1 to get C=4.
>
> **Answer.** a_n=4*2^n-3.
> **Check.** Substitution verifies the closed form.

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
