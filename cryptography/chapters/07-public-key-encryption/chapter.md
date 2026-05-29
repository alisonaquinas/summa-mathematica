---
title: Public Key Encryption
status: drafted
sources:
  - cryptography-source-notes section-public-key-encryption
kg_deps: []
exports:
  - def:cryptography-public-key-encryption
  - thm:cryptography-public-key-encryption
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do key exchange, hybrid encryption, and CCA security turn public keys into
usable confidential channels?

## Objections

One objection says public-key encryption means anyone can encrypt and only the
recipient can decrypt, so the story is complete. Another says RSA can encrypt
the whole message directly. A third says chosen-ciphertext security is only a
theoretical strengthening.

## On The Contrary

Modern public-key encryption is usually hybrid: public-key operations establish
or wrap a symmetric key, and symmetric AEAD protects the data. CCA security is
the condition that makes malformed ciphertexts safe to reject in adversarial
networks.

## Main Answer

> [!def] Public Key Encryption Core Object {#def:cryptography-public-key-encryption}
> A public-key encryption workflow consists of public parameters, key
> generation, encapsulation or encryption, decapsulation or decryption, and a
> security game. In deployable systems, it normally combines public-key key
> establishment with symmetric authenticated encryption.

> [!thm] Public Key Encryption Working Test {#thm:cryptography-public-key-encryption}
> A public-key channel is not adequately specified until it states its
> authentication method, hybrid key schedule, randomness requirements, and CCA
> rejection behavior.
> [!proof]
> Public encryption alone does not identify the sender, prevent key
> substitution, or protect application data efficiently. Hybrid encryption
> separates expensive algebra from bulk encryption, while CCA-secure transforms
> prevent decryption oracles from turning malformed ciphertexts into information
> about the plaintext or secret key.

In a key-encapsulation mechanism, the sender uses the receiver's public key to
produce `(ct,K)`, where `ct` is the encapsulation ciphertext and `K` is a shared
secret. The receiver uses the secret key to recover `K` from `ct`. Then a key
derivation function turns `K` and context into AEAD keys. The message itself is
encrypted symmetrically. This is not an optimization afterthought; it is the
architecture that keeps message protection inside well-studied AEAD limits.

Diffie-Hellman key exchange is not encryption by itself. Alice and Bob derive a
shared group element, then derive keys. Without authentication, an active
attacker can run one exchange with Alice and another with Bob. The algebra still
works, but the channel is with the attacker.

CCA security matters because receivers are oracles unless designed otherwise.
If an attacker can submit modified ciphertexts and learn whether decryption
failed, or learn different failure types, that behavior can leak. Secure
designs make invalid ciphertexts produce no useful information beyond rejection.

> [!example] Hybrid Encryption Skeleton {#ex:cryptography-public-key-encryption}
> **Problem.** Protect a 4 MB file for a recipient with public key `pk`.
>
> **Setup.** Use a KEM plus AEAD.
>
> **Steps.**
>
> 1. Run `Encaps(pk)` to get `(ct_kem, shared)`.
> 2. Derive `aead_key = KDF(shared, context)`.
> 3. Encrypt the file with AEAD using a fresh nonce and associated data.
> 4. Send `ct_kem`, nonce, associated data, ciphertext, and tag.
>
> **Answer.** Public-key work protects the symmetric key; AEAD protects the
> file.
>
> **Check.** The recipient rejects before releasing plaintext if AEAD
> verification fails.

> [!example] Unauthenticated DH Attack Shape {#ex:cryptography-unauthenticated-dh}
> **Problem.** Explain why bare Diffie-Hellman does not authenticate.
>
> **Setup.** Alice sends `g^a`; Bob sends `g^b`; no signatures or certificates
> are checked.
>
> **Steps.**
>
> 1. Attacker intercepts Alice's `g^a` and sends `g^x` to Bob.
> 2. Attacker intercepts Bob's `g^b` and sends `g^y` to Alice.
> 3. Alice shares with attacker; Bob shares with attacker.
> 4. Alice and Bob never confirm peer identity cryptographically.
>
> **Answer.** The exchange gives secrecy only against passive observers.
>
> **Check.** Authentication must bind identities or transcript context to the
> key exchange.

## Working Method

1. Decide whether the task is key exchange, KEM, or public-key encryption.
2. Identify peer authentication: certificate, pinned key, signature, PSK, or
   none.
3. Use hybrid encryption for real messages.
4. Bind transcript and algorithm choices into key derivation or associated data.
5. Specify CCA-secure rejection and side-channel behavior.

## Common Failure Modes

- Encrypting bulk data directly with textbook RSA.
- Using public-key encryption without authenticating the public key.
- Treating key exchange output as a final application key without KDF context.
- Revealing decryption failure details.
- Reusing ephemeral DH secrets after compromise assumptions require freshness.

## Exercises

1. Draw the fields sent in a KEM-plus-AEAD ciphertext.
2. Explain why passive DH secrecy does not imply active authentication.
3. State the difference between CPA and CCA access.
4. Give one reason RSA-OAEP-like padding is needed around RSA encryption.
5. List three context strings that should enter a hybrid key derivation.

## Replies

To the first objection: public encryption does not solve authentication or
oracle behavior. To the second: bulk RSA is inefficient and unsafe without
proper transforms. To the third: chosen-ciphertext behavior is exactly what
network attackers try to induce.

## Source Notes

This chapter uses the source map for key exchange, hybrid encryption, and CCA
security. Examples are clean-room teaching examples.
