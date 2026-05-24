---
title: Systems And Elimination
status: tested
sources:
  - linear-algebra-repo-derived §2
kg_deps:
  def:linear-algebra-systems-and-elimination: []
  thm:linear-algebra-systems-and-elimination-test:
    - def:linear-algebra-systems-and-elimination
exports:
  - def:linear-algebra-systems-and-elimination
  - thm:linear-algebra-systems-and-elimination-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does row reduction reveal every solution of a linear system?

## Objections

One objection says that elimination is only arithmetic on equations. Another
says that reduced row-echelon form is unnecessary if a numerical answer can be
found. A third says that free variables are a trick rather than part of the
structure of the solution set.

## On The Contrary

Legal row operations preserve the solution set, and pivot columns record which
variables are forced by the equations.

## Main Answer

> [!def] Systems And Elimination {#def:linear-algebra-systems-and-elimination}
> A linear system is a finite list of linear equations in unknowns. Its
> augmented matrix stores the coefficient matrix and right-hand side in one
> rectangular array. Elimination uses row replacement, row interchange, and
> nonzero row scaling to reach echelon or reduced row-echelon form.

The augmented matrix separates the work from the notation. For
`x+2y-z=3` and `2x+5y+z=10`, the augmented matrix is
`[1 2 -1 | 3; 2 5 1 | 10]`. Row operations are legal because they replace the
equation list by an equivalent one: same unknowns, same solution set.

Echelon form displays pivots. A pivot is the first nonzero entry in a nonzero
row after reduction. Pivot variables are solved by the equations. Nonpivot
variables are free variables. A row of the form `[0 0 ... 0 | c]` with `c`
nonzero means inconsistency, because it asserts `0=c`.

Homogeneous systems `Ax=0` are always consistent because `x=0` is a solution.
Their solution sets are spans through the origin. Nonhomogeneous systems
`Ax=b` may be inconsistent; when consistent, their solution sets are translates
of the homogeneous solution set.

### Load-Bearing Concepts

- augmented matrix
- three legal row operations
- echelon form and reduced row-echelon form
- pivot and free variables
- inconsistent row
- homogeneous and nonhomogeneous solution geometry

> [!thm] Systems And Elimination Test {#thm:linear-algebra-systems-and-elimination-test}
> Row-equivalent augmented matrices have exactly the same solution set.
>
> [!proof]
> Swapping equations changes only their order. Multiplying an equation by a
> nonzero scalar does not change which unknown tuples satisfy it. Replacing
> one equation by itself plus a scalar multiple of another preserves all common
> solutions, and the operation can be reversed by subtracting the same
> multiple. Since each row operation is reversible and preserves solutions, any
> sequence of row operations preserves the solution set.

> [!example] RREF With One Free Variable {#ex:systems-and-elimination-rref-free-variable}
> **Problem.** Solve the system with augmented matrix
> `[1 2 -1 | 3; 2 5 1 | 10]`.
>
> **Setup.** Reduce the augmented matrix.
>
> **Steps.**
>
> 1. Replace row 2 by `row 2 - 2 row 1`.
> 2. Scale the new second row.
> 3. Back-substitute or continue to RREF.
>
> **Answer.** Row 2 becomes `[0 1 3 | 4]`. Thus `y+3z=4`, so `y=4-3t`.
> From row 1, `x+2y-z=3`, so `x+2(4-3t)-t=3`; hence `x=-5+7t`.
> The solutions are `(-5,4,0)+t(7,-3,1)`.
>
> **Check.** Substitution gives `3` and `10` in the two original equations.

> [!example] Inconsistent Row {#ex:systems-and-elimination-inconsistent-row}
> **Problem.** Decide whether the system represented by
> `[1 -1 2 | 0; 2 -2 4 | 5]` is consistent.
>
> **Setup.** Compare the second row to twice the first row.
>
> **Steps.**
>
> 1. Replace row 2 by `row 2 - 2 row 1`.
> 2. Read the resulting row.
> 3. Translate the row back to an equation.
>
> **Answer.** Row 2 becomes `[0 0 0 | 5]`, which means `0=5`.
>
> **Check.** No tuple can satisfy that equation, so the system is inconsistent.

## Working Method

1. Write the augmented matrix.
2. Use only legal row operations.
3. Stop at echelon form for quick solving or RREF for direct reading.
4. Identify pivot variables and free variables.
5. Parametrize the solution set and substitute back into the original system.

## Common Failure Mode

The common mistake is to divide by a possible zero pivot without checking
whether the pivot is nonzero. The repair is to interchange rows when possible,
or record a parameter case when the pivot depends on a parameter.

## Practice Directions

Practice should include a unique solution, a one-parameter family, a
two-parameter family, an inconsistent system, and a homogeneous system. In each
case, name the pivots and describe the geometry of the solution set.

## Replies

To the first objection: arithmetic is present, but its purpose is preserving a
solution set. To the second: RREF is valuable because it makes pivots and free
variables visible. To the third: free variables are not a trick; they measure
directions left unconstrained by the equations.
