---
title: Sequences And Series
status: tested
sources:
  - algebra-foundations-repo-derived section 13
kg_deps:
  def:sequence:
    - def:algebra-foundations-sequences-and-series
  def:series:
    - def:sequence
  def:sigma-notation:
    - def:series
  def:arithmetic-sequence:
    - def:sequence
  def:geometric-sequence:
    - def:sequence
  thm:arithmetic-explicit-recursive-conversion:
    - def:arithmetic-sequence
  thm:geometric-explicit-recursive-conversion:
    - def:geometric-sequence
  thm:arithmetic-finite-sum:
    - def:arithmetic-sequence
    - def:sigma-notation
  thm:finite-geometric-sum:
    - def:geometric-sequence
    - def:sigma-notation
  prop:binomial-sequence-bridge:
    - def:sequence
  thm:sequences-and-series-verification-test:
    - thm:arithmetic-finite-sum
    - thm:finite-geometric-sum
exports:
  - def:algebra-foundations-sequences-and-series
  - def:sequence
  - def:series
  - def:sigma-notation
  - def:arithmetic-sequence
  - def:geometric-sequence
  - thm:arithmetic-explicit-recursive-conversion
  - thm:geometric-explicit-recursive-conversion
  - thm:arithmetic-finite-sum
  - thm:finite-geometric-sum
  - prop:binomial-sequence-bridge
  - thm:sequences-and-series-verification-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner work with sequences and series without confusing a list of terms, a rule for terms, and a sum of terms?

## Learning Targets

- Distinguish a sequence from a finite or infinite series.
- Read and write sequence rules using correct index bounds.
- Find common differences and common ratios.
- Convert arithmetic and geometric sequences between recursive and explicit forms.
- Compute finite arithmetic sums and finite geometric sums.
- Use sigma notation as compact sum notation, not as a new operation.
- Model simple repeated-change situations with arithmetic or geometric structure.
- Recognize the binomial theorem as a bridge to coefficient sequences, not as the main method of this chapter.

## Prerequisites

This chapter uses function notation, exponents, linear expressions, exponential expressions, and equation solving. The new point is indexing: the subscript \(n\) names a position in an ordered list, not an ordinary multiplier.

## Objections

One objection says that a sequence is only a table, so formulas add unnecessary notation.

Another objection says that a series is only a sum, so sigma notation and index bounds are decorative.

## On The Contrary

A sequence asks for terms by position. A series asks for a sum of terms. The formulas are reliable only when the first index, last index, and pattern are visible.

## Main Answer

