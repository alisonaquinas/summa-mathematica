---
title: Protocol Hygiene
status: drafted
sources:
  - cryptography-source-notes section-protocol-hygiene
kg_deps: []
exports:
  - def:cryptography-protocol-hygiene
  - thm:cryptography-protocol-hygiene
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do replay protection, context binding, and TLS-style orientation prevent
secure primitives from becoming insecure protocols?

## Objections

One objection says strong primitives imply strong protocols. Another says
replay is an application bug, not cryptography. A third says TLS is too large to
inform a first protocol-hygiene chapter.

## On The Contrary

Protocols compose primitives across time, roles, identities, versions, and
error paths. Hygiene is the discipline of binding those dimensions before an
attacker binds them differently.

## Main Answer

> [!def] Protocol Hygiene Core Object {#def:cryptography-protocol-hygiene}
> Protocol hygiene is the set of structural checks that preserve cryptographic
> meaning across a transcript: freshness, role separation, algorithm binding,
> identity binding, replay protection, downgrade resistance, and uniform error
> handling.

> [!thm] Protocol Hygiene Working Test {#thm:cryptography-protocol-hygiene}
> A protocol message is not safe merely because it is encrypted, MACed, or
> signed; it must also be bound to the session, role, algorithm suite, and
> freshness state in which it will be accepted.
> [!proof]
> A valid primitive output can be moved unless verification includes the context
> that makes it meaningful. A MAC over `pay 100` does not say who pays, which
> session is active, whether the message is old, or which direction it belongs
> to. Adding those fields to the transcript and tag inputs changes replay and
> reflection from accepted messages into invalid ones.

Replay attacks reuse old valid data. If a transfer command has a valid MAC but
no nonce, counter, timestamp window, or session identifier, the receiver may
process it twice. The attacker did not forge the MAC. The protocol failed to
state freshness.

Context binding prevents cross-protocol and cross-role substitution. A key
derived for `client write` should not also serve `server write`; a signature for
software update metadata should not verify as a payment approval; a ciphertext
for one database column should not move to another. Labels, transcript hashes,
role tags, and associated data are the usual tools.

TLS is useful as orientation because it makes these concerns visible. A modern
handshake negotiates algorithms, authenticates one or both peers, derives
traffic secrets from transcript context, separates read and write keys, and
protects records with AEAD. The lesson is not to reimplement TLS. The lesson is
to notice how many bindings are needed before application data is trusted.

> [!example] Replay Without Freshness {#ex:cryptography-protocol-hygiene}
> **Problem.** A server accepts `(message, tag)` where `tag=MAC_K(message)`.
> The message is `transfer 100 to Bob`. What can an attacker do?
>
> **Setup.** The channel allows recording and resending packets.
>
> **Steps.**
>
> 1. Attacker records one valid pair.
> 2. Attacker resends the exact same pair later.
> 3. The MAC verifies because the bytes are unchanged.
> 4. If the server has no replay state, it processes the command again.
>
> **Answer.** The attacker replays a valid command without forging a tag.
>
> **Check.** Add a sequence number or unique transaction id inside the MACed
> data and reject repeats.

> [!example] Role Separation {#ex:cryptography-context-binding}
> **Problem.** A protocol derives one key `K` and uses it for both directions.
> Why derive `K_client` and `K_server` instead?
>
> **Setup.** Messages may be reflected by an active attacker.
>
> **Steps.**
>
> 1. With one key, a valid client-format tag may be checked in the server
>    direction unless other fields prevent it.
> 2. Derive `K_client = KDF(secret, "client write")`.
> 3. Derive `K_server = KDF(secret, "server write")`.
> 4. Reflected messages verify under the wrong key and fail.
>
> **Answer.** Direction labels bind messages to roles.
>
> **Check.** The labels must be fixed, unambiguous, and transcript-bound.

## Working Method

1. Draw the transcript in order.
2. Mark identities, roles, algorithms, nonces, counters, and session ids.
3. Decide which fields must be signed, MACed, used in KDF input, or placed in
   AEAD associated data.
4. Define replay state and rejection behavior.
5. Prefer standard protocols when the problem is standard.

## Common Failure Modes

- Replaying valid authenticated messages.
- Negotiating algorithms without authenticating the negotiation transcript.
- Using the same key for multiple roles or protocols.
- Accepting unauthenticated public keys during active key exchange.
- Leaking secrets through detailed failure alerts or timing.

## Exercises

1. Add replay protection to a MACed payment command.
2. Give two fields that should enter a transcript hash.
3. Explain why downgrade resistance requires authenticating negotiation.
4. State why TLS should usually be used rather than replaced.
5. Design labels for client-to-server and server-to-client traffic keys.

## Replies

To the first objection: primitives do not know protocol roles unless told. To
the second: replay is exactly a failure of freshness in the verified data. To
the third: TLS is a map of problems to respect, not a chapter to reproduce.

## Source Notes

This chapter uses the cryptography source map for replay, context binding, and
TLS orientation. It uses clean-room protocol examples.
