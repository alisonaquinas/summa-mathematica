---
title: Number Theory Synthesis
status: tested
sources:
  - number-theory-repo-derived section 1
  - koblitz-p-adic
  - gouvea-p-adic
  - schikhof-ultrametric-calculus
kg_deps:
  def:number-theory-number-theory-synthesis: []
  def:number-theory-route-record:
    - def:number-theory-number-theory-synthesis
  def:number-theory-tool-boundary:
    - def:number-theory-route-record
  def:number-theory-capstone-continuation:
    - def:number-theory-tool-boundary
  thm:number-theory-number-theory-synthesis-test:
    - def:number-theory-route-record
  thm:number-theory-route-table:
    - def:number-theory-tool-boundary
  thm:number-theory-verification-loop:
    - def:number-theory-route-record
exports:
  - def:number-theory-number-theory-synthesis
  - def:number-theory-route-record
  - def:number-theory-tool-boundary
  - def:number-theory-capstone-continuation
  - thm:number-theory-number-theory-synthesis-test
  - thm:number-theory-route-table
  - thm:number-theory-verification-loop
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner route a number-theory problem across all lanes?

## Objections

One objection says synthesis is only review. Another says the strongest theorem should be tried first. A third says cross-lane problems are too open-ended for reliable checking.

## On The Contrary

Synthesis means choosing object and invariant before choosing technique. A powerful theorem used in the wrong setting is a wrong solution.

## Main Answer

