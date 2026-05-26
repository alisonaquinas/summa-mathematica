---
title: Analytic Number Theory
status: tested
sources:
  - number-theory-repo-derived section 1
  - koblitz-p-adic
kg_deps:
  def:number-theory-analytic-number-theory: []
  def:number-theory-asymptotic-notation:
    - def:number-theory-analytic-number-theory
  def:number-theory-dirichlet-series:
    - def:number-theory-asymptotic-notation
  def:number-theory-l-function-route:
    - def:number-theory-dirichlet-series
  thm:number-theory-analytic-number-theory-test:
    - def:number-theory-dirichlet-series
  thm:number-theory-euler-product:
    - def:number-theory-dirichlet-series
  thm:number-theory-prime-number-theorem:
    - def:number-theory-asymptotic-notation
exports:
  - def:number-theory-analytic-number-theory
  - def:number-theory-asymptotic-notation
  - def:number-theory-dirichlet-series
  - def:number-theory-l-function-route
  - thm:number-theory-analytic-number-theory-test
  - thm:number-theory-euler-product
  - thm:number-theory-prime-number-theorem
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do infinite sums and products reveal prime distribution?

## Objections

One objection says numerical estimates are enough. Another says Euler products can be manipulated formally without convergence. A third says L-functions are too advanced to mention.

## On The Contrary

Analytic number theory must state convergence domains and distinguish theorem, heuristic, and continuation route.

## Main Answer

> [!def] Analytic Number Theory {#def:number-theory-analytic-number-theory}
> Analytic number theory studies arithmetic functions using asymptotics, summatory functions, Dirichlet series, zeta functions, Euler products, complex methods, and L-functions.

> [!def] Asymptotic Notation {#def:number-theory-asymptotic-notation}
> `A(x) ~ B(x)` means `A(x)/B(x) -> 1`. `A(x)=O(B(x))` means `|A(x)| <= C|B(x)|` eventually. `A(x)=o(B(x))` means `A(x)/B(x) -> 0`.

> [!def] Dirichlet Series and Euler Product {#def:number-theory-dirichlet-series}
> A Dirichlet series has the form `sum a_n n^(-s)`. When coefficients are multiplicative and convergence is absolute, the series can factor into an Euler product over primes.

> [!def] L Function Route {#def:number-theory-l-function-route}
> An L-function packages arithmetic data into a Dirichlet series or Euler product, then studies continuation, functional equations, zeros, and special values.

> [!thm] Zeta Product and Prime Number Theorem {#thm:number-theory-analytic-number-theory-test}
> For `Re(s)>1`, `zeta(s)=sum_{n>=1} n^(-s)=product_p (1-p^(-s))^(-1)`. The prime number theorem states `pi(x) ~ x/log x`.
> [!proof]
> Absolute convergence permits expansion and rearrangement of the Euler product; unique factorization matches one term to each integer. The prime number theorem requires deeper analytic control of zeta near `Re(s)=1`, not just the formal product.

> [!thm] Euler Product Criterion {#thm:number-theory-euler-product}
> Absolute convergence is the safe first-pass condition for expanding and rearranging Euler products.

> [!thm] Prime Number Theorem {#thm:number-theory-prime-number-theorem}
> The asymptotic `pi(x) ~ x/log x` is a theorem about the limit as `x` tends to infinity; finite `x` can have visible error.

For a summatory function `S_f(x)=sum_{n<=x} f(n)`, record main term, error term, proof status, and whether the claim is exact, asymptotic, conditional, or heuristic.

## Worked Examples

> [!example] Routine computation {ex:13-analytic-number-theory-routine}
> **Problem.** Compare `pi(100)` with `100/log 100`.
>
> **Setup.** Use the prime-counting function and a rough asymptotic estimate.
>
> **Steps.**
>
> 1. `pi(100)=25`.
> 2. `100/log 100` is about `21.7`.
> 3. The ratio is about `1.15`.
>
> **Answer.** The estimate has the right scale but is rough at `100`.
>
> **Check.** PNT is asymptotic, not a small-number equality.

> [!example] Conceptual boundary {ex:13-analytic-number-theory-boundary}
> **Problem.** Why must the Euler product for `zeta(s)` be restricted to `Re(s)>1` in this chapter?
>
> **Setup.** Check convergence before rearranging an infinite product.
>
> **Steps.**
>
> 1. For `Re(s)>1`, `sum n^(-s)` is absolutely convergent.
> 2. Absolute convergence permits the product expansion and rearrangement by prime powers.
> 3. Outside that domain, analytic continuation may exist, but the original series/product argument no longer justifies the same manipulations.
>
> **Answer.** The theorem statement includes `Re(s)>1` because that is the safe convergence domain for the first-pass proof.
>
> **Check.** Continuation is not permission to reuse a divergent series as if it converged.

> [!example] Source-backed continuation {ex:13-analytic-number-theory-continuation}
> **Problem.** Approximate `zeta(2)` with Euler factors for `2,3,5` and route the omitted theory.
>
> **Setup.** Use first prime factors.
>
> **Steps.**
>
> 1. Factors are `(1-2^(-2))^(-1)=4/3`, `(1-3^(-2))^(-1)=9/8`, and `(1-5^(-2))^(-1)=25/24`.
> 2. Product is `1.5625`.
> 3. The true value is about `1.645`, so omitted factors matter.
>
> **Answer.** Partial Euler products approximate but do not replace convergence and error analysis.
>
> **Source route.** Classical asymptotics start from the NTIC source cluster; elliptic-curve zeta and modular/L-series routes use the Milne, Washington, and Husemoller files; p-adic zeta continuation routes to `koblitz-p-adic-numbers-analysis-zeta-functions.pdf`.

## Visible Practice Flow

1. `exr:13-analytic-number-theory-routine`: compare a prime-counting value to `x/log x`.
2. `exr:13-analytic-number-theory-conceptual`: identify convergence domain before using an Euler product.
3. `exr:13-analytic-number-theory-derivation`: expand a finite set of Euler factors.
4. `exr:13-analytic-number-theory-synthesis`: build a summatory function and label main/error terms.
5. `exr:13-analytic-number-theory-error-diagnosis`: distinguish theorem from heuristic estimate.

## Working Method

1. State the arithmetic function and summatory or series object.
2. State the domain of convergence or asymptotic variable.
3. Label the claim: exact identity, theorem, conditional theorem, heuristic, or continuation route.
4. Verify with convergence, unique factorization, error estimate, or source-lane route.

## Common Failure Mode

Do not rearrange infinite sums or products until convergence permits it. Analytic notation records limits, not finite equality.

## Replies

To the first objection: numerical estimates motivate but do not prove asymptotics. To the second: convergence is a hypothesis, not decoration. To the third: L-functions are mentioned to route continuation, not to compress a full analytic theory into one chapter.
