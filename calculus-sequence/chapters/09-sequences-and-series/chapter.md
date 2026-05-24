---
title: Sequences And Series
status: tested
sources:
  - calculus-sequence-repo-derived §9
kg_deps:
  def:calculus-sequence-sequences-and-series:
    - def:calculus-sequence-limit
  def:calculus-sequence-sequence-convergence:
    - def:calculus-sequence-sequences-and-series
  def:calculus-sequence-series:
    - def:calculus-sequence-sequence-convergence
  def:calculus-sequence-convergence-test:
    - def:calculus-sequence-series
  thm:calculus-sequence-sequences-and-series-test:
    - def:calculus-sequence-convergence-test
exports:
  - def:calculus-sequence-sequences-and-series
  - def:calculus-sequence-sequence-convergence
  - def:calculus-sequence-series
  - def:calculus-sequence-convergence-test
  - thm:calculus-sequence-sequences-and-series-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can infinitely many terms produce a finite answer?

## Objections

One objection says that if the terms of a series go to zero, then the series
must converge. Another says that all convergence tests are interchangeable.
Another says that numerical partial sums are enough evidence without a named
test.

## On The Contrary

A series converges only when its sequence of partial sums converges; individual
terms tending to zero is necessary but not sufficient.

## Main Answer

> [!def] Sequences and series {#def:calculus-sequence-sequences-and-series}
> A sequence is an ordered list of numbers indexed by integers, and a series is
> the limit problem formed by adding the terms of a sequence.

The notation `a_n` names the nth term. The notation `sum a_n` asks about the
limit of partial sums `s_N = a_1 + ... + a_N`. This distinction matters: the
terms of the harmonic series tend to zero, but its partial sums grow without
bound.

> [!def] Sequence convergence {#def:calculus-sequence-sequence-convergence}
> A sequence converges to `L` when its terms approach `L` as the index tends to
> infinity.

Sequence convergence is a limit question. Oscillation, unbounded growth, or
settling near two different values prevents convergence.

> [!def] Series {#def:calculus-sequence-series}
> A series `sum a_n` converges when the sequence of partial sums converges to a
> finite limit.

Geometric series and p-series are the first reference models. A geometric
series `sum ar^n` converges when `|r|<1`. A p-series `sum 1/n^p` converges when
`p>1` and diverges when `p <= 1`.

> [!def] Convergence test {#def:calculus-sequence-convergence-test}
> A convergence test is a theorem that compares a series to a known behavior or
> analyzes the terms strongly enough to decide convergence or divergence.

Choose the test from the structure. Positive decreasing terms may suggest the
integral test. A series comparable to a p-series or geometric series suggests
comparison. Alternating signs suggest the alternating series test. Factorials
or powers depending on `n` suggest ratio or root tests.

| Visible structure | First test to try | What it can prove |
|---|---|---|
| `a_n` does not approach `0` | nth-term divergence test | divergence only |
| `ar^n` or a constant ratio | geometric series | exact sum when `\|r\|<1` |
| `1/n^p` behavior | p-series or comparison | convergence for `p>1`, divergence for `p<=1` |
| positive decreasing term like `f(n)` | integral test | convergence or divergence with an improper integral |
| bounded above/below by a model series | direct or limit comparison | transfer behavior from a known positive series |
| alternating signs with decreasing magnitudes | alternating series test | convergence and remainder estimate |
| factorials, exponentials, products in `n` | ratio test | absolute convergence, divergence, or inconclusive |
| nth powers such as `(b_n)^n` | root test | absolute convergence, divergence, or inconclusive |

> [!thm] Sequences and series test {#thm:calculus-sequence-sequences-and-series-test}
> A series solution is complete when it identifies the term structure, checks
> the basic term test, chooses a convergence test suited to that structure, and
> states whether the conclusion is convergence, absolute convergence,
> conditional convergence, or divergence.
> [!proof]
> The term test catches the necessary condition `a_n -> 0`. It cannot prove
> convergence by itself, so a structural test must follow. Comparison and
> integral tests use known positive models; alternating tests use monotone
> decreasing magnitudes; ratio and root tests measure exponential or factorial
> growth. The final classification records what the test actually proves.

> [!example] Divergence despite terms tending to zero {#ex:harmonic-warning}
> **Problem.** Explain why `sum 1/n` diverges even though `1/n -> 0`.
> **Setup.** Use the p-series model.
> **Steps.**
> 1. The terms satisfy `1/n -> 0`, so the term test does not force divergence.
> 2. The series is a p-series with `p=1`.
> 3. A p-series converges only when `p>1`.
> **Answer.** The harmonic series diverges.
> **Check.** The term limit being zero was treated as necessary, not sufficient.

> [!example] Sequence limit before series work {#ex:sequence-limit-rational}
> **Problem.** Decide whether `a_n=(3n^2-n)/(2n^2+5)` converges.
> **Setup.** This is a sequence, not a series. Compare leading powers.
> **Steps.**
> 1. Divide numerator and denominator by `n^2`.
> 2. `a_n=(3-1/n)/(2+5/n^2)`.
> 3. As `n` tends to infinity, the lower-order terms go to `0`.
> **Answer.** The sequence converges to `3/2`.
> **Check.** No summation sign appears, so no convergence test for series is
> needed.

> [!example] Geometric series with sum {#ex:geometric-series-sum}
> **Problem.** Find the sum of `sum_(n=0)^infinity 5(2/3)^n`.
> **Setup.** This is geometric with first term `5` and ratio `2/3`.
> **Steps.**
> 1. Check `|r|=2/3<1`, so the series converges.
> 2. Use `a/(1-r)` for a geometric series beginning at `n=0`.
> **Answer.** The sum is `5/(1-2/3)=15`.
> **Check.** A geometric formula is valid only after the ratio test `|r|<1`.

> [!example] Direct comparison {#ex:series-direct-comparison}
> **Problem.** Decide whether `sum 1/(n^2+4)` converges.
> **Setup.** Terms are positive and resemble `1/n^2`.
> **Steps.**
> 1. For `n>=1`, `n^2+4 >= n^2`.
> 2. Therefore `0 < 1/(n^2+4) <= 1/n^2`.
> 3. The p-series `sum 1/n^2` converges.
> **Answer.** The given series converges by direct comparison.
> **Check.** A smaller positive series under a convergent positive model also
> converges.

> [!example] Limit comparison {#ex:series-limit-comparison}
> **Problem.** Decide whether `sum (3n+1)/(n^2+2)` converges.
> **Setup.** The dominant behavior is `3n/n^2=3/n`, so compare with the
> harmonic series.
> **Steps.**
> 1. Compute `lim ((3n+1)/(n^2+2))/(1/n)`.
> 2. This equals `lim n(3n+1)/(n^2+2)=3`.
> 3. The comparison limit is positive and finite.
> **Answer.** The series diverges because `sum 1/n` diverges.
> **Check.** Limit comparison transfers behavior only for positive-term
> series.

> [!example] Integral test {#ex:series-integral-test}
> **Problem.** Decide whether `sum_(n=2)^infinity 1/(n ln n)` converges.
> **Setup.** The term comes from a positive decreasing function
> `f(x)=1/(x ln x)` on `x>=2`.
> **Steps.**
> 1. Test the improper integral `int_2^infinity dx/(x ln x)`.
> 2. Let `u=ln x`, so `du=dx/x`.
> 3. The integral becomes `int_(ln 2)^infinity du/u`, which diverges.
> **Answer.** The series diverges by the integral test.
> **Check.** The integral test required positivity, eventual decrease, and an
> improper integral.

> [!example] Alternating classification {#ex:alternating-series-classification}
> **Problem.** Classify `sum (-1)^(n+1)/n`.
> **Setup.** Check alternating behavior and absolute convergence separately.
> **Steps.**
> 1. The magnitudes `1/n` decrease to `0`, so the alternating series test gives convergence.
> 2. The absolute series is `sum 1/n`, which diverges.
> 3. Therefore the original series is not absolutely convergent.
> **Answer.** The series converges conditionally.
> **Check.** The answer distinguishes conditional from absolute convergence.

> [!example] Alternating estimate {#ex:alternating-estimate}
> **Problem.** How many terms of `sum_(n=1)^infinity (-1)^(n+1)/n^2` ensure
> error at most `0.01`?
> **Setup.** For alternating series with decreasing terms to zero, the error
> after `N` terms is at most the first omitted magnitude.
> **Steps.**
> 1. Need `1/(N+1)^2 <= 0.01`.
> 2. This means `(N+1)^2 >= 100`, so `N+1 >= 10`.
> **Answer.** Use at least `9` terms.
> **Check.** The estimate uses alternating cancellation, not absolute
> convergence.

> [!example] Ratio test {#ex:series-ratio-test}
> **Problem.** Decide whether `sum n!/3^n` converges.
> **Setup.** Factorials suggest the ratio test.
> **Steps.**
> 1. Compute `|a_(n+1)/a_n| = ((n+1)!/3^(n+1))/(n!/3^n)`.
> 2. This simplifies to `(n+1)/3`.
> 3. The limit is infinity, greater than `1`.
> **Answer.** The series diverges by the ratio test.
> **Check.** The terms themselves do not go to zero, consistent with
> divergence.

> [!example] Root test {#ex:series-root-test}
> **Problem.** Decide whether `sum ((2n+1)/(5n))^n` converges.
> **Setup.** The nth power suggests the root test.
> **Steps.**
> 1. Compute the nth root of the absolute term:
>    `((2n+1)/(5n))`.
> 2. Its limit is `2/5`.
> 3. Since `2/5<1`, the root test gives absolute convergence.
> **Answer.** The series converges absolutely.
> **Check.** The root test directly measures the exponential base.

## Practice

1. Decide whether a sequence converges, diverges, oscillates, or grows without
   bound.
2. Use the term test to detect divergence or to decide that more work is
   needed.
3. Choose among geometric, p-series, comparison, integral, alternating, ratio,
   and root tests.
4. Classify a series as absolutely convergent, conditionally convergent, or
   divergent.
5. Diagnose a solution that treats `a_n -> 0` as proof of convergence.

## Replies

To the first objection: terms tending to zero is only the first gate. To the
second: convergence tests have structural triggers and prove different kinds of
conclusions. To the third: partial sums can suggest behavior, but a convergence
claim needs a test that controls all later terms.
