---
title: Inner Products
status: tested
sources:
  - linear-algebra-repo-derived §11
kg_deps:
  def:linear-algebra-inner-products: []
  def:linear-algebra-function-inner-product:
    - def:linear-algebra-inner-products
  thm:linear-algebra-inner-products-test:
    - def:linear-algebra-inner-products
exports:
  - def:linear-algebra-inner-products
  - def:linear-algebra-function-inner-product
  - thm:linear-algebra-inner-products-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does linear algebra measure length, angle, and perpendicularity?

## Objections

One objection says that the dot product is the only inner product worth
learning. Another says that angle formulas are geometry, not algebra. A third
says that the complex case is a harmless detail.

## On The Contrary

An inner product is the algebraic structure that turns vector spaces into
spaces where length, angle, orthogonality, and projection make sense.

## Main Answer

> [!def] Inner Products {#def:linear-algebra-inner-products}
> On a real vector space, an inner product assigns a scalar `<u,v>` to each
> pair of vectors so that it is linear in each input, symmetric
> `<u,v>=<v,u>`, and positive definite: `<v,v> >= 0`, with equality only when
> `v=0`.

> [!def] Function inner product {#def:linear-algebra-function-inner-product}
> On a real function space over `[a,b]`, a common inner product is
> `<f,g>=int_a^b f(x)g(x) dx`, when the functions are integrable and the
> space is chosen so the axioms hold.

For `R^n`, the standard inner product is the dot product
`u dot v = u_1v_1+...+u_nv_n`. It gives the norm
`||v||=sqrt(v dot v)` and the angle formula
`u dot v = ||u|| ||v|| cos(theta)` when `u` and `v` are nonzero. Orthogonality
means `<u,v>=0`.

Other inner products are possible. A weighted inner product on `R^n` can have
the form `<u,v>=u^T M v` where `M` is symmetric positive definite. Function
spaces often use `<f,g>=integral f(x)g(x) dx` over an interval. The axioms,
not the coordinate formula, are what matter.

For function inner products, the dot-product sum becomes an integral. The same
questions remain: compute `<f,g>`, compute `||f||=sqrt(<f,f>)`, and test
orthogonality by checking whether the integral is zero.

For complex vector spaces, symmetry is replaced by conjugate symmetry:
`<u,v>` is the complex conjugate of `<v,u>`, and the product is linear in one
input and conjugate-linear in the other depending on convention. Ignoring
conjugates can make `<v,v>` non-real or negative, which destroys length.

### Load-Bearing Concepts

- inner-product axioms
- dot product as standard example
- norm induced by an inner product
- Cauchy-Schwarz inequality
- angle and orthogonality
- weighted and function inner products
- complex conjugate symmetry caveat

> [!thm] Inner Products Test {#thm:linear-algebra-inner-products-test}
> For any real inner product, `|<u,v>| <= ||u|| ||v||`.
>
> [!proof]
> If `v=0`, the result is immediate. Otherwise, consider
> `f(t)=||u-tv||^2`. Positivity gives `f(t) >= 0` for all real `t`. Expanding,
> `f(t)=||u||^2-2t<u,v>+t^2||v||^2`. A quadratic nonnegative for all `t` has
> discriminant at most zero, so `4<u,v>^2-4||u||^2||v||^2 <= 0`. Taking square
> roots gives the inequality.

> [!example] Dot Product Angle {#ex:inner-products-dot-product-angle}
> **Problem.** Find the angle between `u=(1,2,2)` and `v=(2,0,1)`.
>
> **Setup.** Use `u dot v = ||u|| ||v|| cos(theta)`.
>
> **Steps.**
>
> 1. Compute the dot product.
> 2. Compute both norms.
> 3. Solve for `cos(theta)`.
>
> **Answer.** `u dot v=4`, `||u||=3`, and `||v||=sqrt(5)`. Thus
> `cos(theta)=4/(3sqrt(5))`.
>
> **Check.** The value is between `-1` and `1`, as Cauchy-Schwarz requires.

> [!example] Weighted Inner Product {#ex:inner-products-weighted}
> **Problem.** With `<u,v>=u^T[2 0; 0 5]v`, compute the norm of `u=(3,-1)`.
>
> **Setup.** Compute `<u,u>` first.
>
> **Steps.**
>
> 1. Multiply by the weight matrix.
> 2. Dot with `u`.
> 3. Take the square root.
>
> **Answer.** `<u,u>=2(3^2)+5((-1)^2)=23`, so `||u||=sqrt(23)`.
>
> **Check.** The weight matrix has positive diagonal entries, so the norm is
> positive for nonzero `u`.

> [!example] Function Inner Product {#ex:inner-products-function}
> **Problem.** On `[0,1]` with `<f,g>=int_0^1 f(x)g(x) dx`, compute
> `<1,x>` and decide whether the functions are orthogonal.
>
> **Setup.** Replace the finite dot-product sum by an integral.
>
> **Steps.**
>
> 1. Multiply the functions: `1*x=x`.
> 2. Integrate on `[0,1]`: `int_0^1 x dx`.
> 3. Evaluate the antiderivative `x^2/2`.
> 4. Compare the result with zero.
>
> **Answer.** `<1,x>=1/2`, so `1` and `x` are not orthogonal.
>
> **Check.** Function orthogonality is an integral condition, not a pointwise
> perpendicular picture.

## Working Method

1. Identify the inner product being used; do not assume it is the dot product.
2. Compute norms from `sqrt(<v,v>)`.
3. Test orthogonality with `<u,v>=0`.
4. Use Cauchy-Schwarz to check whether an angle computation is possible.
5. Use conjugates in complex inner products.

## Common Failure Mode

The common mistake is importing the standard dot product into a problem that
has specified a different inner product. The repair is to write the product
formula before computing any length, angle, or projection.

## Practice Directions

Practice should include dot-product norms, weighted norms, function inner
products with integrals, orthogonality tests, angle computations, and one
complex conjugate warning.

## Replies

To the first objection: the dot product is the model example, not the whole
theory. To the second: angle is algebraically encoded by the inner product. To
the third: conjugation is essential for complex lengths.
