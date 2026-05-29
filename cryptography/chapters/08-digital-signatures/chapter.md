---
title: Digital Signatures
status: drafted
sources:
  - cryptography-source-notes section-digital-signatures
kg_deps: []
exports:
  - def:cryptography-digital-signatures
  - thm:cryptography-digital-signatures
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What do digital signatures prove, what do they not prove, and how do
unforgeability and certificates fit into real systems?

## Objections

One objection says a signature is just a public-key MAC. Another says verifying
a signature proves the signer intended the whole transaction. A third says
certificates are administrative rather than cryptographic.

## On The Contrary

A signature gives public verifiability for a precisely encoded message under a
public key. Certificates are the mechanism that binds that public key to an
identity or authorization context.

## Main Answer

> [!def] Digital Signatures Core Object {#def:cryptography-digital-signatures}
> A digital-signature scheme consists of key generation, signing, and
> verification algorithms. Its basic security target is existential
> unforgeability under chosen-message attack: after seeing signatures on chosen
> messages, an attacker should not produce a valid signature on a new message.

> [!thm] Digital Signatures Working Test {#thm:cryptography-digital-signatures}
> A signature is meaningful only relative to its message encoding, public-key
> binding, verification algorithm, and unforgeability game.
> [!proof]
> Verification checks a mathematical relation between bytes, signature, and
> public key. It does not identify which human action those bytes represent
> unless the system has unambiguous encoding and trustworthy key-to-identity
> binding. EUF-CMA security then rules out new valid signatures under that key,
> not mistaken interpretation of already signed bytes.

Signature schemes differ, but their security games share a shape. The attacker
gets a public key and signing-oracle access. It may ask for signatures on
messages it chooses. It wins by outputting `(m,sigma)` such that verification
accepts and `m` was not previously submitted to the signing oracle. This rules
out making a new signed statement, not replaying an old signed statement in a
context that forgot freshness.

RSA signatures should be understood through transforms, not textbook exponent
rules. Textbook signing `sigma = m^d mod N` is algebraically malleable: from
signatures on `m1` and `m2`, multiplication gives a signature-like value for
`m1*m2 mod N`. Real RSA signatures hash and encode messages with a secure
padding method before exponentiation.

Schnorr-style signatures show a different pattern. In a group of order `q`,
the signer uses nonce `r`, commitment `R=g^r`, challenge `e=H(R,pk,m)`, and
response `s=r+e*x mod q`, where `x` is the secret key. Verification checks
`g^s = R*pk^e`. Reusing nonce `r` across two messages exposes `x`, because
`s1-s2 = (e1-e2)*x mod q`.

Certificates move signatures into trust systems. A certificate authority signs
a statement connecting a subject, public key, validity period, name constraints,
and permitted usages. Verification must check the chain, time, revocation
policy where applicable, hostname or identity match, and key usage. A valid
signature over a certificate is not enough if the certificate is expired or
valid for the wrong purpose.

> [!example] Schnorr Nonce Reuse Leak {#ex:cryptography-digital-signatures}
> **Problem.** In order `q=17`, two Schnorr-style signatures reuse nonce `r`.
> They have `(e1,s1)=(3,10)` and `(e2,s2)=(8,4)`. Recover secret `x`.
>
> **Setup.** Use `s1-s2 = (e1-e2)*x mod q`.
>
> **Steps.**
>
> 1. `s1-s2 = 10-4 = 6 mod 17`.
> 2. `e1-e2 = 3-8 = -5 = 12 mod 17`.
> 3. Solve `12x=6 mod 17`.
> 4. The inverse of `12` mod `17` is `10`, so `x=60=9 mod 17`.
>
> **Answer.** The secret key is `x=9` in this toy group.
>
> **Check.** Nonce uniqueness is part of signature security.

> [!example] Certificate Verification Checklist {#ex:cryptography-certificates}
> **Problem.** A TLS certificate chain has valid signatures, but the leaf
> certificate is for `api.example.test` and the browser requested
> `pay.example.test`. Should verification accept?
>
> **Setup.** Identity binding is part of certificate validation.
>
> **Steps.**
>
> 1. Check chain signatures.
> 2. Check validity time and usage.
> 3. Check requested hostname against the certificate identity.
> 4. The hostname does not match.
>
> **Answer.** Reject.
>
> **Check.** Signature validity does not override name mismatch.

## Working Method

1. Define the exact byte string being signed.
2. State the signature scheme and nonce requirements.
3. Use EUF-CMA for forgery claims.
4. Bind the public key to identity through certificates, pinning, or another
   trust mechanism.
5. Treat replay, authorization, and user intent as protocol-layer questions.

## Common Failure Modes

- Signing ambiguous encodings such as concatenated fields without lengths.
- Reusing DSA, ECDSA, or Schnorr nonces.
- Accepting signatures under the wrong public key or algorithm.
- Treating a certificate chain as valid without hostname and usage checks.
- Assuming signatures provide secrecy.

## Exercises

1. State the EUF-CMA game for signatures.
2. In the nonce-reuse equation, solve `7x=5 mod 19`.
3. Explain why textbook RSA signatures are malleable.
4. List four checks in certificate validation.
5. Give an example where a valid signature is replayed in the wrong context.

## Replies

To the first objection: MAC verification is secret-key; signature verification
is public-key. To the second: signatures cover bytes, not implied intent. To
the third: certificates are signed statements that make public keys usable.

## Source Notes

This chapter uses the indexed sources for signature schemes, unforgeability,
and certificates. Computations are original toy examples.
