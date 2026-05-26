---
title: Linear Systems
status: tested
sources:
  - numerical-analysis-repo-derived ch.7
kg_deps:
  def:numerical-analysis-pivoting:
    - def:numerical-analysis-linear-systems
  def:numerical-analysis-lu-factorization:
    - def:numerical-analysis-linear-systems
  def:numerical-analysis-iterative-residual-history:
    - def:numerical-analysis-linear-systems
  def:numerical-analysis-preconditioned-solve:
    - def:numerical-analysis-linear-systems
    - def:numerical-analysis-iterative-residual-history
  thm:numerical-analysis-linear-systems-test:
    - def:numerical-analysis-linear-systems
    - def:numerical-analysis-pivoting
    - def:numerical-analysis-lu-factorization
    - def:numerical-analysis-preconditioned-solve
exports:
  - def:numerical-analysis-linear-systems
  - def:numerical-analysis-pivoting
  - def:numerical-analysis-lu-factorization
  - def:numerical-analysis-iterative-residual-history
  - def:numerical-analysis-preconditioned-solve
  - thm:numerical-analysis-linear-systems-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a numerical solution of `Ax=b` be computed and interpreted?

## Objections

One objection says that the method is only a computational recipe, so definitions and hypotheses can wait until after the answer is computed.

Another objection says that a small printed residual or a plausible graph is enough evidence of correctness.

A third objection says that error analysis is optional once a standard algorithm has been selected.

## On The Contrary

A linear solve must control elimination growth, conditioning, residuals, and the relation between backward and forward error.

## Main Answer

