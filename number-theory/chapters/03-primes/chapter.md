---
title: Primes
status: tested
sources:
  - number-theory-repo-derived section 3
kg_deps:
  def:number-theory-prime:
    - def:number-theory-divisibility
  def:number-theory-composite:
    - def:number-theory-prime
  def:number-theory-prime-factorization:
    - def:number-theory-prime
  def:number-theory-prime-counting-function:
    - def:number-theory-prime
  thm:number-theory-prime-divisor-exists:
    - def:number-theory-prime
    - def:number-theory-composite
  thm:number-theory-infinitely-many-primes:
    - thm:number-theory-prime-divisor-exists
    - def:number-theory-divisibility
  thm:number-theory-fundamental-theorem-arithmetic:
    - thm:number-theory-prime-divisor-exists
    - thm:number-theory-euclid-lemma
  thm:number-theory-gcd-lcm-prime-exponents:
    - thm:number-theory-fundamental-theorem-arithmetic
    - def:number-theory-gcd
    - def:number-theory-lcm
  thm:number-theory-primes-test:
    - def:number-theory-prime
    - thm:number-theory-infinitely-many-primes
    - thm:number-theory-fundamental-theorem-arithmetic
exports:
  - def:number-theory-prime
  - def:number-theory-composite
  - def:number-theory-prime-factorization
  - def:number-theory-prime-counting-function
  - thm:number-theory-prime-divisor-exists
  - thm:number-theory-infinitely-many-primes
  - thm:number-theory-fundamental-theorem-arithmetic
  - thm:number-theory-gcd-lcm-prime-exponents
  - thm:number-theory-primes-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should primes explain factorization, divisibility, and the first evidence
that the integers have a large-scale arithmetic structure?

## Learning Targets

- Distinguish primes, composites, units, and arbitrary integers.
- Prove that every integer greater than `1` has a prime divisor.
- Prove Euclid's theorem that there are infinitely many primes.
- State and use the fundamental theorem of arithmetic with a clear uniqueness
  argument.
- Compute prime factorizations, greatest common divisors, and least common
  multiples from prime exponents.
- Read basic prime-distribution statements as orientation rather than as
  license to guess primality from a pattern.

## Prerequisites

This chapter uses divisibility, gcd, lcm, Bezout identity, Euclid's lemma, and
congruence notation from the preceding chapters. The source spine is the
repository-owned Number Theory scope note [cite: number-theory-repo-derived].

## Objections

One objection says that primes are merely the atoms of multiplication, so a
list of small primes and a factoring procedure should be enough.

Another objection says that prime distribution belongs only to analytic number
theory, so an early chapter should avoid statements about how often primes
occur.

## On The Contrary

The same object that certifies factorization also resists any finite list.
Thus primes are both local tools for divisibility and global evidence that the
integers do not run out of new arithmetic information.

## Main Answer

