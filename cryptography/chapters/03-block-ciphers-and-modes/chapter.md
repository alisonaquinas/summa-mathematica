---
title: Block Ciphers And Modes
status: drafted
sources:
  - cryptography-source-notes section-block-ciphers-and-modes
kg_deps: []
exports:
  - def:cryptography-block-ciphers-and-modes
  - thm:cryptography-block-ciphers-and-modes
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a block cipher become a secure message-encryption tool, and where do
modes and nonces enter the proof?

## Objections

One objection says a strong block cipher should be enough by itself. Another
says ECB, CBC, CTR, and GCM are interchangeable wrappers. A third says nonce
rules are operational details rather than mathematics.

## On The Contrary

A block cipher is a keyed permutation on fixed-size blocks. A mode is the
algorithm that turns that fixed-block permutation into encryption for real
messages. The security theorem belongs to the mode, not only to the permutation.

## Main Answer

> [!def] Block Ciphers And Modes Core Object {#def:cryptography-block-ciphers-and-modes}
> A block-cipher mode specifies how a keyed block permutation, message blocks,
> initialization values, counters, padding, and tags are combined. Its security
> depends on both the pseudorandomness of the block cipher and the uniqueness or
> unpredictability conditions required by the mode.

> [!thm] Block Ciphers And Modes Working Test {#thm:cryptography-block-ciphers-and-modes}
> A mode is suitable only after its state rule prevents repeated block-cipher
> inputs under the same key, or after the proof explicitly accounts for any
> collisions it permits.
> [!proof]
> If the same block-cipher input is evaluated twice under the same key in a
> deterministic confidentiality mode, the same output appears twice. That
> equality can reveal repeated blocks or repeated keystream. Modes such as CTR
> enforce unique inputs by counters and nonces; CBC uses chaining and requires a
> fresh unpredictable IV for its classical privacy theorem.

ECB encrypts each block independently: `C_i = E_K(M_i)`. It preserves equality.
If a file has two equal plaintext blocks in positions 2 and 9, ECB has equal
ciphertext blocks in positions 2 and 9. This is not a subtle attack; it is the
mode doing exactly what it was told.

CBC changes the input to the block cipher: `C_i = E_K(M_i xor C_{i-1})`, with
`C_0` an IV. Decryption computes `M_i = D_K(C_i) xor C_{i-1}`. A bit error in
`C_{i-1}` flips the corresponding bit of `M_i`, and corrupts the previous block
through block-cipher decryption. This malleability is one reason encryption
without authentication is not enough.

CTR mode turns a block cipher into a stream cipher. It computes keystream
blocks such as `S_i = E_K(N || i)` and sends `C_i = M_i xor S_i`. Correctness is
immediate. Security requires no repeated `(K,N,i)` input. Reusing nonce `N`
reuses the keystream and exposes `C_i xor C'_i = M_i xor M'_i`.

> [!example] ECB Equality Leak {#ex:cryptography-block-ciphers-and-modes}
> **Problem.** A two-block message is `A || A`. ECB encrypts it as
> `E_K(A) || E_K(A)`. What leaks?
>
> **Setup.** A block cipher is deterministic for fixed `K`.
>
> **Steps.**
>
> 1. Equal plaintext blocks give equal block-cipher inputs.
> 2. Equal inputs under a deterministic function give equal outputs.
> 3. The attacker sees the equality pattern even without knowing `A`.
>
> **Answer.** ECB leaks repeated-block structure.
>
> **Check.** This failure does not require breaking the block cipher.

> [!example] CTR Nonce Reuse {#ex:cryptography-ctr-nonce-reuse}
> **Problem.** CTR mode encrypts two first blocks with the same key and nonce:
> `C=101101` and `C'=001011`. Compute what relation leaks.
>
> **Setup.** Both use the same keystream block `S`.
>
> **Steps.**
>
> 1. `C xor C' = 101101 xor 001011 = 100110`.
> 2. Since `C=M xor S` and `C'=M' xor S`, the keystream cancels.
> 3. The attacker learns `M xor M'=100110`.
>
> **Answer.** Nonce reuse creates the two-time-pad failure.
>
> **Check.** A unique nonce would have produced a different keystream block.

## Working Method

1. Identify the mode and its state variables.
2. State the block-cipher assumption, usually PRP or PRF security.
3. Check IV or nonce requirements: random, unpredictable, unique, or synthetic.
4. Track padding and message length behavior.
5. Add authentication unless the mode already provides it.

## Common Failure Modes

- Using ECB for structured data.
- Reusing CTR or GCM nonces under the same key.
- Treating CBC encryption as integrity protection.
- Accepting padding errors before authentication checks.
- Building a custom mode when a standard AEAD mode is available.

## Exercises

1. Show that ECB leaks equality for any deterministic block cipher.
2. Decrypt one CBC block given `D_K(C_i)=0110` and `C_{i-1}=1011`.
3. Explain why CTR can encrypt a partial final block without padding.
4. State the exact repeated-input condition that breaks CTR privacy.
5. Compare which property an IV needs in CBC and which property a nonce needs
   in CTR.

## Replies

To the first objection: a secure permutation is only a fixed-block tool. To the
second: modes make different promises under different state rules. To the
third: nonce discipline is the combinatorial condition the proof uses.

## Source Notes

This chapter uses the cryptography source map for block ciphers, modes, and
nonce discipline. It avoids restricted source prose and uses fresh toy
computations for illustration.