> [!def] Gaussian elimination {#def:numerical-analysis-linear-systems}
> Gaussian elimination uses row operations to reduce a system to triangular form and then uses back substitution.

> [!def] Pivoting {#def:numerical-analysis-pivoting}
> Pivoting permutes rows or columns during elimination to avoid small pivots and reduce numerical growth.

> [!def] LU factorization {#def:numerical-analysis-lu-factorization}
> An LU factorization writes a matrix, often after permutation, as lower and upper triangular factors for efficient solves.

> [!def] Iterative residual history {#def:numerical-analysis-iterative-residual-history}
> An iterative residual history records `||b-Ax_k||` or a scaled version across iterations so convergence, stagnation, and stopping claims can be inspected.

> [!def] Preconditioned solve {#def:numerical-analysis-preconditioned-solve}
> A preconditioned solve replaces the original residual equation by an easier equivalent correction problem, usually `M z=r`, to improve the spectrum seen by an iterative method.

With partial pivoting, the practical factorization is `PA=LU`, where `P` records row exchanges.
Cholesky factorization applies to symmetric positive definite matrices and should not be used without those hypotheses.
Iterative solvers trade exact factorization for repeated approximation and need residual stopping rules and often preconditioning.
A small residual is interpreted through conditioning before it becomes a forward-error statement.

### Working Method

1. State the exact mathematical target and the available numerical data.
2. Choose a method whose hypotheses match the target.
3. State the relevant scale: norm, tolerance, step size, mesh, or residual.
4. Carry out the computation while tracking conditioning and stability limits.
5. Verify the result with a residual, perturbation, refinement, or invariant check.

> [!example] Why pivoting matters {#ex:numerical-analysis-pivoting-warning}
> **Problem.** Why pivoting matters.
> **Setup.** Suppose the first pivot is tiny compared with a lower entry in the same column.
> **Steps.**
> 1. Elimination without row exchange creates large multipliers.
> 2. Swap rows so the larger entry is used as pivot.
> 3. Record the permutation in `PA=LU`.
> 4. Check the residual after back substitution.
> **Answer.** Pivoting improves finite-precision behavior without changing the solution set.
> **Check.** The permutation is part of the method.

> [!example] Residual scale {#ex:numerical-analysis-residual-conditioning}
> **Problem.** Residual scale.
> **Setup.** A solve has relative residual `1e-12` and condition estimate `1e10`.
> **Steps.**
> 1. Multiply scales to estimate possible forward-error amplification.
> 2. The crude warning scale is `1e-2`.
> 3. The residual is excellent but not a full accuracy certificate.
> **Answer.** Conditioning limits the interpretation of the residual.
> **Check.** The forward-error warning is explicit.

> [!thm] Linear Systems Test {#thm:numerical-analysis-linear-systems-test}
> A solution using linear systems is complete when it states the target, names the method, checks the hypotheses, reports the error scale, and verifies the computed result against the original numerical question.
> [!proof]
> The target fixes what the computation is supposed to approximate. The method and hypotheses say when the approximation is legitimate. The error scale prevents unqualified digit claims. The final check connects the computed object back to the original problem rather than to a copied pattern.

## Teaching Expansion

Gaussian elimination is a sequence of row operations that reduce `A x=b` to triangular form, then solve by back substitution. A worked two-by-two elimination already shows the mechanism: for `2x+y=5`, `4x+5y=17`, eliminate with multiplier `2`, giving `3y=7`, so `y=7/3` and `x=4/3`. A triangular solve is not a slogan; it is the recurrence `x_i=(b_i - sum_{j>i} u_ij x_j)/u_ii` from bottom row upward.

Pivoting prevents division by tiny pivots and controls element growth. For equations `0.0001x+y=1` and `x+y=2`, using `0.0001` as first pivot creates huge multipliers. Swapping rows first makes the pivot `1`, reducing avoidable amplification. Partial pivoting chooses the largest available pivot in the current column; complete pivoting also swaps columns, at more cost.

Worked pivoting arithmetic makes the warning concrete. In four-digit arithmetic, eliminating

```text
0.0001 x + y = 1
x + y = 2
```

without pivoting uses multiplier `10000`. The second equation becomes approximately `-9999 y = -9998`, so `y` is close to `0.9999` and subtractive cancellation has already dominated the computation. With partial pivoting, swap the rows first:

```text
x + y = 2
0.0001 x + y = 1
```

The multiplier is `0.0001`, and the second row becomes `0.9999 y = 0.9998`. This gives `y=0.9999...` and then `x=1.0000...`. The exact solution is `x=1.00010001...`, `y=0.99989998...`; the pivoted route keeps the subtraction on the scale of the data instead of manufacturing a huge multiplier.

> [!example] Partial pivoting calculation {#ex:numerical-analysis-partial-pivoting-calculation}
> **Problem.** Carry out the first elimination step for `0.0001x+y=1`, `x+y=2` with partial pivoting.
> **Setup.** The first column entries are `0.0001` and `1`, so the stable pivot is the second row.
> **Steps.**
> 1. Swap rows, giving pivot row `x+y=2`.
> 2. Use multiplier `m=0.0001` on the lower row.
> 3. Compute the updated lower row as `(y - 0.0001y) = 1 - 0.0002`, hence `0.9999y=0.9998`.
> 4. Back substitute after solving the triangular system.
> **Answer.** Pivoting keeps the multiplier small and gives a stable triangular system.
> **Check.** Substitute the computed pair in the original equations, not only in the permuted triangular system.

LU factorization stores the elimination once. With pivoting, `P A = L U`; solve `L y = P b`, then `U x = y`. Cholesky uses `A = R^T R` or `L L^T` for symmetric positive definite matrices and is faster and more structured, but fails if the hypotheses are false.

For a reusable direct solve, the cost story matters. A dense factorization is roughly `O(n^3)` once, then each new right-hand side costs `O(n^2)` for triangular solves. If the matrix is tridiagonal or sparse, the factorization may be much cheaper, but fill-in can destroy sparsity unless the unknowns are ordered carefully.

Direct and iterative methods answer different practical questions. Direct methods are reliable for moderate dense systems and for structured sparse systems with controlled fill. Iterative methods are natural when the matrix is huge, sparse, or available only as a matrix-vector product. A residual history such as

```text
k          0        1        2        3        4
||r_k||    2.24     0.91     0.32     0.11     0.038
```

shows progress, but not final digit accuracy by itself. If `kappa(A)` is about `10^6`, a relative residual of `10^-8` can still warn of forward error around `10^-2` in the worst case.

Iterative solvers use residuals as progress measures. Jacobi and Gauss-Seidel split `A` and update components repeatedly; convergence depends on matrix structure such as diagonal dominance or spectral radius. Conjugate gradient is the central Krylov method for symmetric positive definite sparse systems. Preconditioning replaces the system by one with the same solution but better spectral properties.

> [!example] Jacobi residual history {#ex:numerical-analysis-jacobi-residual-history}
> **Problem.** Compare two Jacobi iterations for `4x+y=1`, `x+3y=2` from `x_0=(0,0)`.
> **Setup.** The update is `x_{k+1}=(1-y_k)/4`, `y_{k+1}=(2-x_k)/3`.
> **Steps.**
> 1. First iterate: `x_1=0.25`, `y_1=0.6667`.
> 2. Residual is approximately `(4(0.25)+0.6667-1, 0.25+3(0.6667)-2)=(0.6667,0.25)`.
> 3. Second iterate: `x_2=0.0833`, `y_2=0.5833`.
> 4. Residual is approximately `(-0.0835,-0.1668)`, smaller but not zero.
> **Answer.** The residual history is decreasing, so iteration is making progress.
> **Check.** A stopping claim still needs a tolerance and a conditioning warning.

> [!example] CG method choice {#ex:numerical-analysis-cg-method-choice}
> **Problem.** Decide whether conjugate gradient is an appropriate solver for a sparse matrix.
> **Setup.** The matrix is symmetric positive definite, has five nonzero diagonals, and comes from a one-dimensional elliptic discretization.
> **Steps.**
> 1. Symmetric positive definite structure matches the CG hypothesis.
> 2. Sparse banded structure makes matrix-vector products cheap.
> 3. A diagonal or incomplete factor preconditioner can reduce the iteration count.
> 4. Residual history and refinement tests verify the computed solution.
> **Answer.** CG with a simple preconditioner is a natural first solver.
> **Check.** If symmetry or positive definiteness fails, switch to a method with matching hypotheses.

Pseudocode for residual-monitored iteration:

```text
choose x0 and preconditioner M
repeat
  r = b - A x
  stop if ||r|| / ||b|| is below tolerance and condition warning is acceptable
  approximately solve M z = r
  update x using the method-specific rule
```

Sparse structure changes method choice. Dense elimination costs about cubic work and fills memory. Banded, sparse, and PDE-derived matrices require ordering, preconditioning, or multigrid to scale. A small residual is still interpreted through conditioning, exactly as in the conditioning chapter.

## Common Failure Mode

The common failure is to report a number or formula without the assumptions and verification evidence that make it numerically meaningful. The repair is to write the target, method, error scale, and check before interpreting the result.

## Practice Directions

- Work one routine computation with all hypotheses named.
- Work one near-miss where a method assumption fails.
- Include one residual, refinement, perturbation, conditioning, or stability check.
- Explain what the computed answer does and does not prove.

## Replies

To the first objection: a recipe becomes numerical analysis only when the object and hypotheses are visible.

To the second objection: residuals and plots are useful evidence only after scale and conditioning have been stated.

To the third objection: standard algorithms still require an error model and a verification check for the problem at hand.
