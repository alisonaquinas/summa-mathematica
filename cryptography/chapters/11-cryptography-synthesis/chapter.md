---
title: Cryptography Synthesis
status: drafted
sources:
  - cryptography-source-notes section-cryptography-synthesis
kg_deps: []
exports:
  - def:cryptography-cryptography-synthesis
  - thm:cryptography-cryptography-synthesis
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner route a cryptographic problem to the right primitive,
proof posture, engineering rule, or continuation topic?

## Objections

One objection says the safest answer is always "use a standard library."
Another says proofs are separate from implementation hygiene. A third says the
book has too many primitives to synthesize cleanly.

## On The Contrary

Cryptography fails when the problem statement is misclassified. Libraries help
only after the caller has chosen the right construction, parameters, context
binding, and operational model.

## Main Answer

> [!def] Cryptography Synthesis Core Object {#def:cryptography-cryptography-synthesis}
> Cryptographic synthesis is the routing discipline that maps a security goal to
> primitives, assumptions, proof definitions, misuse constraints, and
> deployment checks.

> [!thm] Cryptography Synthesis Working Test {#thm:cryptography-cryptography-synthesis}
> A cryptographic design is ready for implementation only when its goal,
> adversary, primitive selection, key lifecycle, randomness or nonce rule,
> context binding, and failure behavior have all been stated.
> [!proof]
> Each item blocks a different class of false solution. A confidentiality goal
> may need AEAD rather than hashing; an active adversary may need authentication
> rather than bare Diffie-Hellman; a nonce rule may determine whether a mode's
> theorem applies; failure behavior may create an oracle even when algorithms
> are standard. Omitting one item leaves a known attack surface unnamed.

Primitive selection begins with the goal. For confidentiality of stored data,
use AEAD with a key-management plan. For sender authenticity with public
verification, use signatures and a trust model. For password storage, use a
password-hashing function with salts and cost parameters, not raw encryption or
fast hashes. For key establishment over a network, use an authenticated standard
protocol rather than assembling DH, signatures, and AEAD by hand.

Proof routing asks what kind of claim is being made. Perfect secrecy is a
distribution equality claim. CPA security is an indistinguishability game.
CCA security adds decryption-oracle resistance. MAC and signature security use
forgery games. Protocol hygiene uses transcript binding, freshness, and
composition reasoning. Engineering guidance uses operational evidence and
standardization; it should not be mislabeled as a theorem.

Concrete computation still matters in synthesis. If a system repeats a CTR
nonce, compute `C xor C'` and look for plaintext relation leakage. If an RSA
example omits padding, test determinism by encrypting the same message twice.
If a signature scheme reuses a nonce, write the modular equation for key
recovery. If a protocol accepts a message twice, trace replay state.

> [!example] Routing A File-Encryption Task {#ex:cryptography-synthesis}
> **Problem.** Encrypt files for later local recovery on one machine.
>
> **Setup.** Goal is confidentiality and integrity at rest; no public-key peer
> is needed.
>
> **Steps.**
>
> 1. Use AEAD for each file or chunk.
> 2. Derive keys from a key-encryption key or password KDF as appropriate.
> 3. Use unique nonces or a misuse-resistant file format.
> 4. Put filename, version, chunk number, and algorithm id in associated data.
> 5. Verify tags before releasing plaintext.
>
> **Answer.** This routes to symmetric AEAD and key management, not RSA.
>
> **Check.** Public-key encryption appears only if sharing with other recipients
> is required.

> [!example] Routing A Signed Update {#ex:cryptography-signed-update-routing}
> **Problem.** A device must accept firmware updates from the vendor.
>
> **Setup.** Goal is public verification of vendor authorization.
>
> **Steps.**
>
> 1. Sign a canonical update manifest, not just the binary blob.
> 2. Include version, device model, hash of payload, algorithm id, and rollback
>    policy.
> 3. Store or validate the vendor public key through a trust anchor.
> 4. Reject wrong model, old version, bad signature, or mismatched payload hash.
>
> **Answer.** This routes to digital signatures plus anti-rollback protocol
> state.
>
> **Check.** Encryption is optional; authenticity is mandatory.

## Working Method

1. State the asset and attacker.
2. Choose confidentiality, integrity, authenticity, anonymity, freshness,
   availability, or proof-of-knowledge goals.
3. Route to primitive families: AEAD, MAC, signature, KEM, PAKE, hash, KDF, or
   protocol.
4. Attach assumptions and definitions.
5. Attach engineering constraints: key storage, randomness, nonce generation,
   side channels, error handling, updates, and deprecation.

## Common Failure Modes

- Choosing encryption when the problem is authenticity.
- Choosing hashing when the problem is keyed integrity.
- Building custom protocols from individually secure primitives.
- Omitting key rotation, compromise recovery, or randomness failure handling.
- Treating old algorithms as safe because no local exploit has been observed.

## Continuation Map

- Side-channel resistance: constant-time code, masking, fault attacks, and
  leakage models.
- Formal protocol verification: symbolic and computational models for full
  handshakes.
- Post-quantum migration: hybrid handshakes, parameter selection, and
  long-term confidentiality.
- Advanced zero knowledge: commitments, Sigma protocols, SNARK/STARK families,
  and Fiat-Shamir caveats.
- Applied key management: hardware roots, envelope encryption, rotation, audit,
  and disaster recovery.

## Exercises

1. Route "verify a downloaded package" to primitives and state the trust model.
2. Route "store API tokens in a database" to primitives and operational checks.
3. Explain why "use SHA-256" is incomplete for password storage.
4. Given a repeated nonce incident, list immediate containment steps.
5. Separate proof claims from engineering claims in a proposed chat protocol.

## Replies

To the first objection: standard libraries are necessary but do not choose the
security goal. To the second: proofs and hygiene meet at assumptions and
interfaces. To the third: the book synthesizes by routing, not by pretending one
primitive solves every task.

## Source Notes

This synthesis chapter uses the cryptography source map as a boundary guide and
does not copy restricted source prose. It consolidates primitive selection,
proof-vs-engineering routing, and continuation topics.
