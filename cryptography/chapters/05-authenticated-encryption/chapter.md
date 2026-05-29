---
title: Authenticated Encryption
status: drafted
sources:
  - cryptography-source-notes section-authenticated-encryption
kg_deps: []
exports:
  - def:cryptography-authenticated-encryption
  - thm:cryptography-authenticated-encryption
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Why does modern symmetric encryption usually require authenticated encryption
with associated data instead of separate "encrypt" and "checksum" steps?

## Objections

One objection says confidentiality and integrity can be patched together later.
Another says encryption already hides attacker changes. A third says associated
data is metadata and therefore outside cryptography.

## On The Contrary

Unauthenticated ciphertext is attacker-controlled input to the decryption
algorithm. Authenticated encryption makes decryption conditional on a tag that
covers both ciphertext and chosen public context.

## Main Answer

> [!def] Authenticated Encryption Core Object {#def:cryptography-authenticated-encryption}
> An authenticated-encryption scheme with associated data, or AEAD scheme, uses
> a secret key, nonce, plaintext, and associated data to produce ciphertext and
> tag. Verification either returns the plaintext or rejects; associated data is
> authenticated but not encrypted.

> [!thm] Authenticated Encryption Working Test {#thm:cryptography-authenticated-encryption}
> Safe symmetric message protection must provide both privacy and ciphertext
> integrity under the mode's nonce rules; encrypt-then-MAC is the standard
> composition pattern when separate primitives are used.
> [!proof]
> If decryption releases plaintext before integrity is checked, modified
> ciphertext can trigger parsing, padding, or oracle behavior. In
> encrypt-then-MAC, verification runs on the nonce, associated data, and
> ciphertext before decryption, so invalid ciphertext does not enter the
> plaintext-processing path.

Associated data is public but security-critical. A packet number, protocol
version, sender identity, transcript hash, algorithm identifier, or database row
key may not need secrecy. It still must be bound to the ciphertext so that a
valid encrypted field cannot be moved to another context.

Composition order matters. MAC-then-encrypt can hide the tag but may expose
padding and validity oracles if decryption happens first. Encrypt-and-MAC can
leak equality or structure through a MAC on plaintext, depending on the scheme.
Encrypt-then-MAC gives a clean gate: reject before decryption.

Nonce misuse is the main operational boundary. In many AEAD modes, repeating a
nonce under the same key can reveal plaintext relations and may also damage tag
security. Misuse-resistant designs reduce damage, but they do not turn nonce
discipline into optional housekeeping.

> [!example] Encrypt-Then-MAC Check {#ex:cryptography-authenticated-encryption}
> **Problem.** A receiver gets `(N,A,C,T)`. The tag was computed as
> `T=MAC_K2(N || A || C)`. What should the receiver do first?
>
> **Setup.** Encryption key `K1` and MAC key `K2` are separate.
>
> **Steps.**
>
> 1. Recompute `T* = MAC_K2(N || A || C)`.
> 2. Compare `T*` with `T`.
> 3. If they differ, reject without decrypting.
> 4. Only after acceptance, decrypt `C` with `K1` and nonce `N`.
>
> **Answer.** Verify first, decrypt second.
>
> **Check.** Invalid ciphertext never reaches plaintext parsing.

> [!example] Associated-Data Swap {#ex:cryptography-aead-associated-data}
> **Problem.** A valid ciphertext for account `alice` is copied into account
> `bob`. What prevents acceptance?
>
> **Setup.** The account id is included as associated data.
>
> **Steps.**
>
> 1. Sender tags `A=alice-id` together with the ciphertext.
> 2. Attacker moves the ciphertext but the receiver checks under `A=bob-id`.
> 3. The recomputed tag input differs.
> 4. Verification rejects.
>
> **Answer.** Binding associated data blocks the context swap.
>
> **Check.** Encryption alone would not know the storage context.

## Working Method

1. Choose an AEAD construction rather than ad hoc encryption plus checksum.
2. Allocate a nonce rule: counter, random with collision analysis, or synthetic.
3. Put protocol context in associated data.
4. Verify tags before decryption and before parsing plaintext.
5. Treat rejection behavior as part of the attack surface.

## Common Failure Modes

- Reusing GCM or CTR-derived nonces under one key.
- Leaving algorithm identifiers or transcript context out of associated data.
- Decrypting before tag verification.
- Returning distinct error messages for padding, parsing, and tag failures.
- Reusing one key directly for unrelated encryption and MAC algorithms.

## Exercises

1. Write receiver pseudocode for encrypt-then-MAC.
2. Give one field that should be associated data rather than plaintext.
3. Explain how nonce reuse in CTR-based AEAD can leak `M xor M'`.
4. Compare MAC-then-encrypt and encrypt-then-MAC at the point where rejection
   occurs.
5. State a misuse case that confidentiality alone cannot prevent.

## Replies

To the first objection: composition is itself a theorem-bearing design choice.
To the second: encryption without authentication can be malleable. To the third:
metadata controls meaning and must be cryptographically bound.

## Source Notes

This chapter uses the source map for AEAD, composition, and misuse cases. It
uses clean-room examples and does not copy restricted source prose.
