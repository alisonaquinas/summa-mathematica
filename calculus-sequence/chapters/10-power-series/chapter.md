---
title: Power Series
status: tested
sources:
  - calculus-sequence-repo-derived §10
kg_deps:
  def:calculus-sequence-power-series:
    - def:calculus-sequence-sequences-and-series
  def:calculus-sequence-radius-of-convergence:
    - def:calculus-sequence-power-series
  def:calculus-sequence-interval-of-convergence:
    - def:calculus-sequence-radius-of-convergence
  def:calculus-sequence-taylor-series:
    - def:calculus-sequence-power-series
  def:calculus-sequence-series-error-control:
    - def:calculus-sequence-taylor-series
  thm:calculus-sequence-power-series-test:
    - def:calculus-sequence-interval-of-convergence
    - def:calculus-sequence-taylor-series
    - def:calculus-sequence-series-error-control
exports:
  - def:calculus-sequence-power-series
  - def:calculus-sequence-radius-of-convergence
  - def:calculus-sequence-interval-of-convergence
  - def:calculus-sequence-taylor-series
  - def:calculus-sequence-series-error-control
  - thm:calculus-sequence-power-series-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When does an infinite polynomial actually represent a function?

## Objections

One objection says that a power series is just a polynomial with infinitely
many terms, so ordinary polynomial rules should always work. Another says that
the ratio test gives the whole interval of convergence automatically. A third
says that Taylor polynomials are useful approximations even when no error
bound is stated.

## On The Contrary

A power series represents a function only on the set where the series
converges, and approximation claims require control of the discarded tail.

## Main Answer