> [!def] Number Theory Synthesis {#def:number-theory-number-theory-synthesis}
> Number-theory synthesis routes a problem by primary object and invariant: divisibility, congruence, prime exponent, arithmetic function, residue symbol, Diophantine equation, continued fraction, valuation, norm, ideal, curve group, runtime, hardness assumption, or asymptotic growth.

> [!def] Route Record {#def:number-theory-route-record}
> A route record has four fields: object, invariant, theorem or algorithm, and verification. If the object changes, restart the record.

> [!def] Tool Boundary {#def:number-theory-tool-boundary}
> A tool boundary says when not to use a method first: do not use CRT before compatibility, Hensel before a simple root condition, elliptic formulas before nonsingularity, crypto security claims before a threat model, or Euler products before convergence.

> [!def] Capstone Continuation {#def:number-theory-capstone-continuation}
> A capstone continuation names the next source-backed lane after the first solution: algebraic ideals, p-adic completions, elliptic rational points, modular algorithms, cryptographic protocols, or analytic L-functions.

> [!thm] Sound Route Principle {#thm:number-theory-number-theory-synthesis-test}
> A sound route records object, invariant, theorem or algorithm, and verification. If the object changes, restart the route.
> [!proof]
> Number-theory tools are conditional. CRT needs congruence compatibility; Hensel needs p-adic lifting hypotheses; elliptic formulas need nonsingularity and field arithmetic; analytic estimates need domains; cryptographic claims need a threat model.

> [!thm] Route Table Principle {#thm:number-theory-route-table}
> The first useful tool is usually determined by the object: integer divisibility uses gcd; residue classes use congruence and CRT; quadratic residues use Legendre or Jacobi symbols; p-adic questions use valuation; curve points use group law; large modular powers use binary exponentiation; prime distribution uses asymptotics.

> [!thm] Verification Loop {#thm:number-theory-verification-loop}
> A route is incomplete until the answer is checked in the original problem statement, not only inside an intermediate model.

## Route Table

| Object seen first | Invariant | First tool | Do not use first |
| --- | --- | --- | --- |
| `ax+by=c` | `gcd(a,b)` | Bezout parametrization | Modular obstruction alone |
| `x^2 == a (mod p)` | Legendre symbol | Reciprocity / Euler criterion | Square-root search for large `p` |
| Mixed congruences | Compatibility | CRT | CRT formula before checking gcds |
| Quadratic field element | Norm / ideal | Conjugation, ideals | Integer UFD assumptions |
| p-adic root | Valuation / derivative unit | Hensel | Real approximation |
| Elliptic point | Group law / subgroup | Addition, doubling, validation | Formulas before curve check |
| Public-key primitive | Hardness plus threat model | Arithmetic then crypto boundary | Correctness as security |
| Prime distribution | Asymptotic function | zeta / summatory route | Finite data as proof |

## Worked Capstone Examples

> [!example] Routine routing {ex:14-number-theory-synthesis-routine}
> **Problem.** Route `x^2 == 14 (mod 29)`.
>
> **Setup.** Object: residue modulo an odd prime. Invariant: Legendre symbol.
>
> **Steps.**
>
> 1. Use multiplicativity: `(14|29)=(2|29)(7|29)`.
> 2. `(2|29)=(-1)^((29^2-1)/8)=-1`.
> 3. Reciprocity gives `(7|29)=(29|7)=(1|7)=1` because `7 == 3 (mod 4)` and `29 == 1 (mod 4)`.
> 4. Product is `-1`.
>
> **Answer.** No solution modulo `29`.
>
> **Check.** A negative Legendre symbol is an obstruction in the original congruence.

> [!example] Conceptual boundary {ex:14-number-theory-synthesis-boundary}
> **Problem.** A student sees `x^2-2=0` and immediately uses real decimal approximation. Why is this the wrong first route for a modulo `7^n` question?
>
> **Setup.** Object changed from real equation to p-adic lifting problem.
>
> **Steps.**
>
> 1. The modulo problem asks for compatible residues, not real closeness.
> 2. `3^2 == 2 (mod 7)` gives a residue root.
> 3. `2*3=6` is a unit modulo `7`, so Hensel applies.
>
> **Answer.** Use p-adic valuation and Hensel, not real approximation.
>
> **Check.** The verification is congruence modulo powers of `7`.

> [!example] Source-backed continuation {ex:14-number-theory-synthesis-continuation}
> **Problem.** Route "validate this ECDH public key and estimate why scalar multiplication is feasible."
>
> **Setup.** Object: encoded finite-field curve point inside a protocol. Invariants: curve equation, subgroup, scalar-multiplication cost, threat model.
>
> **Steps.**
>
> 1. Decode and check field-coordinate ranges.
> 2. Check the curve equation and reject forbidden identity encodings.
> 3. Check subgroup or cofactor requirements before scalar multiplication.
> 4. Use double-and-add or a safer implementation-specific scalar-multiplication method.
> 5. Route authentication and side-channel requirements to cryptography.
>
> **Answer.** This capstone crosses elliptic-curve arithmetic, modular algorithms, and cryptographic boundary checks.
>
> **Source route.** Finite-field EC arithmetic maps to the Washington and Silverman elliptic-curve files; protocol boundary maps to repository cryptography boundary docs; this chapter keeps the treatment clean-room and conceptual.

> [!example] Cross-lane capstone {ex:14-number-theory-synthesis-cross-lane}
> **Problem.** Explain why `6` in `Z[sqrt(-5)]`, a Hensel lift in `Z_7`, and an Euler product for `zeta(s)` should not share one proof template.
>
> **Setup.** Same discipline, different objects.
>
> **Steps.**
>
> 1. `Z[sqrt(-5)]` asks about element and ideal factorization; invariant is norm or ideal class.
> 2. `Z_7` asks about compatible residues and valuation; invariant is a p-adic absolute value.
> 3. `zeta(s)` asks about infinite sums/products; invariant is convergence domain and asymptotic meaning.
>
> **Answer.** The common method is route discipline, not a shared theorem.
>
> **Check.** Each answer must verify in its own original setting.

## Misconception Index

| Misconception | Correction |
| --- | --- |
| "Irreducible always means prime." | True in `Z`; false in some rings of integers. Test the ring. |
| "CRT always combines congruences." | Non-coprime moduli need compatibility. |
| "Jacobi symbol `1` means square." | Not for composite modulus. |
| "p-adic close means real close." | p-adic close means high divisibility by `p`. |
| "EC formulas work on any cubic." | Nonsingularity and field arithmetic are required. |
| "Toy RSA is secure RSA." | Toy arithmetic omits padding, randomness, and threat model. |
| "Euler product identities are formal." | Rearrangement needs convergence or a separate continuation theorem. |

## Visible Practice Flow

1. `exr:14-number-theory-synthesis-routine`: route a quadratic residue problem.
2. `exr:14-number-theory-synthesis-conceptual`: decide when not to use CRT first.
3. `exr:14-number-theory-synthesis-derivation`: build a route record for a Hensel lift.
4. `exr:14-number-theory-synthesis-synthesis`: combine elliptic arithmetic and crypto validation.
5. `exr:14-number-theory-synthesis-error-diagnosis`: repair a solution that uses a true theorem in the wrong setting.

## Working Method

1. Write the object exactly as given.
2. Choose one invariant and justify it.
3. Name the theorem or algorithm and list hypotheses.
4. Compute or prove.
5. Verify in the original setting.
6. Name the continuation lane only after the first solution is checked.

## Common Failure Mode

Do not use the most advanced tool first. Use the tool whose hypotheses match the object.

## Replies

To the first objection: synthesis is not review; it is route selection under constraints. To the second: strongest theorem is irrelevant if its hypotheses miss. To the third: cross-lane problems become checkable when the route record forces object, invariant, theorem, and verification.
