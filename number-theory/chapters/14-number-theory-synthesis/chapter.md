---
title: Number Theory Synthesis
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-number-theory-synthesis: []
  thm:number-theory-number-theory-synthesis-test:
    - def:number-theory-number-theory-synthesis
exports:
  - def:number-theory-number-theory-synthesis
  - thm:number-theory-number-theory-synthesis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner route a number-theory problem across all lanes?

## Objections

One objection says computation is enough and definitions can wait. Another says examples can replace theorem statements. A third says edge cases belong outside the first pass.

## On The Contrary

Synthesis means choosing object and invariant before choosing technique.

## Main Answer

> [!def] Number Theory Number Theory Synthesis {#def:number-theory-number-theory-synthesis}
> Number-theory synthesis routes a problem by primary object and invariant: divisibility, congruence, prime exponent, valuation, norm, ideal, curve group, runtime, hardness assumption, or asymptotic growth.

> [!thm] Number Theory Number Theory Synthesis Test {#thm:number-theory-number-theory-synthesis-test}
> A sound route records object, invariant, theorem or algorithm, and verification. If the object changes, restart the route.
> [!proof]
> Number-theory tools are conditional: CRT needs congruence compatibility, Hensel needs p-adic lifting hypotheses, elliptic formulas need nonsingularity and field arithmetic, and analytic estimates need domains.

Dependency map: divisibility supports congruences and primes; primes support functions, reciprocity, algorithms, and Euler products; congruences support Diophantine obstructions, CRT, RSA, and finite-field curves; continued fractions support Pell; p-adics and algebraic integers support local/global arithmetic; elliptic curves connect Diophantine equations, finite fields, cryptography, and L-functions.

> [!example] Routine computation {ex:14-number-theory-synthesis-routine}
> **Problem.** Route `x^2 == 14 (mod 29)`.
>
> **Setup.** Object: residue modulo an odd prime; invariant: Legendre symbol.
>
> **Steps.**
>
> 1. Use quadratic reciprocity.
> 2. `(14|29)=-1`.
> 3. A negative symbol obstructs square roots.
>
> **Answer.** No solution modulo `29`.
>
> **Check.** The route matches the object.

> [!example] Diagnostic check {ex:14-number-theory-synthesis-diagnostic}
> **Problem.** Route ECC public-key validation.
>
> **Setup.** Object: finite-field curve point in a protocol.
>
> **Steps.**
>
> 1. Check encoding and curve equation.
> 2. Reject forbidden infinity point.
> 3. Check subgroup or cofactor condition.
> 4. Then use scalar multiplication.
>
> **Answer.** Use elliptic-curve arithmetic plus crypto boundary checks.
>
> **Check.** DLP hardness alone does not validate input.

## Working Method

1. Name the object: integer, residue class, arithmetic function, field, curve, algorithm, protocol, or asymptotic function.
2. State the invariant: divisibility, gcd, prime exponent, valuation, norm, group law, runtime, hardness assumption, or convergence domain.
3. Apply the theorem or algorithm with its hypotheses visible.
4. Verify by substitution, congruence check, norm or valuation check, point membership, runtime bound, or domain check.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.
