---
title: Security Definitions
status: drafted
sources:
  - cryptography-source-notes section-security-definitions
kg_deps: []
exports:
  - def:cryptography-security-definitions
  - thm:cryptography-security-definitions
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a cryptographer turn a security claim into a threat model, a game,
and a reduction instead of a slogan?

## Objections

One objection says real attacks matter more than definitions. Another says a
small example can prove enough. A third says reductions are too abstract for a
first cryptography chapter.

## On The Contrary

Without a game, "secure" has no opponent, no winning event, and no probability
space. Without a reduction, a proof does not say which assumption carries the
weight.

## Main Answer

> [!def] Security Definitions Core Object {#def:cryptography-security-definitions}
> A security definition is a tuple consisting of a primitive, a correctness
> condition, an adversary interface, a winning event, and a resource bound. The
> primitive gives legal algorithms, correctness says honest use works, the
> interface states what the attacker may query, and the winning event states
> exactly what counts as breaking the system.

> [!thm] Security Definitions Working Test {#thm:cryptography-security-definitions}
> A cryptographic claim is usable only after it identifies the adversary's
> oracle access, the experiment's hidden bit or target value, the success
> probability, and the assumption to which any reduction appeals.
> [!proof]
> Changing any one of these items changes the set of attacks being ruled out.
> A proof for passive eavesdropping need not rule out chosen-ciphertext
> queries, and a proof under pseudorandomness need not prove information
> theoretic secrecy. The named experiment is therefore part of the theorem, not
> commentary after it.

A threat model is not a mood. It is the boundary of the experiment. In
eavesdropping security for secret-key encryption, the adversary sees a
ciphertext and tries to learn which of two chosen messages was encrypted. In
chosen-plaintext security, the adversary may first ask for encryptions of
messages it chooses. In chosen-ciphertext security, decryption access is also
available except for the challenge ciphertext. These are different games.

For a binary game, write `b` for the hidden bit and `b'` for the adversary's
guess. The raw success probability is `Pr[b'=b]`. The advantage is commonly
measured as `|Pr[b'=b] - 1/2|`, or twice that value depending on convention. The
factor is less important than consistency: the theorem, examples, and exercises
must use the same normalization.

Security reductions are conditional algorithms. If adversary `A` wins game `G`
with nonnegligible advantage, the reduction builds algorithm `B` that uses `A`
to solve a hard problem or distinguish a primitive. The proof must track
resources. If `A` makes `q` oracle queries and runs in time `t`, then `B` may
run in time near `t` plus simulation overhead and may lose a factor such as
`q/2^n`. A reduction that hides the loss hides the actual guarantee.

> [!example] One-Time Pad Game {#ex:cryptography-security-definitions}
> **Problem.** Show why the one-time pad has zero distinguishing advantage
> against an eavesdropper when the key is uniform and used once.
>
> **Setup.** Messages are one bit. Encryption is `c=m xor k`, where `k` is a
> uniform bit.
>
> **Steps.**
>
> 1. If `m=0`, then `c=k`, so `Pr[c=0]=1/2`.
> 2. If `m=1`, then `c=1 xor k`, so `Pr[c=0]=Pr[k=1]=1/2`.
> 3. The ciphertext distribution is identical for both messages.
>
> **Answer.** Every adversary has advantage `0` in this eavesdropping game.
>
> **Check.** The claim uses the exact threat model: uniform key, one use, no
> encryption oracle, and no key reuse.

> [!example] Reduction Shape {#ex:cryptography-security-definitions-reduction}
> **Problem.** Explain the reduction behind stream-cipher CPA security from a
> pseudorandom generator.
>
> **Setup.** Encryption sends `c=m xor G(k)`. An adversary distinguishes
> encryptions from random-pad encryptions.
>
> **Steps.**
>
> 1. Build distinguisher `B` that receives a string `s`.
> 2. `B` answers the encryption challenge with `c=m_b xor s`.
> 3. If `s=G(k)`, `A` sees the real stream cipher.
> 4. If `s` is uniform and used once with matching length, `A` sees a one-time
> pad.
> 5. Any difference in `A`'s behavior becomes `B`'s distinguishing advantage.
>
> **Answer.** The security claim is only as strong as the PRG assumption and the
> one-use pad simulation.
>
> **Check.** Reusing `s` would break the simulation, so the reduction must state
> its nonce or single-message boundary.

## Working Method

1. Name the primitive: encryption, MAC, hash, signature, key exchange, or
   protocol.
2. State correctness for honest algorithms.
3. Specify adversary access: passive, CPA, CCA, signing oracle, verification
   oracle, replay channel, or network interleaving.
4. Define the winning event and advantage.
5. State the assumption and reduction loss, or say that the claim is an
   engineering guideline rather than a theorem.

## Common Failure Modes

- Proving eavesdropping security while claiming chosen-plaintext security.
- Treating "128-bit security" as meaningful without saying against which task.
- Omitting nonce uniqueness from a mode proof.
- Forgetting that a certificate or protocol transcript changes the context.
- Giving a reduction without its running time, query count, or advantage loss.

## Exercises

1. Define a CPA game for secret-key encryption with a left-or-right challenge.
2. Explain why deterministic encryption cannot be CPA-secure for repeated
   messages.
3. A proof assumes hash collision resistance but the attack needs only second
   preimage resistance. Identify the mismatch.
4. State the resource loss in a reduction that guesses which one of `q` queries
   is the forgery target.
5. Classify each claim as definition, assumption, construction, or engineering
   hygiene: "AES is fast", "RSA inversion is hard", "EUF-CMA signatures resist
   chosen-message forgery", "nonces must not repeat".

## Replies

To the first objection: real attacks decide which games are worth studying, but
the game states what has been ruled out. To the second: examples expose one
path; definitions quantify over adversaries. To the third: reductions are the
accounting system that prevents a proof from spending an assumption it never
named.

## Source Notes

This chapter is clean-room synthesis from the cryptography source map. It uses
the indexed sources as topic boundaries for threat models, games, and
reductions, and does not copy restricted source prose.
