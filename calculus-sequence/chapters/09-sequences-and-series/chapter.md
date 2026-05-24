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

> [!example] Alternating classification {#ex:alternating-series-classification}
> **Problem.** Classify `sum (-1)^(n+1)/n`.
> **Setup.** Check alternating behavior and absolute convergence separately.
> **Steps.**
> 1. The magnitudes `1/n` decrease to `0`, so the alternating series test gives convergence.
> 2. The absolute series is `sum 1/n`, which diverges.
> 3. Therefore the original series is not absolutely convergent.
> **Answer.** The series converges conditionally.
> **Check.** The answer distinguishes conditional from absolute convergence.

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
