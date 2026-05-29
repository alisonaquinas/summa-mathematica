---
title: Number Theoretic Assumptions
status: drafted
sources:
  - cryptography-source-notes section-number-theoretic-assumptions
kg_deps: []
exports:
  - def:cryptography-number-theoretic-assumptions
  - thm:cryptography-number-theoretic-assumptions
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What number-theoretic work is actually being assumed when cryptography invokes
RSA, discrete logarithms, or elliptic curves?

## Objections

One objection says public-key cryptography is just large-number arithmetic.
Another says factoring, RSA inversion, and discrete logarithms are the same
kind of hardness. A third says elliptic curves are only a smaller-key version
of finite-field groups.

## On The Contrary

Public-key systems use easy group operations together with selected inverse
problems believed to be hard at the chosen parameters. The assumption is not
"modular arithmetic is hard"; the assumption names a specific task.

## Main Answer

> [!def] Number Theoretic Assumptions Core Object {#def:cryptography-number-theoretic-assumptions}
> A number-theoretic cryptographic assumption specifies a public algebraic
> setting, an efficiently computable forward map, a hidden witness, and an
> inverse or distinguishing task believed infeasible for bounded attackers.

> [!thm] Number Theoretic Assumptions Working Test {#thm:cryptography-number-theoretic-assumptions}
> A public-key construction must state which problem carries security:
> factoring, RSA inversion, computational Diffie-Hellman, decisional
> Diffie-Hellman, finite-field discrete logarithm, or elliptic-curve discrete
> logarithm.
> [!proof]
> These tasks reduce to and from each other only under specific conditions, not
> by vocabulary. Knowing an RSA modulus factors gives the private exponent, but
> the RSA assumption is normally phrased as inverting `x -> x^e mod N` on random
> inputs. Diffie-Hellman assumptions concern group exponentiation and may hold
> or fail differently in different groups.

RSA arithmetic starts with primes `p,q`, modulus `N=pq`, and totient
`phi(N)=(p-1)(q-1)`. Pick public exponent `e` with `gcd(e,phi(N))=1`; the
secret exponent `d` satisfies `ed=1 mod phi(N)`. Then
`(m^e)^d = m mod N` for messages in the correct domain. Real RSA encryption and
signatures require padding transforms; textbook `m^e mod N` is deterministic
and structurally unsafe.

A tiny RSA computation makes the inverse relation visible. Let `p=5`, `q=11`,
so `N=55` and `phi(N)=40`. Pick `e=3`; solve `3d=1 mod 40`, giving `d=27`
because `81=1 mod 40`. Encrypt `m=7`: `7^3=343=13 mod 55`. Decrypt:
`13^27 mod 55 = 7`. This toy modulus is not secure, but the arithmetic is the
same.

Discrete-log systems use a cyclic group with generator `g`. The forward map is
`a -> g^a`. Diffie-Hellman publishes `g^a` and `g^b`; both parties compute
`g^(ab)`. The computational Diffie-Hellman problem asks for `g^(ab)` from
`g,g^a,g^b`. The decisional version asks whether a supplied element is `g^(ab)`
or random.

Elliptic-curve systems replace multiplication powers by point multiples. A
public point is `A=aG`. The hard problem is recovering `a` from `G` and `A`.
The group law is not ordinary coordinate-wise addition; points must satisfy a
curve equation and special formulas define addition. Parameter validation,
subgroup checks, and constant-time scalar multiplication are security-critical.

> [!example] RSA Toy Key {#ex:cryptography-number-theoretic-assumptions}
> **Problem.** Build a toy RSA key from `p=5`, `q=11`, and `e=3`.
>
> **Setup.** Compute `N`, `phi(N)`, and `d`.
>
> **Steps.**
>
> 1. `N=5*11=55`.
> 2. `phi(N)=4*10=40`.
> 3. Solve `3d=1 mod 40`; `d=27`.
> 4. Check `3*27=81=1 mod 40`.
>
> **Answer.** Public key is `(N,e)=(55,3)` and secret exponent is `27`.
>
> **Check.** The numbers are intentionally tiny and insecure.

> [!example] Diffie-Hellman Toy Shared Key {#ex:cryptography-dh-toy}
> **Problem.** In `Z_23^*`, let `g=5`, `a=6`, and `b=15`. Compute public values
> and the shared key.
>
> **Setup.** Use modular exponentiation.
>
> **Steps.**
>
> 1. `5^6 mod 23 = 8`, so Alice sends `8`.
> 2. `5^15 mod 23 = 19`, so Bob sends `19`.
> 3. Alice computes `19^6 mod 23 = 2`.
> 4. Bob computes `8^15 mod 23 = 2`.
>
> **Answer.** The shared group element is `2`.
>
> **Check.** Both computations equal `g^(ab) mod 23`.

## Working Method

1. Identify the algebraic setting and group order.
2. State the easy forward operation.
3. State the hard inverse or distinguishing task.
4. Check parameter size, subgroup, padding, and domain restrictions.
5. Separate educational toy computations from deployable parameters.

## Common Failure Modes

- Using textbook RSA without randomized padding or hashing.
- Confusing factoring hardness with every RSA security claim.
- Running Diffie-Hellman in a group with small subgroups and no validation.
- Reusing private exponents across contexts without protocol analysis.
- Treating elliptic-curve point parsing as harmless input handling.

## Exercises

1. For `p=7`, `q=13`, and `e=5`, compute `N`, `phi(N)`, and `d`.
2. In `Z_17^*`, compute `3^5 mod 17` and `3^9 mod 17`.
3. State CDH and DDH as separate tasks.
4. Explain why textbook RSA encryption is deterministic.
5. Name two checks needed before accepting an elliptic-curve public key.

## Replies

To the first objection: the arithmetic is easy in the forward direction by
design. To the second: assumptions must name exact tasks. To the third: elliptic
curves use a different group law and different validation hazards.

## Source Notes

This chapter uses the indexed sources for RSA, discrete-logarithm systems, and
elliptic-curve boundaries. Toy computations are original and non-deployable.
