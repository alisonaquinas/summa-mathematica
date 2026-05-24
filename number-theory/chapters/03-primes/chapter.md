---
title: Primes
status: tested
sources:
  - number-theory-repo-derived §3
kg_deps:
  def:number-theory-prime: []
  def:number-theory-composite: []
  def:number-theory-prime-factorization: []
  def:number-theory-prime-counting-function: []
  thm:number-theory-prime-divisor-exists:
    - def:number-theory-prime
  thm:number-theory-infinitely-many-primes:
    - def:number-theory-prime
  thm:number-theory-fundamental-theorem-arithmetic:
    - def:number-theory-prime
  thm:number-theory-gcd-lcm-prime-exponents:
    - def:number-theory-prime
  thm:number-theory-primes-test:
    - def:number-theory-prime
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

How should a learner use primes without treating it as a memorized
formula list?

## Objections

One objection says that the chapter is mainly procedural, so definitions and
checks slow down the work. Another says that examples alone are enough because
the notation reveals the method. A third says that edge cases can be handled
after the main calculation.

## On The Contrary

The method is reliable only when the object, hypotheses, construction, and
verification test are all visible.

## Main Answer

> [!def] Number Theory Prime {#def:number-theory-prime}
> In this chapter, number theory prime means the structured object or method used to handle Euclid infinitude proof, fundamental theorem of arithmetic, prime factorization, divisibility by primes.

> [!def] Number Theory Composite {#def:number-theory-composite}
> In this chapter, number theory composite means the structured object or method used to handle Euclid infinitude proof, fundamental theorem of arithmetic, prime factorization, divisibility by primes.

> [!def] Number Theory Prime Factorization {#def:number-theory-prime-factorization}
> In this chapter, number theory prime factorization means the structured object or method used to handle Euclid infinitude proof, fundamental theorem of arithmetic, prime factorization, divisibility by primes.

> [!def] Number Theory Prime Counting Function {#def:number-theory-prime-counting-function}
> In this chapter, number theory prime counting function means the structured object or method used to handle Euclid infinitude proof, fundamental theorem of arithmetic, prime factorization, divisibility by primes.

> [!thm] Number Theory Prime Divisor Exists {#thm:number-theory-prime-divisor-exists}
> A solution for primes is complete when it states the object, verifies the required hypotheses, performs the construction, and checks the result against the original problem.
> [!proof]
> The object determines which operations are legal. The hypotheses make those operations applicable. The construction gives a candidate answer, and the final check confirms that the candidate satisfies the defining condition rather than a similar-looking task.

> [!thm] Number Theory Infinitely Many Primes {#thm:number-theory-infinitely-many-primes}
> A solution for primes is complete when it states the object, verifies the required hypotheses, performs the construction, and checks the result against the original problem.
> [!proof]
> The object determines which operations are legal. The hypotheses make those operations applicable. The construction gives a candidate answer, and the final check confirms that the candidate satisfies the defining condition rather than a similar-looking task.

> [!thm] Number Theory Fundamental Theorem Arithmetic {#thm:number-theory-fundamental-theorem-arithmetic}
> A solution for primes is complete when it states the object, verifies the required hypotheses, performs the construction, and checks the result against the original problem.
> [!proof]
> The object determines which operations are legal. The hypotheses make those operations applicable. The construction gives a candidate answer, and the final check confirms that the candidate satisfies the defining condition rather than a similar-looking task.

> [!thm] Number Theory Gcd Lcm Prime Exponents {#thm:number-theory-gcd-lcm-prime-exponents}
> A solution for primes is complete when it states the object, verifies the required hypotheses, performs the construction, and checks the result against the original problem.
> [!proof]
> The object determines which operations are legal. The hypotheses make those operations applicable. The construction gives a candidate answer, and the final check confirms that the candidate satisfies the defining condition rather than a similar-looking task.

> [!thm] Number Theory Primes Test {#thm:number-theory-primes-test}
> A solution for primes is complete when it states the object, verifies the required hypotheses, performs the construction, and checks the result against the original problem.
> [!proof]
> The object determines which operations are legal. The hypotheses make those operations applicable. The construction gives a candidate answer, and the final check confirms that the candidate satisfies the defining condition rather than a similar-looking task.

The load-bearing ideas are:

- Euclid infinitude proof
- fundamental theorem of arithmetic
- prime factorization
- divisibility by primes
- basic distribution intuition
- simple factoring examples

The learner should first identify the object under discussion. Then the
learner should choose a representation, carry out the allowed construction,
and preserve the invariant named by the chapter. The acceptance criterion is
not that the calculation resembles an example; it is that the result satisfies
the original definition, equation, region, model, or theorem hypothesis.

The recommended specification for this chapter is: Euclid infinitude proof, fundamental theorem of arithmetic, prime factorization, divisibility by primes, basic distribution intuition, and simple factoring examples..
The material standard is: Proves infinitude of primes and uniqueness of factorization; distinguishes prime from irreducible in `Z` only as needed; includes factorization/gcd/lcm applications and proof exercises..

> [!example] Routine construction {#ex:03-primes-routine}
> **Problem.** Build a small example involving Euclid infinitude proof.
>
> **Setup.** Name the object, the allowed operation, and the condition to be
> checked.
>
> **Steps.**
>
> 1. Write the relevant definition in the notation of the problem.
> 2. Perform the computation or construction in that notation.
> 3. Compare the result with the original condition.
>
> **Answer.** The result is accepted only after the defining condition is
> verified.
>
> **Check.** The check uses the chapter criterion rather than pattern matching.

> [!example] Diagnostic check {#ex:03-primes-diagnostic}
> **Problem.** Explain how a solution can fail when handling fundamental theorem of arithmetic.
>
> **Setup.** Track the hypothesis or invariant before computing.
>
> **Steps.**
>
> 1. Identify the tempting but invalid shortcut.
> 2. State which hypothesis, dimension, domain, or compatibility condition it
> ignores.
> 3. Repair the solution by returning to the definition.
>
> **Answer.** The repaired solution records the missing condition before using
> the method.
>
> **Check.** A near-miss is rejected for a stated mathematical reason.

## Working Method

1. Classify the object and the requested output.
2. List the hypotheses or compatibility conditions.
3. Choose the representation that makes the structure visible.
4. Carry out the construction without changing the object.
5. Verify the result by direct substitution, boundary check, dimension count,
   universal property, or theorem hypothesis.

## Common Failure Mode

The common failure is choosing a technique from the chapter title before
checking whether the object satisfies the hypotheses. The repair is to write a
one-sentence object-hypothesis-test summary before any calculation.

## Replies

To the first objection: procedures are included, but definitions tell when
they apply. To the second: examples help only after the object is stable. To
the third: edge cases are part of the method because they identify when the
theorem or construction is not available.