> [!def] Power series {#def:calculus-sequence-power-series}
> A power series centered at `a` is a series of the form
> `sum c_n (x-a)^n`.

The center is part of the data. The series is not merely a formal expression:
for each input `x`, it becomes a numerical series. Some inputs make that
numerical series converge, and others make it diverge.

> [!def] Radius of convergence {#def:calculus-sequence-radius-of-convergence}
> The radius of convergence is the number `R` such that the power series
> converges for `|x-a| < R` and diverges for `|x-a| > R`.

The radius is usually found by the ratio or root test. It describes the open
interval around the center, but it does not decide the endpoints.

> [!def] Interval of convergence {#def:calculus-sequence-interval-of-convergence}
> The interval of convergence is the full set of real `x` values for which the
> power series converges, including any endpoints that pass separate tests.

Endpoint checks are independent numerical series problems. At one endpoint a
series may become alternating and converge; at the other it may become harmonic
and diverge.

> [!def] Taylor series {#def:calculus-sequence-taylor-series}
> The Taylor series of a function `f` centered at `a` is
> `sum f^(n)(a) (x-a)^n / n!`, when those derivatives and the resulting series
> represent the function.

Maclaurin series are Taylor series centered at `0`. Known series for
`1/(1-x)`, `e^x`, `sin x`, `cos x`, and `ln(1+x)` are tools, but each use must
respect its convergence interval.

> [!def] Series error control {#def:calculus-sequence-series-error-control}
> Series error control gives a bound or estimate for the difference between a
> function or infinite series and a finite partial sum.

Alternating-series estimates, geometric remainders, and Taylor remainder bounds
are common controls. Without one of these, a decimal approximation has no
stated reliability.

> [!thm] Power series test {#thm:calculus-sequence-power-series-test}
> A power-series solution is complete when it states the center, finds the
> radius, checks endpoints separately, identifies the represented function or
> Taylor source, and states the approximation/error status when truncating.
> [!proof]
> The center determines the powers being measured. The radius gives the open
> convergence interval by a convergence test. Endpoints are not covered by the
> strict inequality and must be checked as separate numerical series. Taylor
> and transformed known series inherit their own convergence restrictions. If a
> finite polynomial is used in place of the full series, an error statement is
> needed to justify the approximation.

> [!example] Radius and endpoints {#ex:power-series-interval}
> **Problem.** Find the interval of convergence for `sum ((x-2)^n)/n`.
> **Setup.** The center is `2`. Use the ratio/root behavior for the radius,
> then test endpoints.
> **Steps.**
> 1. The series behaves like `sum r^n/n` with `r=x-2`, so convergence requires `|x-2| < 1`.
> 2. The open interval is `(1,3)`.
> 3. At `x=1`, the series is `sum (-1)^n/n`, which converges conditionally.
> 4. At `x=3`, the series is `sum 1/n`, which diverges.
> **Answer.** The interval of convergence is `[1,3)`.
> **Check.** The endpoints were checked separately; the radius alone was not
> treated as the full answer.

> [!example] Transforming a known series {#ex:taylor-known-series}
> **Problem.** Build a power series for `1/(1+x^2)` and state where it is
> valid.
> **Setup.** Start from `1/(1-u) = sum u^n` for `|u|<1`.
> **Steps.**
> 1. Substitute `u=-x^2`.
> 2. Then `1/(1+x^2) = sum (-x^2)^n = sum (-1)^n x^(2n)`.
> 3. The condition `|-x^2|<1` gives `|x|<1`.
> **Answer.** The series is `sum (-1)^n x^(2n)` for `-1<x<1`.
> **Check.** The convergence condition was transformed with the series.

> [!example] Constructing a Maclaurin series from derivatives {#ex:maclaurin-from-derivatives}
> **Problem.** Build the Maclaurin series for `e^(2x)`.
> **Setup.** Use the Taylor coefficient formula `f^(n)(0)/n!`.
> **Steps.**
> 1. If `f(x)=e^(2x)`, then `f^(n)(x)=2^n e^(2x)`.
> 2. Therefore `f^(n)(0)=2^n`.
> 3. The Maclaurin series is `sum_(n=0)^infinity (2^n/n!)x^n`.
> **Answer.** `e^(2x)=sum_(n=0)^infinity (2x)^n/n!` for all real `x`.
> **Check.** The coefficients came from derivatives at the center, not from
> pattern guessing alone.

> [!example] Differentiating a power series {#ex:power-series-differentiate}
> **Problem.** Use `1/(1-x)=sum_(n=0)^infinity x^n` to find a series for
> `1/(1-x)^2`.
> **Setup.** Differentiate both sides inside the interval `|x|<1`.
> **Steps.**
> 1. `d/dx[1/(1-x)] = 1/(1-x)^2`.
> 2. `d/dx[sum_(n=0)^infinity x^n] = sum_(n=1)^infinity n x^(n-1)`.
> 3. The radius remains `1`; endpoints still require separate attention if
>    needed.
> **Answer.** `1/(1-x)^2=sum_(n=1)^infinity n x^(n-1)` for `|x|<1`.
> **Check.** Term-by-term differentiation was used only inside the convergence
> interval.

> [!example] Integrating a power series {#ex:power-series-integrate}
> **Problem.** Build a series for `ln(1+x)` from the geometric series.
> **Setup.** Since `1/(1+x)=1/(1-(-x))`, start with
> `sum_(n=0)^infinity (-1)^n x^n` for `|x|<1`.
> **Steps.**
> 1. Integrate term by term from `0` to `x`.
> 2. `int_0^x 1/(1+t) dt = ln(1+x)`.
> 3. The series becomes `sum_(n=0)^infinity (-1)^n x^(n+1)/(n+1)`.
> **Answer.** `ln(1+x)=x-x^2/2+x^3/3-x^4/4+...` for `-1<x<=1`.
> **Check.** The endpoint `x=1` is added by an alternating-series check; the
> endpoint `x=-1` diverges.

> [!example] Certified Taylor approximation {#ex:taylor-remainder-bound}
> **Problem.** Approximate `sin(0.2)` with `x-x^3/6` and bound the error.
> **Setup.** The next nonzero term in the alternating Maclaurin series for
> sine has magnitude `x^5/120`.
> **Steps.**
> 1. The approximation is `0.2 - 0.2^3/6 = 0.198666...`.
> 2. The alternating remainder is at most `0.2^5/120`.
> 3. This bound is about `0.00000267`.
> **Answer.** `sin(0.2)` is approximately `0.198666...` with error less than
> `2.7e-6`.
> **Check.** The decimal is paired with an explicit tail bound.

## Practice

1. Find the radius and interval of convergence for a power series, including
   endpoint tests.
2. Transform a known geometric, exponential, sine, cosine, or logarithmic
   series and state its validity interval.
3. Differentiate or integrate a power series inside its interval of
   convergence and update the represented function.
4. Use an alternating or Taylor remainder estimate to justify a finite
   approximation.
5. Diagnose a solution that reports only the radius or ignores an endpoint.

## Replies

To the first objection: power series behave like polynomials only inside their
convergence interval. To the second: the ratio test gives the radius, not the
endpoint decisions. To the third: a Taylor polynomial without an error bound is
only a formal truncation, not a certified approximation.
