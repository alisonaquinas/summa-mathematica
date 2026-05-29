---
title: P Adic Numbers
status: tested
sources:
  - number-theory-repo-derived section 1
  - koblitz-p-adic
  - gouvea-p-adic
  - schikhof-ultrametric-calculus
kg_deps:
  def:number-theory-p-adic-numbers: []
  def:number-theory-p-adic-valuation:
    - def:number-theory-p-adic-numbers
  def:number-theory-p-adic-completion:
    - def:number-theory-p-adic-valuation
  def:number-theory-p-adic-integers:
    - def:number-theory-p-adic-completion
  thm:number-theory-p-adic-numbers-test:
    - def:number-theory-p-adic-valuation
  thm:number-theory-ultrametric-inequality:
    - def:number-theory-p-adic-valuation
  thm:number-theory-hensel-lift:
    - def:number-theory-p-adic-integers
exports:
  - def:number-theory-p-adic-numbers
  - def:number-theory-p-adic-valuation
  - def:number-theory-p-adic-completion
  - def:number-theory-p-adic-integers
  - thm:number-theory-p-adic-numbers-test
  - thm:number-theory-ultrametric-inequality
  - thm:number-theory-hensel-lift
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does measuring divisibility by one prime create a new number system?

## Objections

One objection says p-adics are just congruences with more digits. Another says Hensel's lemma is the whole subject. A third says p-adic analysis belongs elsewhere.

## On The Contrary

In p-adics, numbers are close when their difference is divisible by a high power of a fixed prime. Completion turns that rule into a field.

## Main Answer

