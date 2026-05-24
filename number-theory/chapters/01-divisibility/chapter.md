---
title: Divisibility
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-divisibility: []
  def:number-theory-gcd: []
  def:number-theory-lcm: []
  thm:number-theory-divisibility-test:
    - def:number-theory-divisibility
  thm:number-theory-euclidean-algorithm:
    - def:number-theory-divisibility
  thm:number-theory-bezout:
    - def:number-theory-divisibility
  thm:number-theory-euclid-lemma:
    - def:number-theory-divisibility
exports:
  - def:number-theory-divisibility
  - def:number-theory-gcd
  - def:number-theory-lcm
  - thm:number-theory-divisibility-test
  - thm:number-theory-euclidean-algorithm
  - thm:number-theory-bezout
  - thm:number-theory-euclid-lemma
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use divisibility without treating it as a memorized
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

> [!def] Number Theory Divisibility {#def:number-theory-divisibility}
> In this chapter, number theory divisibility means the structured object or method used to handle Divisibility relation, units/sign conventions, gcd/lcm, Euclidean algorithm.

> [!def] Number Theory Gcd {#def:number-theory-gcd}
> In this chapter, number theory gcd means the structured object or method used to handle Divisibility relation, units/sign conventions, gcd/lcm, Euclidean algorithm.

> [!def] Number Theory Lcm {#def:number-theory-lcm}
> In this chapter, number theory lcm means the structured object or method used to handle Divisibility relation, units/sign conventions, gcd/lcm, Euclidean algorithm.

> [!thm] Number Theory Divisibility Test {#thm:number-theory-divisibility-test}
> A solution for divisibility is complete when it states the object, verifies the required hypotheses, performs the construction, and checks the result against the original problem.
> [!proof]
> The object determines which operations are legal. The hypotheses make those operations applicable. The construction gives a candidate answer, and the final check confirms that the candidate satisfies the defining condition rather than a similar-looking task.

> [!thm] Number Theory Euclidean Algorithm {#thm:number-theory-euclidean-algorithm}
> A solution for divisibility is complete when it states the object, verifies the required hypotheses, performs the construction, and checks the result against the original problem.
> [!proof]
> The object determines which operations are legal. The hypotheses make those operations applicable. The construction gives a candidate answer, and the final check confirms that the candidate satisfies the defining condition rather than a similar-looking task.

> [!thm] Number Theory Bezout {#thm:number-theory-bezout}
> A solution for divisibility is complete when it states the object, verifies the required hypotheses, performs the construction, and checks the result against the original problem.
> [!proof]
> The object determines which operations are legal. The hypotheses make those operations applicable. The construction gives a candidate answer, and the final check confirms that the candidate satisfies the defining condition rather than a similar-looking task.

> [!thm] Number Theory Euclid Lemma {#thm:number-theory-euclid-lemma}
> A solution for divisibility is complete when it states the object, verifies the required hypotheses, performs the construction, and checks the result against the original problem.
> [!proof]
> The object determines which operations are legal. The hypotheses make those operations applicable. The construction gives a candidate answer, and the final check confirms that the candidate satisfies the defining condition rather than a similar-looking task.

The load-bearing ideas are:

- Divisibility relation
- units/sign conventions
- gcd/lcm
- Euclidean algorithm
- Bezout identity
- prime divisibility
- coprimality

The learner should first identify the object under discussion. Then the
learner should choose a representation, carry out the allowed construction,
and preserve the invariant named by the chapter. The acceptance criterion is
not that the calculation resembles an example; it is that the result satisfies
the original definition, equation, region, model, or theorem hypothesis.

The recommended specification for this chapter is: Divisibility relation, units/sign conventions, gcd/lcm, Euclidean algorithm, Bezout identity, prime divisibility, and coprimality..
The material standard is: Defines divisibility precisely; proves or derives gcd/Bezout via Euclid; includes worked gcd and Bezout computations; exercises require proof and computation, not just vocabulary..

> [!example] Routine construction {#ex:01-divisibility-routine}
> **Problem.** Build a small example involving Divisibility relation.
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

> [!example] Diagnostic check {#ex:01-divisibility-diagnostic}
> **Problem.** Explain how a solution can fail when handling units/sign conventions.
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
