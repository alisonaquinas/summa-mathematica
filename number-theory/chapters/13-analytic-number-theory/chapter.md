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
  def:number-theory-dirichlet-character:
    - def:number-theory-dirichlet-series
  def:number-theory-l-function-route:
    - def:number-theory-dirichlet-character
  thm:number-theory-analytic-number-theory-test:
    - def:number-theory-dirichlet-series
  thm:number-theory-euler-product:
    - def:number-theory-dirichlet-series
  thm:number-theory-dirichlet-l-function:
    - def:number-theory-dirichlet-character
  thm:number-theory-prime-number-theorem:
    - def:number-theory-asymptotic-notation
exports:
  - def:number-theory-analytic-number-theory
  - def:number-theory-asymptotic-notation
  - def:number-theory-dirichlet-series
  - def:number-theory-dirichlet-character
  - def:number-theory-l-function-route
  - thm:number-theory-analytic-number-theory-test
  - thm:number-theory-euler-product
  - thm:number-theory-dirichlet-l-function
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

> [!def] Dirichlet Character {#def:number-theory-dirichlet-character}
> A Dirichlet character modulo `m` is a periodic arithmetic function `chi` that is multiplicative, is zero when `gcd(n,m)>1`, and depends only on the residue class of `n` modulo `m`.

> [!def] L Function Route {#def:number-theory-l-function-route}
> An L-function packages arithmetic data into a Dirichlet series or Euler product, then studies continuation, functional equations, zeros, and special values.

> [!thm] Zeta Product and Prime Number Theorem {#thm:number-theory-analytic-number-theory-test}
> For `Re(s)>1`, `zeta(s)=sum_{n>=1} n^(-s)=product_p (1-p^(-s))^(-1)`. The prime number theorem states `pi(x) ~ x/log x`.
> [!proof]
> Absolute convergence permits expansion and rearrangement of the Euler product; unique factorization matches one term to each integer. The prime number theorem requires deeper analytic control of zeta near `Re(s)=1`, not just the formal product.

> [!thm] Euler Product Criterion {#thm:number-theory-euler-product}
> Absolute convergence is the safe first-pass condition for expanding and rearranging Euler products.

> [!thm] Dirichlet L-function First Example {#thm:number-theory-dirichlet-l-function}
> For a Dirichlet character `chi`, the first-pass L-function is `L(s,chi)=sum_{n>=1} chi(n)n^(-s)`. For `Re(s)>1`, it has the Euler product `product_p (1-chi(p)p^(-s))^(-1)`.
> [!proof]
> The coefficients are multiplicative and absolutely bounded by `1`; for `Re(s)>1`, absolute convergence allows the same prime-power expansion as for `zeta(s)`.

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

> [!example] Dirichlet character L-series {ex:13-analytic-number-theory-dirichlet-character}
> **Problem.** Write the first terms of the L-series for the nontrivial character modulo `4`.
>
> **Setup.** Define `chi_4(n)=0` for even `n`, `1` for `n == 1 (mod 4)`, and `-1` for `n == 3 (mod 4)`.
>
> **Steps.**
>
> 1. The even terms vanish.
> 2. Odd residue classes alternate signs: `1, -1, 1, -1, ...` on `1,3,5,7,...`.
> 3. Therefore `L(s,chi_4)=1-1/3^s+1/5^s-1/7^s+...` for the series expression.
>
> **Answer.** This is a genuine L-function example: coefficients come from a character, not from `1` alone.
>
> **Check.** In this chapter, use the Euler product only in the absolutely convergent region `Re(s)>1`.

> [!example] Summatory error term {ex:13-analytic-number-theory-summatory-error}
> **Problem.** Express `S(x)=sum_{n<=x} 1` as a main term plus error term.
>
> **Setup.** The sum counts positive integers at most `x`, so `S(x)=floor(x)`.
>
> **Steps.**
>
> 1. Write `floor(x)=x+(floor(x)-x)`.
> 2. The error term satisfies `-1 < floor(x)-x <= 0`.
> 3. Hence `S(x)=x+O(1)`.
>
> **Answer.** The main term is `x`; the error term is bounded.
>
> **Check.** This simple example models the main-term/error-term bookkeeping used for harder summatory functions.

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
