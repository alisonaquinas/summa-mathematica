---
title: Hashes And MACs
status: drafted
sources:
  - cryptography-source-notes section-hashes-and-macs
kg_deps: []
exports:
  - def:cryptography-hashes-and-macs
  - thm:cryptography-hashes-and-macs
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should hash functions, MACs, and universal hashing be separated so that
integrity claims do not become confused with confidentiality claims?

## Objections

One objection says a hash proves a message is authentic. Another says collision
resistance is the only hash property that matters. A third says MAC security is
obvious if the tag is long enough.

## On The Contrary

Hashes are usually public and unkeyed. MACs are keyed. A digest can identify
data; it cannot authenticate a sender unless a secret key or signature
structure is part of the construction.

## Main Answer

> [!def] Hashes And MACs Core Object {#def:cryptography-hashes-and-macs}
> A hash function compresses data to a digest and is judged by properties such
> as collision resistance, preimage resistance, and second-preimage resistance.
> A message authentication code is a keyed tagging and verification scheme
> designed to prevent existential forgery under chosen-message queries.

> [!thm] Hashes And MACs Working Test {#thm:cryptography-hashes-and-macs}
> Integrity requires a keyed or public-key authenticity mechanism; collision
> resistance alone does not authenticate a message.
> [!proof]
> Anyone can compute a public hash. If authenticity meant only "tag equals
> hash," an attacker could hash a modified message and send the matching digest.
> A MAC changes the game by making valid tags depend on a secret key, while a
> signature changes it by making verification public but signing secret.

Collision resistance asks an attacker to find any two distinct messages `m` and
`m'` with `H(m)=H(m')`. Second-preimage resistance gives `m` first and asks for
another `m'`. Preimage resistance gives a digest `y` and asks for some `m` with
`H(m)=y`. These are related but not interchangeable. A protocol that only needs
to bind a known file may rely on a different property than one that must resist
chosen-prefix manipulation.

A MAC scheme has algorithms `Tag_K(m)` and `Verify_K(m,t)`. The usual forgery
game lets the attacker request tags for chosen messages and then submit a new
message-tag pair. Winning requires a valid tag on a message not previously
tagged. The phrase "new message" matters; returning an old pair is replay, not
cryptanalysis.

Universal hashing gives a clean arithmetic integrity primitive. For example,
over field `Z_17`, choose secret `a` and define `h_a(x)=a*x mod 17` for one-word
messages. If `x != y`, then `h_a(x)=h_a(y)` implies `a*(x-y)=0 mod 17`. Since
`x-y` is nonzero and invertible mod `17`, this forces `a=0`. If `a` is uniform,
the collision probability is `1/17`. Real constructions handle longer messages
and combine universal hashing with pads or PRFs, but the finite-field counting
is the core.

> [!example] Public Hash Is Not A MAC {#ex:cryptography-hashes-and-macs}
> **Problem.** A system sends `(m, H(m))` over an attacker-controlled channel.
> Explain the forgery.
>
> **Setup.** The hash function is public and unkeyed.
>
> **Steps.**
>
> 1. The attacker chooses a modified message `m*`.
> 2. The attacker computes `H(m*)`.
> 3. The pair `(m*, H(m*))` passes the same public digest check.
>
> **Answer.** The digest detects accidental corruption, not malicious change.
>
> **Check.** No collision was needed.

> [!example] Universal Hash Collision Count {#ex:cryptography-universal-hash}
> **Problem.** Over `Z_17`, use `h_a(x)=a*x mod 17`. For `x=5` and `y=9`, find
> which `a` values collide.
>
> **Setup.** Solve `5a = 9a mod 17`.
>
> **Steps.**
>
> 1. Move terms: `4a = 0 mod 17`.
> 2. Since `4` has inverse `13` mod `17`, multiply both sides by `13`.
> 3. Get `a=0 mod 17`.
>
> **Answer.** Exactly one key value collides, so probability is `1/17`.
>
> **Check.** Prime modulus gives every nonzero difference an inverse.

## Working Method

1. Decide whether the task is identification, commitment, authentication, or
   key derivation.
2. Pick the right property: preimage, second-preimage, collision resistance,
   PRF security, or EUF-CMA security.
3. For MACs, write the tagging oracle and forbidden forgery condition.
4. For universal hashing, reduce collision claims to finite-field equations.
5. Bind context strings and encodings before hashing or tagging.

## Common Failure Modes

- Using `H(secret || message)` without understanding length-extension risks.
- Treating a public checksum as a MAC.
- Comparing tags with timing leakage in real code.
- Authenticating fields without an unambiguous encoding.
- Forgetting replay protection even when tags verify.

## Exercises

1. Give a forged pair for a public-hash integrity check.
2. Distinguish preimage, second-preimage, and collision resistance with one
   sentence each.
3. Over `Z_11`, count collisions for `h_a(x)=a*x mod 11` on `x=2`, `y=7`.
4. State the EUF-CMA winning condition for a MAC.
5. Explain why authenticating `amount || recipient` needs a unique encoding.

## Replies

To the first objection: hashes have no secret. To the second: hash properties
serve different games. To the third: tag length helps only after the tagging
algorithm and key secrecy are sound.

## Source Notes

This chapter uses the mapped cryptography sources for collision resistance,
MACs, and universal hashing. Examples are toy clean-room computations, not
restricted source excerpts.
