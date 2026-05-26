---
title: Cryptographic Number Theory
status: tested
sources:
  - number-theory-repo-derived section 1
kg_deps:
  def:number-theory-cryptographic-number-theory: []
  def:number-theory-toy-crypto:
    - def:number-theory-cryptographic-number-theory
  def:number-theory-threat-model-boundary:
    - def:number-theory-toy-crypto
  def:number-theory-public-key-validation:
    - def:number-theory-threat-model-boundary
  thm:number-theory-cryptographic-number-theory-test:
    - def:number-theory-toy-crypto
  thm:number-theory-rsa-correctness:
    - def:number-theory-toy-crypto
  thm:number-theory-dh-correctness:
    - def:number-theory-toy-crypto
exports:
  - def:number-theory-cryptographic-number-theory
  - def:number-theory-toy-crypto
  - def:number-theory-threat-model-boundary
  - def:number-theory-public-key-validation
  - thm:number-theory-cryptographic-number-theory-test
  - thm:number-theory-rsa-correctness
  - thm:number-theory-dh-correctness
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do number-theoretic hard problems become cryptographic building blocks without hiding limits?

## Objections

One objection says RSA or DH arithmetic correctness is enough. Another says toy examples are dangerous and should be omitted. A third says protocol security belongs entirely outside number theory.

## On The Contrary

Toy examples teach arithmetic only. Real cryptography also requires padding, authentication, randomness, validation, parameter discipline, and side-channel resistance.

## Main Answer

> [!def] Cryptographic Number Theory {#def:number-theory-cryptographic-number-theory}
> Cryptographic number theory studies modular exponentiation, factoring assumptions, discrete-log assumptions, elliptic-curve groups, and validation checks as mathematical foundations for public-key systems.

> [!def] Toy Cryptographic Calculation {#def:number-theory-toy-crypto}
> A toy calculation uses small parameters to demonstrate algebraic correctness. It is not a secure protocol and should not be read as implementation guidance.

> [!def] Threat Model Boundary {#def:number-theory-threat-model-boundary}
> A threat model specifies attacker capabilities: passive eavesdropping, active substitution, chosen ciphertexts, invalid public keys, timing leakage, bad randomness, or parameter subversion.

> [!def] Public-Key Validation {#def:number-theory-public-key-validation}
> Public-key validation checks that received algebraic objects are well encoded, lie in the intended group, avoid forbidden identities, and satisfy subgroup or cofactor requirements.

> [!thm] Arithmetic Correctness of Public-Key Primitives {#thm:number-theory-cryptographic-number-theory-test}
> RSA correctness follows from exponent arithmetic modulo `p` and `q`; Diffie-Hellman correctness follows from `(g^a)^b=(g^b)^a`; ECDH correctness follows from `[a]([b]P)=[ab]P`.
> [!proof]
> RSA is checked modulo each prime and recombined by CRT. DH uses associativity of multiplication in exponents. ECDH uses associativity of scalar multiplication in the elliptic-curve group.

> [!thm] RSA Correctness Route {#thm:number-theory-rsa-correctness}
> If `ed == 1 (mod phi(n))` and `n=pq` with distinct primes, then textbook RSA decryption recovers messages satisfying the usual coprime argument, with CRT handling the prime components.

> [!thm] DH and ECDH Agreement Route {#thm:number-theory-dh-correctness}
> Honest parties derive the same group element because exponent multiplication or scalar multiplication commutes in the relevant cyclic subgroup.

Security boundary: textbook RSA is deterministic and malleable; unauthenticated DH is vulnerable to active substitution; ECC inputs require curve-membership and subgroup or cofactor checks. Protocol design belongs to the cryptography family.

## Worked Examples

> [!example] Routine computation {ex:12-cryptographic-number-theory-routine}
> **Problem.** Run toy RSA with `p=11`, `q=17`, `e=7`, `m=42`.
>
> **Setup.** Compute `n`, `phi`, `d`, and ciphertext.
>
> **Steps.**
>
> 1. `n=187`, `phi=160`.
> 2. `d=23` because `7*23 == 1 (mod 160)`.
> 3. `42^7 == 15 (mod 187)`.
>
> **Answer.** Ciphertext is `15`; decryption with exponent `23` returns `42`.
>
> **Check.** This demonstrates arithmetic only; it is not secure RSA.

> [!example] Conceptual boundary {ex:12-cryptographic-number-theory-boundary}
> **Problem.** Why is unauthenticated Diffie-Hellman not secure against an active attacker?
>
> **Setup.** The arithmetic gives matching keys only between the parties whose public values are used.
>
> **Steps.**
>
> 1. Alice sends `g^a`; Bob sends `g^b`.
> 2. An active attacker can replace both values with values of the attacker's choice.
> 3. Alice and Bob each compute a key with the attacker, not with each other.
>
> **Answer.** DH needs authentication to bind public values to identities.
>
> **Check.** Correct group algebra does not imply authenticated key exchange.

> [!example] Source-backed continuation {ex:12-cryptographic-number-theory-continuation}
> **Problem.** Route ECC public-key validation before scalar multiplication.
>
> **Setup.** Received value should represent a point in a specified subgroup.
>
> **Steps.**
>
> 1. Check encoding and field-coordinate ranges.
> 2. Check the curve equation and reject forbidden identity encodings when required.
> 3. Check subgroup order or apply the specified cofactor procedure.
> 4. Only then compute scalar multiplication.
>
> **Answer.** Validation is part arithmetic and part protocol boundary.
>
> **Source route.** ECC arithmetic routes to the Washington and Silverman elliptic-curve files; protocol/security practice routes to repository cryptography boundary docs and the cryptography family.

## Visible Practice Flow

1. `exr:12-cryptographic-number-theory-routine`: run toy RSA arithmetic.
2. `exr:12-cryptographic-number-theory-conceptual`: separate correctness from security.
3. `exr:12-cryptographic-number-theory-derivation`: prove DH shared-value equality.
4. `exr:12-cryptographic-number-theory-synthesis`: list public-key validation checks.
5. `exr:12-cryptographic-number-theory-error-diagnosis`: identify why textbook RSA is not a secure encryption scheme.

## Working Method

1. State whether the task is arithmetic demonstration, hardness assumption, or protocol claim.
2. Name the group and subgroup.
3. Verify parameters, public inputs, randomness needs, and authentication boundary.
4. Route implementation security to cryptography-specific material.

## Common Failure Mode

Do not say "the math works" and conclude "the protocol is secure." Correctness is one condition; security requires a threat model.

## Replies

To the first objection: correctness is necessary, not sufficient. To the second: toy examples are useful when clearly labeled. To the third: number theory supplies foundations and validation language, while full protocol analysis belongs to cryptography.