> [!def] Prime Integer {#def:number-theory-prime}
> A prime is an integer `p > 1` whose positive divisors are exactly `1` and
> `p`.

> [!def] Composite Integer {#def:number-theory-composite}
> A composite integer is an integer `n > 1` that is not prime. Equivalently,
> `n = ab` for some integers `a` and `b` with `1 < a < n` and `1 < b < n`.

The integers `1` and `-1` are units, not primes. Negative integers are not
called prime in this book, though their signs can be separated from their
positive prime factors. For example,

`-84 = -1 * 2^2 * 3 * 7`.

This convention prevents a sign from masquerading as a new factorization.

### Prime Divisors

> [!thm] Existence of a Prime Divisor {#thm:number-theory-prime-divisor-exists}
> Every integer `n > 1` has at least one prime divisor.

> [!proof]
> If `n` is prime, then `n` itself is a prime divisor of `n`. If `n` is not
> prime, then `n = ab` with `1 < a < n` and `1 < b < n`. If `a` is prime, it
> is a prime divisor of `n`. If `a` is composite, repeat the same argument
> with a proper factor of `a`. The positive integers strictly decrease at each
> composite replacement, so the process must stop. It stops only at a prime,
> and that prime divides `n`.

This proof is the first factorization engine. It does not yet say that the
full factorization is unique, only that a prime must appear.

### Infinitely Many Primes

> [!thm] Euclid's Theorem {#thm:number-theory-infinitely-many-primes}
> There are infinitely many primes.

> [!proof]
> Suppose that only finitely many primes exist, and list them as
> `p_1, p_2, ..., p_k`. Form
>
> `N = p_1 p_2 ... p_k + 1`.
>
> The integer `N` is greater than `1`, so it has a prime divisor `q`. Since the
> list was assumed to contain every prime, `q = p_i` for some `i`. Then `q`
> divides the product `p_1 p_2 ... p_k`, and `q` also divides `N`. Therefore
> `q` divides their difference
>
> `N - p_1 p_2 ... p_k = 1`,
>
> which is impossible for a prime `q > 1`. The finite-list assumption is false.
> Hence there are infinitely many primes.

The construction does not prove that `p_1 p_2 ... p_k + 1` is always prime.
It proves that some prime outside the proposed list must divide it. For
example,

`2 * 3 * 5 * 7 * 11 * 13 + 1 = 30031 = 59 * 509`.

The number `30031` is composite, but its prime divisors are still absent from
the original list.

> [!example] Using Euclid's construction {#ex:euclid-new-prime}
> **Problem.** Starting from the primes `2, 3, 5, 7`, produce evidence that the
> list is incomplete.
>
> **Setup.** Use Euclid's construction: multiply the listed primes and add
> `1`.
>
> **Steps.**
> 1. Form `N = 2 * 3 * 5 * 7 + 1 = 211`.
> 2. Observe that division by any listed prime leaves remainder `1`.
> 3. Test possible prime divisors up to `sqrt(211)`.
>
> **Answer.** The original list is incomplete. In this case `211` is itself
> prime.
>
> **Check.** It is enough to test possible prime divisors up to `sqrt(211)`.
> Since `sqrt(211) < 15`, test `2, 3, 5, 7, 11, 13`; none divides `211`.

### Prime Factorization

> [!def] Prime Factorization {#def:number-theory-prime-factorization}
> A prime factorization of an integer `n > 1` is an expression
>
> `n = p_1 p_2 ... p_r`
>
> in which each `p_i` is prime. The same factorization may be grouped as
> `n = q_1^{e_1} q_2^{e_2} ... q_s^{e_s}`, where the `q_i` are distinct primes
> and each exponent `e_i` is positive.

> [!thm] Fundamental Theorem of Arithmetic {#thm:number-theory-fundamental-theorem-arithmetic}
> Every integer `n > 1` has a prime factorization, and that factorization is
> unique up to the order of the prime factors.

> [!proof]
> Existence follows by induction on `n`. If `n` is prime, it is already a
> one-factor prime factorization. If `n` is composite, write `n = ab` with
> `1 < a < n` and `1 < b < n`. By induction, both `a` and `b` factor into
> primes, and multiplying those lists gives a prime factorization of `n`.
>
> For uniqueness, suppose
>
> `n = p_1 p_2 ... p_r = q_1 q_2 ... q_s`
>
> where every `p_i` and `q_j` is prime. The prime `p_1` divides the product
> `q_1 q_2 ... q_s`. Repeated use of Euclid's lemma gives `p_1 | q_j` for
> some `j`. Since `q_j` is prime and `p_1 > 1`, this forces `p_1 = q_j`.
> Remove this common prime factor from both products. Repeating the argument
> pairs every prime on the left with an equal prime on the right. Therefore the
> two factorizations contain exactly the same primes with exactly the same
> multiplicities, possibly in a different order.

The uniqueness proof is where the word "prime" does real work. A composite
factor can divide a product without dividing either factor: `6 | 2 * 3`, but
`6` divides neither `2` nor `3`. Euclid's lemma blocks that failure for primes.

> [!example] Factoring and checking {#ex:factor-924}
> **Problem.** Factor `924`.
>
> **Setup.** Divide by small prime factors until only prime factors remain.
>
> **Steps.**
> 1. Write `924 = 2 * 462`.
> 2. Write `462 = 2 * 231`.
> 3. Write `231 = 3 * 77`.
> 4. Write `77 = 7 * 11`.
> 5. Collect the factors as `2^2 * 3 * 7 * 11`.
>
> **Answer.** `924 = 2^2 * 3 * 7 * 11`.
>
> **Check.** Multiplying back gives `4 * 3 * 7 * 11 = 924`. The possible
> leftover factor after removing `2^2 * 3 * 7` is `11`, which is prime.

### Gcd and Lcm from Prime Exponents

Prime factorization turns gcd and lcm into exponent comparisons. If

`a = p_1^{alpha_1} ... p_s^{alpha_s}`

and

`b = p_1^{beta_1} ... p_s^{beta_s}`,

where missing primes are assigned exponent `0`, then

`gcd(a,b) = p_1^{min(alpha_1,beta_1)} ... p_s^{min(alpha_s,beta_s)}`

and

`lcm(a,b) = p_1^{max(alpha_1,beta_1)} ... p_s^{max(alpha_s,beta_s)}`.

> [!thm] Gcd and Lcm by Prime Exponents {#thm:number-theory-gcd-lcm-prime-exponents}
> For positive integers `a` and `b`, the gcd uses the smaller exponent of each
> prime appearing in `a` or `b`, while the lcm uses the larger exponent.

> [!proof]
> A prime power `p^e` divides `a` exactly when `e` is no larger than the
> exponent of `p` in the prime factorization of `a`. Therefore a common
> divisor of `a` and `b` can use at most the smaller of the two exponents for
> each prime. Taking all those smaller exponents gives the greatest such common
> divisor. The same reasoning for common multiples says that a common multiple
> must contain at least the larger exponent for each prime; taking exactly
> those larger exponents gives the least common multiple.

> [!example] Gcd and lcm from exponents {#ex:prime-exponent-gcd-lcm}
> **Problem.** Compute `gcd(756, 1980)` and `lcm(756, 1980)` by prime
> factorization.
>
> **Setup.** Use minimum exponents for the gcd and maximum exponents for the
> lcm.
>
> **Steps.**
> 1. Factor `756 = 2^2 * 3^3 * 7`.
> 2. Factor `1980 = 2^2 * 3^2 * 5 * 11`.
> 3. Use minimum exponents to get `2^2 * 3^2 = 36`.
> 4. Use maximum exponents to get `2^2 * 3^3 * 5 * 7 * 11 = 41580`.
>
> **Answer.** `gcd(756,1980) = 36` and `lcm(756,1980) = 41580`.
>
> **Check.** `36 * 41580 = 756 * 1980`, as expected for positive integers.

### Distribution Orientation

> [!def] Prime Counting Function {#def:number-theory-prime-counting-function}
> The prime counting function `pi(x)` is the number of primes `p` with
> `p <= x`.

This chapter does not prove the prime number theorem. It uses three modest
distribution facts as orientation.

First, primes do not stop; Euclid's theorem proves `pi(x)` grows without
bound. Second, primes become less frequent in a broad sense: among larger
integers, divisibility by small primes eliminates many candidates. Third,
local patterns are not enough. Except for `2`, every prime is odd; except for
`2` and `3`, every prime is congruent to `1` or `5` modulo `6`. The converse
is false: `25` and `35` are congruent to `1` and `5` modulo `6`, but both are
composite.

The right use of distribution information at this stage is diagnostic. It
helps choose tests and form expectations, but a primality claim still needs a
divisibility proof.

> [!example] Distribution is not primality {#ex:mod-six-candidates}
> **Problem.** Decide whether the statement "every integer congruent to `1` or
> `5` modulo `6` is prime" is true.
>
> **Setup.** A necessary residue condition may still fail to be sufficient.
>
> **Steps.**
> 1. Check the candidate `25`.
> 2. Note that `25` is congruent to `1` modulo `6`.
> 3. Factor `25 = 5^2`.
>
> **Answer.** The statement is false.
>
> **Check.** Congruence modulo `6` gives a necessary condition for primes
> greater than `3`, not a sufficient condition.

### Working Method

To solve a prime problem, use this order.

1. Decide whether the claim is about primality, factorization, divisibility, or
   distribution.
2. If proving existence, use descent or induction until a prime divisor
   appears.
3. If proving uniqueness, use Euclid's lemma to force one prime factor to
   match another.
4. If computing gcd or lcm, factor first, then compare exponents.
5. If using a pattern such as oddness or residues modulo `6`, state whether it
   is necessary, sufficient, or merely heuristic.

> [!thm] Primes Test {#thm:number-theory-primes-test}
> A solution using primes is complete when it separates units and composites
> from primes, proves or verifies the needed prime divisibility claim, and
> checks factorization or distribution statements against divisibility.

> [!proof]
> The definition of prime gives the allowed divisors. The existence theorem
> supplies at least one prime divisor for each integer greater than `1`.
> Euclid's theorem rules out finite-list reasoning. The fundamental theorem of
> arithmetic makes prime factorization a certificate rather than a guess.
> Therefore a complete solution must name which of these roles the primes are
> playing and verify the corresponding divisibility condition.

## Common Failure Modes

The first failure is treating `1` as prime. If `1` were allowed as a prime,
uniqueness would fail because `6 = 2 * 3 = 1 * 2 * 3 = 1^5 * 2 * 3`.

The second failure is thinking Euclid's construction always produces a prime.
It produces a number with a prime divisor outside the proposed finite list.

The third failure is using a necessary residue condition as a primality test.
Numbers congruent to `1` or `5` modulo `6` are candidates, not guaranteed
primes.

## Practice Directions

The exercise sidecar includes factoring computations, proof tasks, a
distribution counterexample, synthesis using gcd/lcm, and error diagnosis.
Each solution should end by naming the divisibility or factorization
certificate that makes the answer more than pattern recognition.

## Replies

To the first objection: factoring procedures are useful because the
fundamental theorem of arithmetic proves that the output is unique. Without
the proof, a factorization is only a plausible decomposition.

To the second objection: detailed prime distribution can wait, but the learner
needs early orientation. Euclid's theorem, residue filters, and counterexamples
to naive patterns show how primes are both structured and resistant to simple
guessing.
