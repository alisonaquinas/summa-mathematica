---
title: P Adic Numbers
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-p-adic-numbers: []
  thm:number-theory-p-adic-numbers-test:
    - def:number-theory-p-adic-numbers
exports:
  - def:number-theory-p-adic-numbers
  - thm:number-theory-p-adic-numbers-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does measuring divisibility by one prime create a new number system?

## Objections

One objection says computation is enough and definitions can wait. Another says examples can replace theorem statements. A third says edge cases belong outside the first pass.

## On The Contrary

In p-adics, numbers are close when their difference is divisible by a high power of `p`.

## Main Answer

> [!def] Number Theory P Adic Numbers {#def:number-theory-p-adic-numbers}
> For fixed prime `p`, write nonzero `x in Q` as `x=p^k a/b` with `p` dividing neither `a` nor `b`; set `v_p(x)=k` and `|x|_p=p^(-k)`. `Q_p` is the completion of `Q`; `Z_p={x: |x|_p <= 1}`.

> [!thm] Number Theory P Adic Numbers Test {#thm:number-theory-p-adic-numbers-test}
> The p-adic absolute value is ultrametric: `|x+y|_p <= max(|x|_p,|y|_p)`. Hensel's lemma lifts a simple root modulo `p` to a unique root in `Z_p`.
> [!proof]
> The valuation satisfies `v_p(x+y) >= min(v_p(x),v_p(y))`. For Hensel, solve the linearized correction modulo each higher power of `p`; the derivative unit makes each correction unique.

Elements of `Z_p` have digit expansions `a_0+a_1p+a_2p^2+...`. High powers of `p` are small, so in `Z_7`, `-1=6+6*7+6*7^2+...`.

> [!example] Routine computation {ex:09-p-adic-numbers-routine}
> **Problem.** Compute `v_3(45/14)` and `|45/14|_3`.
>
> **Setup.** Extract powers of `3`.
>
> **Steps.**
>
> 1. `45=3^2*5`.
> 2. `14` is not divisible by `3`.
> 3. So `v_3=2`.
>
> **Answer.** `|45/14|_3=1/9`.
>
> **Check.** More factors of `3` mean smaller p-adic size.

> [!example] Diagnostic check {ex:09-p-adic-numbers-diagnostic}
> **Problem.** Lift a square root of `2` from mod `7` to mod `49`.
>
> **Setup.** Use `f(x)=x^2-2`, root `3` modulo `7`.
>
> **Steps.**
>
> 1. Write `x=3+7t`.
> 2. `(3+7t)^2-2 == 7+42t (mod 49)`.
> 3. Need `1+6t == 0 (mod 7)`.
> 4. Thus `t == 1`.
>
> **Answer.** `x == 10 (mod 49)`.
>
> **Check.** `10^2 == 2 (mod 49)`.

## Working Method

1. Name the object: integer, residue class, arithmetic function, field, curve, algorithm, protocol, or asymptotic function.
2. State the invariant: divisibility, gcd, prime exponent, valuation, norm, group law, runtime, hardness assumption, or convergence domain.
3. Apply the theorem or algorithm with its hypotheses visible.
4. Verify by substitution, congruence check, norm or valuation check, point membership, runtime bound, or domain check.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.
