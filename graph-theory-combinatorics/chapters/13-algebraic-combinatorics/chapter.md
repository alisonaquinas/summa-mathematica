---
title: Algebraic Combinatorics
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §13
kg_deps:
  def:graph-theory-combinatorics-algebraic-combinatorics: []
  thm:graph-theory-combinatorics-algebraic-combinatorics-test:
    - def:graph-theory-combinatorics-algebraic-combinatorics
  thm:graph-theory-combinatorics-algebraic-combinatorics-method:
    - def:graph-theory-combinatorics-algebraic-combinatorics
exports:
  - def:graph-theory-combinatorics-algebraic-combinatorics
  - thm:graph-theory-combinatorics-algebraic-combinatorics-test
  - thm:graph-theory-combinatorics-algebraic-combinatorics-method
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do matrices, posets, and symmetric-function language encode combinatorial structure?

## Objections

1. One adjacency-matrix fact can be mistaken for the whole field.
2. Mobius inversion can be mentioned without defining the poset order.
3. Symmetric functions and RSK can be overclaimed without teaching their boundary role.

## On The Contrary

A reliable solution begins by naming the object, the hypotheses, and the certificate the final line must provide.

## Main Answer

> [!def] Algebraic Combinatorics Core Definition {#def:graph-theory-combinatorics-algebraic-combinatorics}
> Algebraic combinatorics encodes combinatorial objects by algebraic structures such as matrices, posets and incidence algebras, symmetric functions, and representation-flavored correspondences.

> [!thm] Algebraic Combinatorics Main Theorem {#thm:graph-theory-combinatorics-algebraic-combinatorics-test}
> Finite-poset Mobius inversion: if `f(x)=sum_{y<=x} g(y)` on a finite poset P, then `g(x)=sum_{y<=x} mu(y,x)f(y)`, where `mu(x,x)=1` and `sum_{x<=z<=y} mu(x,z)=0` for `x<y`.
> [!proof]
> Substitute the proposed formula for g into the cumulative sum for f. The coefficient of `f(z)` in `sum_{y<=x} g(y)` becomes `sum_{z<=y<=x} mu(z,y)`, which is 1 when z=x and 0 otherwise by the recursive definition of mu. Thus the inversion recovers f exactly.

> [!thm] Algebraic Combinatorics Method Check {#thm:graph-theory-combinatorics-algebraic-combinatorics-method}
> A method is valid only when its output certificate proves the requested direction.
> [!proof]
> The final certificate must imply the claim. A construction, obstruction, equality, upper bound, lower bound, or existence proof has a specific logical direction; using the wrong type leaves a gap.

Load-bearing ideas:

- Adjacency matrices encode graph edges; `A1` is the degree vector.
- Regular graphs have the all-ones vector as an adjacency eigenvector.
- Incidence matrices encode containment between two finite sets.
- Mobius inversion reverses cumulative sums on posets.
- Symmetric functions and RSK are introduced as source-backed boundary topics, not fully developed here.

Teaching development:

The chapter is rebuilt as an introductory algebraic-combinatorics sampler. It now teaches one matrix certificate, one incidence-matrix model, and one actual Mobius inversion theorem, then clearly marks symmetric functions and RSK as onward topics.

On the Boolean lattice of subsets, Mobius inversion becomes inclusion-exclusion: if `f(S)=sum_{T subset S} g(T)`, then `g(S)=sum_{T subset S} (-1)^{|S|-|T|}f(T)`.

Symmetric functions package information about partitions and tableaux. Schur functions and RSK belong to the Stanley EC2 source lane, but this chapter only prepares the vocabulary needed to recognize that lane.

A structural picture for the workflow:

```mermaid
flowchart LR
  G[Graph] --> A[Adjacency matrix]
  D[Design] --> M[Incidence matrix]
  P[Poset] --> I[Incidence algebra]
  Part[Partitions] --> S[Symmetric functions]
```

Worked examples:

> [!example] For path `1-2-3`, compute `A1`. {#ex:13-algebraic-combinatorics-algebraic-adjacency}
> **Problem.** For path `1-2-3`, compute `A1`.
>
> **Setup.** Row sums are degrees 1, 2, 1.
>
> **Answer.** `A1=(1,2,1)`.
>
> **Check.** The graph is not regular, so 1 is not an eigenvector direction.

> [!example] For cycle `C_5`, what eigenvalue comes from the all-ones vector? {#ex:13-algebraic-combinatorics-algebraic-regular}
> **Problem.** For cycle `C_5`, what eigenvalue comes from the all-ones vector?
>
> **Setup.** Every vertex has degree 2.
>
> **Answer.** `A1=2*1`, so 2 is an eigenvalue.
>
> **Check.** Regularity is the hypothesis.

> [!example] If `f(S)=sum_{T subset S}g(T)`, recover `g({a,b})`. {#ex:13-algebraic-combinatorics-algebraic-mobius-boolean}
> **Problem.** If `f(S)=sum_{T subset S}g(T)`, recover `g({a,b})`.
>
> **Setup.** Use Boolean Mobius signs.
>
> **Answer.** `g(ab)=f(ab)-f(a)-f(b)+f(empty)`.
>
> **Check.** This is inclusion-exclusion as inversion.

> [!example] What does `M M^T` record for a point-block incidence matrix M? {#ex:13-algebraic-combinatorics-algebraic-incidence}
> **Problem.** What does `M M^T` record for a point-block incidence matrix M?
>
> **Setup.** Entry `(i,j)` counts blocks containing both points i and j.
>
> **Answer.** Diagonal entries are replications; off-diagonal entries are pair incidences.
>
> **Check.** For a BIBD, these values are controlled.

## Teaching Audit Deepening

The 2026-05-28 teaching audit asked this chapter to move beyond primer coverage. The examples below add one proof certificate and one procedural workflow with the checks a student must learn to perform.

> [!example] Boolean Mobius inversion {#ex:13-algebraic-combinatorics-audit-proof}
> **Problem.** Prove the Boolean-lattice inversion formula.
>
> **Setup.** Substitute g(T)=sum_{U subset T} f(U) and collect coefficients.
>
> **Steps.**
> 1. Swap the sums over U and T.
> 2. For fixed U, sum signs over U subset T subset S.
> 3. Use (1-1)^(|S|-|U|).
>
> **Answer.** Only U=S survives, recovering f(S).
> **Check.** This is inclusion-exclusion in poset language.

> [!example] Regular graph eigenvector {#ex:13-algebraic-combinatorics-audit-procedure}
> **Problem.** Show the all-ones vector is an eigenvector of a d-regular adjacency matrix.
>
> **Setup.** Each row sum is d.
>
> **Steps.**
> 1. Multiply A by the all-ones vector.
> 2. Read each row entry as a degree.
> 3. Use regularity to get the same value d in every row.
>
> **Answer.** A1=d1.
> **Check.** If degrees differ, the check fails.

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