> [!def] Sequences And Series {#def:algebra-foundations-sequences-and-series}
> This chapter studies ordered lists of algebraic terms and sums made from those lists. A complete answer identifies the indexed terms, the rule that generates them, and the bounds of any sum.

> [!def] Sequence {#def:sequence}
> A sequence is an ordered list \(a_1,a_2,a_3,\ldots\) whose terms are indexed by positive integers, or by another stated integer range such as \(n=0,1,2,\ldots\).

> [!def] Series {#def:series}
> A series is a sum of sequence terms. A finite series has a first and last term; an infinite series continues without a last term.

> [!def] Sigma Notation {#def:sigma-notation}
> Sigma notation \(\sum_{k=m}^{n} a_k\) means add the terms \(a_m+a_{m+1}+\cdots+a_n\). The lower bound gives the first index, the upper bound gives the last index, and the expression after sigma gives the term rule.

The index is part of the meaning. For example, \(\sum_{k=1}^{4} 3k\) means \(3(1)+3(2)+3(3)+3(4)\), while \(\sum_{k=0}^{3} 3k\) means \(0+3+6+9\). Same term rule, different bounds, different sum.

| Object | Question to ask | Typical answer form |
|--------|-----------------|---------------------|
| Sequence | What is the term at position \(n\)? | \(a_n=\text{formula in }n\) or \(a_1\) plus recursion |
| Finite series | What is the sum from first index to last index? | \(S_n\), expanded sum, or sigma notation |
| Arithmetic pattern | What constant amount is added each step? | common difference \(d\) |
| Geometric pattern | What constant factor is multiplied each step? | common ratio \(r\) |

### Arithmetic Sequences

> [!def] Arithmetic Sequence {#def:arithmetic-sequence}
> An arithmetic sequence is a sequence whose consecutive terms differ by a constant amount \(d\). Equivalently, \(a_{n+1}-a_n=d\) for every allowed index \(n\).

The recursive form records the starting term and repeated move:
\[
a_1=\text{first term}, \qquad a_n=a_{n-1}+d \text{ for } n\ge 2.
\]
The explicit form records the direct term rule:
\[
a_n=a_1+(n-1)d.
\]

> [!thm] Arithmetic Recursive Explicit Conversion {#thm:arithmetic-explicit-recursive-conversion}
> If an arithmetic sequence starts at \(a_1\) and has common difference \(d\), then its explicit rule is \(a_n=a_1+(n-1)d\), and that explicit rule gives the recursive relation \(a_n=a_{n-1}+d\) for \(n\ge 2\).
> [!proof]
> Moving from term \(1\) to term \(n\) requires \(n-1\) equal steps. Each step adds \(d\), so \(a_n=a_1+(n-1)d\). Conversely, \(a_n-a_{n-1}=[a_1+(n-1)d]-[a_1+(n-2)d]=d\), which is the recursive condition.

> [!example] Arithmetic common difference {#ex:arithmetic-common-difference}
> **Problem.** Find the common difference and an explicit rule for \(7,11,15,19,\ldots\).
> **Setup.** Check consecutive differences before writing a rule.
> **Steps.**
> 1. Compute \(11-7=4\), \(15-11=4\), and \(19-15=4\).
> 2. The first term is \(a_1=7\) and the common difference is \(d=4\).
> 3. Use \(a_n=a_1+(n-1)d\), giving \(a_n=7+4(n-1)\).
> **Answer.** \(d=4\) and \(a_n=7+4(n-1)=4n+3\) for \(n\ge 1\).
> **Check.** \(a_1=7\), \(a_2=11\), and \(a_3=15\), matching the given terms.

> [!example] Recursive to explicit arithmetic {#ex:recursive-to-explicit-arithmetic}
> **Problem.** Convert \(a_1=12\), \(a_n=a_{n-1}-5\) for \(n\ge 2\), into an explicit rule and find \(a_8\).
> **Setup.** The recurrence subtracts \(5\) each step, so \(d=-5\).
> **Steps.**
> 1. Use \(a_n=a_1+(n-1)d\).
> 2. Substitute \(a_1=12\) and \(d=-5\) to get \(a_n=12-5(n-1)\).
> 3. Evaluate \(a_8=12-5(7)=-23\).
> **Answer.** \(a_n=12-5(n-1)\), so \(a_8=-23\).
> **Check.** Listing terms gives \(12,7,2,-3,-8,-13,-18,-23\), so the eighth term agrees.

### Geometric Sequences

> [!def] Geometric Sequence {#def:geometric-sequence}
> A geometric sequence is a sequence whose consecutive nonzero terms have a constant ratio \(r\). Equivalently, \(a_{n+1}=r a_n\) for every allowed index \(n\).

The recursive form is
\[
a_1=\text{first term}, \qquad a_n=r a_{n-1} \text{ for } n\ge 2.
\]
The explicit form is
\[
a_n=a_1 r^{n-1}.
\]

> [!thm] Geometric Recursive Explicit Conversion {#thm:geometric-explicit-recursive-conversion}
> If a geometric sequence starts at \(a_1\) and has common ratio \(r\), then its explicit rule is \(a_n=a_1r^{n-1}\), and that explicit rule gives the recursive relation \(a_n=r a_{n-1}\) for \(n\ge 2\).
> [!proof]
> Moving from term \(1\) to term \(n\) requires \(n-1\) multiplications by \(r\), so \(a_n=a_1r^{n-1}\). Conversely, \(a_n/a_{n-1}=a_1r^{n-1}/(a_1r^{n-2})=r\) when the terms involved are nonzero.

> [!example] Geometric common ratio {#ex:geometric-common-ratio}
> **Problem.** Find the common ratio and an explicit rule for \(3,12,48,192,\ldots\).
> **Setup.** Check ratios of consecutive nonzero terms.
> **Steps.**
> 1. Compute \(12/3=4\), \(48/12=4\), and \(192/48=4\).
> 2. The first term is \(a_1=3\) and the common ratio is \(r=4\).
> 3. Use \(a_n=a_1r^{n-1}\), giving \(a_n=3\cdot 4^{n-1}\).
> **Answer.** \(r=4\) and \(a_n=3\cdot 4^{n-1}\) for \(n\ge 1\).
> **Check.** \(a_1=3\), \(a_2=12\), and \(a_3=48\), matching the given terms.

### Finite Sums

For a finite sequence \(a_1,\ldots,a_n\), write
\[
S_n=a_1+a_2+\cdots+a_n.
\]
The symbol \(S_n\) names the sum of the first \(n\) terms. It does not name the \(n\)th term.

> [!thm] Arithmetic Finite Sum {#thm:arithmetic-finite-sum}
> The sum of the first \(n\) terms of an arithmetic sequence is \(S_n=\frac{n}{2}(a_1+a_n)\). Since \(a_n=a_1+(n-1)d\), the same sum is \(S_n=\frac{n}{2}[2a_1+(n-1)d]\).
> [!proof]
> Write the sum forward and backward. Pairing corresponding terms gives \(a_1+a_n\), \(a_2+a_{n-1}\), and so on; every pair has the same total because the sequence is arithmetic. The two written sums have total \(2S_n=n(a_1+a_n)\), so \(S_n=\frac{n}{2}(a_1+a_n)\).

> [!example] Arithmetic finite sum {#ex:arithmetic-finite-sum}
> **Problem.** Find the sum of the first \(20\) terms of \(5,8,11,14,\ldots\).
> **Setup.** This is arithmetic with \(a_1=5\), \(d=3\), and \(n=20\).
> **Steps.**
> 1. Find the last term: \(a_{20}=5+19(3)=62\).
> 2. Use \(S_n=\frac{n}{2}(a_1+a_n)\).
> 3. Compute \(S_{20}=\frac{20}{2}(5+62)=10\cdot 67=670\).
> **Answer.** The sum of the first \(20\) terms is \(670\).
> **Check.** The average of first and last terms is \(33.5\), and \(20\cdot 33.5=670\).

> [!thm] Finite Geometric Sum {#thm:finite-geometric-sum}
> If \(a_1,a_1r,a_1r^2,\ldots,a_1r^{n-1}\) is a finite geometric sequence and \(r\ne 1\), then \(S_n=a_1\frac{1-r^n}{1-r}\). If \(r=1\), then \(S_n=na_1\).
> [!proof]
> Let \(S_n=a_1+a_1r+\cdots+a_1r^{n-1}\). Multiplying by \(r\) gives \(rS_n=a_1r+a_1r^2+\cdots+a_1r^n\). Subtracting cancels the middle terms, so \(S_n-rS_n=a_1-a_1r^n\). Thus \(S_n(1-r)=a_1(1-r^n)\). If \(r\ne 1\), divide by \(1-r\). If \(r=1\), each term equals \(a_1\), so the sum is \(na_1\).

> [!example] Finite geometric series {#ex:finite-geometric-series}
> **Problem.** Find \(4+12+36+108+324\).
> **Setup.** This is a finite geometric series with \(a_1=4\), \(r=3\), and \(n=5\).
> **Steps.**
> 1. Use \(S_n=a_1\frac{1-r^n}{1-r}\) because \(r\ne 1\).
> 2. Substitute to get \(S_5=4\frac{1-3^5}{1-3}\).
> 3. Compute \(S_5=4\frac{1-243}{-2}=4\cdot 121=484\).
> **Answer.** \(4+12+36+108+324=484\).
> **Check.** Direct addition gives \(4+12+36+108+324=484\).

### Sigma Notation And Modeling

Sigma notation compresses a sum, but it does not remove the need to inspect the first and last terms.

> [!example] Sigma index bounds {#ex:sigma-index-bounds}
> **Problem.** Expand and evaluate \(\sum_{k=2}^{5}(3k-1)\).
> **Setup.** The index starts at \(2\) and ends at \(5\).
> **Steps.**
> 1. Substitute \(k=2,3,4,5\) into \(3k-1\).
> 2. Expand the sum as \(5+8+11+14\).
> 3. Add to get \(38\).
> **Answer.** \(\sum_{k=2}^{5}(3k-1)=38\).
> **Check.** There are \(5-2+1=4\) terms, and the expansion has four terms.

> [!example] Geometric modeling {#ex:geometric-modeling}
> **Problem.** A newsletter has \(120\) readers in week \(1\), and readership doubles each week. Model week \(n\), then find the total reader-count entries recorded over the first \(6\) weeks.
> **Setup.** Weekly readership entries form a geometric sequence with \(a_1=120\) and \(r=2\).
> **Steps.**
> 1. The week \(n\) model is \(a_n=120\cdot 2^{n-1}\).
> 2. The first \(6\) weeks form a finite geometric sum with \(n=6\).
> 3. Compute \(S_6=120\frac{1-2^6}{1-2}=120(63)=7560\).
> **Answer.** \(a_n=120\cdot 2^{n-1}\), and the first \(6\) entries sum to \(7560\).
> **Check.** The entries are \(120,240,480,960,1920,3840\), whose sum is \(7560\).

### Binomial Theorem Bridge

> [!prop] Binomial Sequence Bridge {#prop:binomial-sequence-bridge}
> In an algebra foundations setting, the binomial theorem can be read as a finite sequence of terms indexed by \(k\): \((x+y)^n=\sum_{k=0}^{n}\binom{n}{k}x^{n-k}y^k\). This chapter uses that identity only as a bridge to indexed finite sums, not as a required method for arithmetic or geometric sequences.
> [!proof]
> For a fixed nonnegative integer \(n\), the index \(k\) runs from \(0\) through \(n\). Each value of \(k\) determines one term. Therefore the right side is a finite series with explicit bounds.

> [!example] Binomial coefficient sequence {#ex:binomial-coefficient-sequence}
> **Problem.** Read the coefficients of \((x+y)^4\) as a finite sequence.
> **Setup.** The binomial coefficients are \(\binom{4}{k}\) for \(k=0,1,2,3,4\).
> **Steps.**
> 1. List the coefficients \(\binom{4}{0},\binom{4}{1},\binom{4}{2},\binom{4}{3},\binom{4}{4}\).
> 2. Evaluate them as \(1,4,6,4,1\).
> 3. Interpret the full expansion as \(\sum_{k=0}^{4}\binom{4}{k}x^{4-k}y^k\).
> **Answer.** The coefficient sequence is \(1,4,6,4,1\).
> **Check.** The bounds \(k=0\) through \(4\) give five terms, matching degree \(4\) plus one.

> [!thm] Sequences And Series Verification Test {#thm:sequences-and-series-verification-test}
> Work with sequences and series is complete when it states the first index, identifies arithmetic or geometric structure when used, records recursive and explicit forms as needed, names the sum bounds, applies the correct finite-sum formula, and checks the result against the original terms.
> [!proof]
> The first index fixes how position is counted. The common difference or common ratio determines the sequence type. Recursive and explicit forms describe the same terms from different directions. Sum bounds determine which terms are included. Formula checks against first terms, last terms, or direct expansion prevent applying a memorized pattern to the wrong object.

## Common Failure Modes

- Treating \(a_n\) and \(S_n\) as the same object.
- Using \(a_n=a_1+nd\) instead of \(a_n=a_1+(n-1)d\) when indexing begins at \(1\).
- Using the geometric sum formula when the terms have a common difference instead of a common ratio.
- Dropping sigma bounds and changing which terms are included.
- Reporting a common ratio from terms that include zero without checking the recursive relation.
- Applying an infinite-series idea to a finite sum without stating why.

## Practice Directions

- Always write the first index and first term before choosing a formula.
- For arithmetic data, subtract consecutive terms; for geometric data, divide consecutive nonzero terms.
- Convert recursive to explicit rules by counting how many steps occur after the first term.
- For sigma notation, expand the first two and last term before evaluating.
- For a model, state what \(n\), \(a_n\), and \(S_n\) measure.

## Replies

To the first objection: a table can show several terms, but a formula states how position controls the terms. The formula is what allows distant terms and sums to be computed without extending the table by hand.

To the second objection: sigma notation records the exact terms being added. Without bounds, a sum can silently start or stop in the wrong place, which changes the answer.
