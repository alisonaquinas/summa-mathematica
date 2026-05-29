---
title: Diophantine Equations
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-diophantine-equations: []
  def:number-theory-diophantine-route:
    - def:number-theory-diophantine-equations
  thm:number-theory-diophantine-equations-test:
    - def:number-theory-diophantine-equations
exports:
  - def:number-theory-diophantine-equations
  - def:number-theory-diophantine-route
  - thm:number-theory-diophantine-equations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do divisibility, congruences, and descent constrain integer solutions?

## Objections

One objection says computation is enough and definitions can wait. Another says examples can replace theorem statements. A third says edge cases belong outside the first pass.

## On The Contrary

Diophantine work is complete only when existence, parametrization, and obstruction checks are explicit.

## Main Answer

> [!def] Number Theory Diophantine Equations {#def:number-theory-diophantine-equations}
> A Diophantine equation asks for integer or rational solutions to a polynomial equation. First tools include gcd criteria, modular obstructions, parametrization, continued fractions, and descent.

> [!def] Diophantine Route Record {#def:number-theory-diophantine-route}
> A Diophantine route record names the equation type, the solution set requested, the first invariant to test, and the method boundary. Typical first invariants are `gcd(a,b)`, residues modulo a small modulus, parity, coprimality, and the Pell discriminant `D`.

> [!thm] Number Theory Diophantine Equations Test {#thm:number-theory-diophantine-equations-test}
> `ax+by=c` has integer solutions exactly when `gcd(a,b) | c`. If `(x_0,y_0)` is one solution and `d=gcd(a,b)`, all solutions are `x=x_0+(b/d)t`, `y=y_0-(a/d)t`.
> [!proof]
> Necessity is divisibility by `d`. Bezout gives one solution when `d | c`; the homogeneous equation gives the displayed parameter.

Primitive Pythagorean triples are `m^2-n^2`, `2mn`, `m^2+n^2` with coprime `m,n` of opposite parity. Pell equations `x^2-Dy^2=1` are routed through continued fractions for `sqrt(D)`.

| Equation shape | First check | Route | Stop condition |
| --- | --- | --- | --- |
| `ax+by=c` | `gcd(a,b) \| c` | Bezout plus homogeneous parameter | all integer pairs listed |
| congruence obstruction | residues of powers | modular contradiction | one modulus rules out all integers |
| `x^2+y^2=N` | prime factors or residues | sum-of-squares route or obstruction | representation or no-solution proof |
| primitive triple | parity and coprimality | `m^2-n^2,2mn,m^2+n^2` | primitive triple verified |
| Pell `x^2-Dy^2=1` | nonsquare `D>0` | continued fractions for `sqrt(D)` | fundamental solution found |

> [!example] Routine computation {#ex:06-diophantine-equations-routine}
> **Problem.** Solve `84x+30y=18`.
>
> **Setup.** Use gcd and Bezout.
>
> **Steps.**
>
> 1. `gcd(84,30)=6`, and `6 | 18`.
> 2. `6=-84+3*30`.
> 3. Multiply by `3`: `18=-3*84+9*30`.
> 4. All solutions: `x=-3+5t`, `y=9-14t`.
>
> **Answer.** `(x,y)=(-3+5t,9-14t)`.
>
> **Check.** Substitution gives `18`.

> [!example] Diagnostic check {#ex:06-diophantine-equations-diagnostic}
> **Problem.** Show `x^2+y^2=3` has no integer solution.
>
> **Setup.** Use squares modulo `4`.
>
> **Steps.**
>
> 1. Squares are `0` or `1` modulo `4`.
> 2. A sum of two squares is never `3` modulo `4`.
>
> **Answer.** No integer solution exists.
>
> **Check.** The obstruction covers all integers.

> [!example] Route selection {#ex:06-diophantine-equations-route}
> **Problem.** Choose first tools for `21x+35y=14`, `x^2+y^2=3`, and `x^2-5y^2=1`.
>
> **Setup.** Do not use one Diophantine template for every equation.
>
> **Steps.**
>
> 1. `21x+35y=14` is linear; `gcd(21,35)=7` divides `14`, so use Bezout and parametrization.
> 2. `x^2+y^2=3` asks for integer squares; modulo `4`, it is impossible.
> 3. `x^2-5y^2=1` is Pell with nonsquare `D=5`; route to continued fractions.
>
> **Answer.** The routes are linear-parametric, modular obstruction, and Pell/continued-fraction.
>
> **Check.** Each route names a hypothesis before doing computation.

> [!example] Parametrized representation {#ex:06-diophantine-equations-parametric}
> **Problem.** Build a primitive Pythagorean triple and verify primitivity.
>
> **Setup.** Take coprime `m=5`, `n=2` with opposite parity.
>
> **Steps.**
>
> 1. Compute `m^2-n^2=25-4=21`.
> 2. Compute `2mn=20`.
> 3. Compute `m^2+n^2=29`.
> 4. `gcd(21,20,29)=1`.
>
> **Answer.** `(21,20,29)` is a primitive Pythagorean triple.
>
> **Check.** `21^2+20^2=441+400=841=29^2`.

## Working Method

1. Classify the equation shape before calculating.
2. Try the cheapest obstruction: gcd, parity, or residues modulo a small modulus.
3. If solutions exist, give the whole requested solution set, not one witness.
4. Verify in the original equation and state why the route is complete at this level.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.