> [!def] P Adic Numbers {#def:number-theory-p-adic-numbers}
> For a fixed prime `p`, the p-adic numbers `Q_p` are the completion of `Q` for the p-adic absolute value. The p-adic integers are `Z_p={x in Q_p: |x|_p <= 1}`.

> [!def] P Adic Valuation {#def:number-theory-p-adic-valuation}
> For nonzero `x in Q`, write `x=p^k a/b` with `p` dividing neither `a` nor `b`; set `v_p(x)=k` and `|x|_p=p^(-k)`. Set `v_p(0)=infinity` and `|0|_p=0`.

> [!def] Completion and Inverse Limit {#def:number-theory-p-adic-completion}
> `Q_p` is built by completing Cauchy sequences for `|.|_p`. `Z_p` can also be viewed as compatible residue classes modulo `p`, `p^2`, `p^3`, and so on.

> [!def] Balls and P Adic Integers {#def:number-theory-p-adic-integers}
> A p-adic ball has the form `{x: |x-a|_p <= p^(-n)}`. In this geometry, nested residue classes are balls, balls are both open and closed, and `Z_p` is the unit ball.

> [!thm] Ultrametric and Hensel Principles {#thm:number-theory-p-adic-numbers-test}
> The p-adic absolute value is ultrametric: `|x+y|_p <= max(|x|_p,|y|_p)`. If `f(a) == 0 (mod p)` and `f'(a)` is a unit modulo `p`, Hensel's lemma lifts `a` to a unique root in `Z_p`.
> [!proof]
> The valuation inequality `v_p(x+y) >= min(v_p(x),v_p(y))` gives the ultrametric law. For Hensel lifting, write the next approximation as `a+p^n t`; the derivative unit makes the linear correction uniquely solvable modulo `p`.

> [!thm] Ultrametric Inequality {#thm:number-theory-ultrametric-inequality}
> If `|x|_p != |y|_p`, then `|x+y|_p=max(|x|_p,|y|_p)`.

> [!thm] Hensel Lift Test {#thm:number-theory-hensel-lift}
> A simple root modulo `p` gives one compatible root modulo every `p^n`, hence a root in `Z_p`.

Elements of `Z_p` have digit expansions `a_0+a_1p+a_2p^2+...` with digits `0 <= a_i < p`. High powers of `p` are small; for example, in `Z_7`, `-1=6+6*7+6*7^2+...`.

Completion workflow:

1. Fix a prime `p`.
2. Work with compatible residues `a_n mod p^n`.
3. Require `a_{n+1} == a_n (mod p^n)` at every stage.
4. Read the compatible tower as a p-adic integer in `Z_p`.

Hensel workflow:

1. Find a root `a_1` modulo `p`.
2. Check that `f'(a_1)` is a unit modulo `p`.
3. Write `a_{n+1}=a_n+p^n t` and solve the linear correction modulo `p`.
4. Repeat to obtain compatible residues modulo `p^n`, hence a root in `Z_p`.

## Worked Examples

> [!example] Routine computation {#ex:09-p-adic-numbers-routine}
> **Problem.** Compute `v_3(45/14)` and `|45/14|_3`.
>
> **Setup.** Extract powers of `3`.
>
> **Steps.**
>
> 1. `45=3^2*5`.
> 2. `14` is not divisible by `3`.
> 3. Thus `v_3(45/14)=2`.
>
> **Answer.** `|45/14|_3=3^(-2)=1/9`.
>
> **Check.** More factors of `3` mean smaller 3-adic size.

> [!example] Conceptual boundary {#ex:09-p-adic-numbers-boundary}
> **Problem.** Why are `1` and `82` close in `Q_3`, but not close on the real line?
>
> **Setup.** Measure the difference using two absolute values.
>
> **Steps.**
>
> 1. `82-1=81=3^4`.
> 2. `|82-1|_3=3^(-4)=1/81`.
> 3. In the real absolute value, `|82-1|=81`.
>
> **Answer.** p-adic closeness means high divisibility by `p`, not small real distance.
>
> **Check.** Do not import geometric intuition from `R` without translating the metric.

> [!example] Source-backed continuation {#ex:09-p-adic-numbers-continuation}
> **Problem.** Lift a square root of `2` from modulo `7` to modulo `49`.
>
> **Setup.** Use `f(x)=x^2-2`, root `3` modulo `7`, and simple derivative `f'(3)=6`.
>
> **Steps.**
>
> 1. Write `x=3+7t`.
> 2. `(3+7t)^2-2 == 7+42t (mod 49)`.
> 3. Divide by `7`: need `1+6t == 0 (mod 7)`.
> 4. Thus `t == 1`.
>
> **Answer.** `x == 10 (mod 49)`.
>
> **Source route.** `koblitz-p-adic-numbers-analysis-zeta-functions.pdf` anchors Hensel and p-adic analysis; `gouvea-p-adic-numbers-an-introduction-3e.pdf` anchors completion, inverse limits, balls, compactness, and Ostrowski; `schikhof-ultrametric-calculus-cambridge-csam4-1984.pdf` anchors the analysis continuation on `Z_p`.

> [!example] Completion tower {#ex:09-p-adic-numbers-completion-tower}
> **Problem.** Interpret `1, 4, 13, 40` as residues modulo `3,9,27,81`.
>
> **Setup.** Check compatibility down the tower.
>
> **Steps.**
>
> 1. `4 == 1 (mod 3)`.
> 2. `13 == 4 (mod 9)`.
> 3. `40 == 13 (mod 27)`.
> 4. The residues define the initial tower of a 3-adic integer.
>
> **Answer.** They are compatible approximations in `Z_3`.
>
> **Check.** Real size is irrelevant; compatibility modulo powers of `3` is the data.

> [!example] Two-step Hensel lift {#ex:09-p-adic-numbers-two-step-hensel}
> **Problem.** Continue the lift of `x^2-2` from `x == 10 (mod 49)` to modulo `343`.
>
> **Setup.** Write `x=10+49t` and solve modulo `7`.
>
> **Steps.**
>
> 1. `10^2-2=98=49*2`.
> 2. `(10+49t)^2-2 == 98+980t (mod 343)`.
> 3. Divide by `49`: need `2+20t == 0 (mod 7)`.
> 4. Since `20 == 6 (mod 7)`, `6t == 5 (mod 7)`, so `t == 2`.
>
> **Answer.** `x == 108 (mod 343)`.
>
> **Check.** `108^2-2=11662`, which is divisible by `343`.

## Visible Practice Flow

1. `exr:09-p-adic-numbers-routine`: compute a valuation and absolute value.
2. `exr:09-p-adic-numbers-conceptual`: compare p-adic and real closeness.
3. `exr:09-p-adic-numbers-derivation`: prove an ultrametric estimate in a concrete case.
4. `exr:09-p-adic-numbers-synthesis`: perform a Hensel lift.
5. `exr:09-p-adic-numbers-error-diagnosis`: reject a real-limit argument used in `Q_p`.

## Working Method

1. Fix the prime `p`.
2. Compute `v_p` before computing `|.|_p`.
3. Choose the model: congruence tower, Cauchy completion, ball topology, or analytic functions.
4. For completion, check residue compatibility modulo every lower power.
5. For Hensel, check a root modulo `p`, a derivative unit, and each linear correction.

## Common Failure Mode

Do not say a sequence converges p-adically because it converges over `R`. The metric changed, so Cauchy behavior changed.

## Replies

To the first objection: congruence towers are one model of `Z_p`, but completion gives a field and topology. To the second: Hensel is a central tool, not the whole lane. To the third: analysis is visible as soon as power series and functions on `Z_p` enter.
