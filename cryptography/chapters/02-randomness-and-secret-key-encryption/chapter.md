---
title: Randomness And Secret Key Encryption
status: drafted
sources:
  - cryptography-source-notes section-randomness-and-secret-key-encryption
kg_deps: []
exports:
  - def:cryptography-randomness-and-secret-key-encryption
  - thm:cryptography-randomness-and-secret-key-encryption
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do perfect secrecy, pseudorandom generators, and stream ciphers turn shared
secret randomness into confidential messages?

## Objections

One objection says secrecy is just hiding text with a key. Another says a long
pseudorandom string is effectively the same as a uniform string. A third says
stream ciphers are implementation detail and not mathematics.

## On The Contrary

Secret-key encryption is controlled by distribution. Perfect secrecy requires
identical ciphertext distributions; computational secrecy replaces identical
distributions with indistinguishable ones.

## Main Answer

> [!def] Randomness And Secret Key Encryption Core Object {#def:cryptography-randomness-and-secret-key-encryption}
> A secret-key encryption scheme consists of key generation, encryption, and
> decryption algorithms. Its security depends on how key randomness, nonce
> randomness, and generated keystreams are distributed relative to the messages
> and attacker observations.

> [!thm] Randomness And Secret Key Encryption Working Test {#thm:cryptography-randomness-and-secret-key-encryption}
> The one-time pad is perfectly secret when the key is uniform, message-length
> matched, independent, and never reused; a stream-cipher variant inherits only
> computational secrecy from its pseudorandom generator and nonce discipline.
> [!proof]
> For the one-time pad, each fixed message maps each key to exactly one
> ciphertext and each ciphertext to exactly one key. Uniform keys therefore make
> every ciphertext equally likely under every message. A stream cipher replaces
> the uniform pad by generated output, so the same argument works only inside a
> reduction to pseudorandomness, and only when the generated pad is not reused.

For bit strings, the basic operation is `xor`. It is its own inverse:
`(m xor k) xor k = m`. That algebra gives correctness, not security. Security
comes from the distribution of `k`. If `k` is uniform over all strings of the
message length, then `c=m xor k` is uniform no matter what `m` is. If `k` is
short, biased, repeated, or predictable, the same formula may leak.

Concrete computation shows the point. Let `m0=1011`, `m1=0011`, and
`k=1100`. Then `c0=0111` and `c1=1111`. These two ciphertexts are not
themselves meaningful; with a fresh uniform `k`, either message can lead to any
four-bit ciphertext. But if the same key encrypts both messages, then
`c0 xor c1 = m0 xor m1 = 1000`. Key reuse cancels the secret.

A pseudorandom generator expands a short seed into a longer string that no
efficient test should distinguish from uniform. This is not perfect secrecy.
There are fewer seeds than output strings, so the output cannot be statistically
uniform over all long strings. The security claim is computational: efficient
attackers should not notice the difference.

Stream ciphers put this idea into a stateful construction. A key and nonce
produce a keystream block sequence; encryption xors the keystream with the
message. The nonce need not be secret, but under a fixed key it must select a
fresh keystream. Repeating a nonce under the same key repeats the pad and
recreates the two-time-pad failure.

> [!example] Two-Time Pad Leak {#ex:cryptography-randomness-and-secret-key-encryption}
> **Problem.** Two messages are encrypted with the same four-bit pad. Given
> `c0=0111` and `c1=1111`, compute what leaks.
>
> **Setup.** Both ciphertexts use `c=m xor k`.
>
> **Steps.**
>
> 1. Compute `c0 xor c1 = 0111 xor 1111 = 1000`.
> 2. Since `c0 xor c1 = (m0 xor k) xor (m1 xor k)`, the two `k` values cancel.
> 3. The attacker learns `m0 xor m1 = 1000`.
>
> **Answer.** The xor relation between plaintexts leaks exactly.
>
> **Check.** No key recovery was needed; confidentiality already failed.

> [!example] Tiny PRG Distinguishing Test {#ex:cryptography-prg-boundary}
> **Problem.** A generator maps a two-bit seed to a four-bit output by repeating
> the seed twice: `00 -> 0000`, `01 -> 0101`, `10 -> 1010`, `11 -> 1111`.
> Distinguish it from uniform four-bit strings.
>
> **Setup.** Test whether first two bits equal last two bits.
>
> **Steps.**
>
> 1. Generator output always passes the test.
> 2. Uniform four-bit output passes with probability `4/16=1/4`.
> 3. The gap is large, so the generator is not pseudorandom.
>
> **Answer.** This expansion rule is insecure.
>
> **Check.** Length expansion alone is not pseudorandomness.

## Working Method

1. Separate correctness from secrecy.
2. Identify whether the claim is information theoretic or computational.
3. For perfect secrecy, compare ciphertext distributions message by message.
4. For stream ciphers, check key uniqueness, nonce uniqueness, and keystream
   separation.
5. For PRG-based proofs, name the distinguisher and simulation boundary.

## Common Failure Modes

- Reusing a one-time pad or stream-cipher nonce.
- Treating a password, timestamp, or counter as a uniform key.
- Calling a generator secure because its output "looks random" by eye.
- Encrypting structured headers with deterministic keystream reuse.
- Forgetting that compression, length, and metadata may leak outside the
  encryption formula.

## Exercises

1. Prove that `c=m xor k` is perfectly secret for two-bit messages with uniform
   two-bit keys.
2. Give a distinguisher for the generator that outputs `s || s || s`.
3. If `c0 xor c1` is all zeroes under pad reuse, what relation between messages
   is exposed?
4. Explain why a public nonce can be safe while a repeated nonce is not.
5. Design a toy stream-cipher interface and state its required key and nonce
   conditions.

## Replies

To the first objection: hiding text is not enough; the distribution must hide
which message was sent. To the second: pseudorandom and uniform support
different theorems. To the third: stream ciphers are exactly where randomness,
state, and algebra meet.

## Source Notes

This chapter uses the indexed cryptography sources for the separation between
perfect secrecy, PRGs, and practical stream ciphers. Prose and examples are
clean-room constructions.
