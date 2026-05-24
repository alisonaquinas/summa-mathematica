---
title: Inner Products
status: tested
sources:
  - linear-algebra-repo-derived §11
kg_deps:
  def:linear-algebra-inner-products: []
  thm:linear-algebra-inner-products-test:
    - def:linear-algebra-inner-products
exports:
  - def:linear-algebra-inner-products
  - thm:linear-algebra-inner-products-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does linear algebra measure length and angle?

## Objections

One objection says that this topic is only a calculation procedure. Another
says that examples are enough because the notation announces the method. A
third says that geometric interpretation is optional once row or matrix
calculation works.

## On The Contrary

Linear algebra calculations are reliable only when the object, representation,
invariant, and verification test are all explicit.

## Main Answer

> [!def] Inner Products {#def:linear-algebra-inner-products}
> An inner product is a rule assigning two vectors a scalar while satisfying positivity, symmetry, and linearity in one input.

The standard dot product on `R^n` is `u dot v = u_1v_1+...+u_nv_n`. It produces the norm `||v||=sqrt(v dot v)`.

Angles are encoded by `u dot v = ||u|| ||v|| cos theta` when both vectors are nonzero. A zero dot product means the vectors are orthogonal.

The Cauchy-Schwarz inequality guarantees `|u dot v| <= ||u|| ||v||`, making the cosine formula meaningful.

### Load-Bearing Concepts

- dot product
- norm
- angle
- Cauchy-Schwarz
- orthogonality

> [!thm] Inner Products Test {#thm:linear-algebra-inner-products-test}
> For any vectors in an inner product space, `|<u,v>| <= ||u|| ||v||`.
> [!proof]
> If `v=0` the result is immediate. Otherwise minimize `||u-tv||^2` as a quadratic in `t`; its discriminant cannot be positive at the minimum, which yields the inequality.

> [!example] Dot Angle {#ex:inner-products-dot-angle}
> **Problem.** Compute the dot product of `(1,2)` and `(3,-1)`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** The dot product is `3-2=1`, so the vectors are not orthogonal.
>
> **Check.** The verification uses the defining equation or subspace condition.
> [!example] Norm {#ex:inner-products-norm}
> **Problem.** Find the norm of `(2,-1,2)`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** The norm is `sqrt(4+1+4)=3`.
>
> **Check.** The verification uses the defining equation or subspace condition.

## Working Method

1. Name the object: vector, system, matrix, subspace, or linear map.
2. Choose the representation: coordinates, augmented matrix, basis, or operator equation.
3. Apply only operations that preserve the object or its solution set.
4. Record the invariant: span, kernel, image, dimension, determinant, eigenvalue, or inner product.
5. Verify the answer in the original notation.

## Common Failure Mode

The common mistake is using coordinate formulas without checking which inner product is being used. The repair is to name the inner product first.

## Practice Directions

- Compute one routine example using the chapter method.
- Explain the invariant that the computation preserves.
- Give one near-miss where a hypothesis or dimension check fails.
- Verify the final answer by substitution, closure, dimension count, or the
  defining equation.

## Replies

To the first objection: procedures are present, but they are organized by the
object they preserve. To the second: notation suggests a method only after the
object is known. To the third: geometric and structural interpretation are the
tests that keep the calculation attached to the original problem.
