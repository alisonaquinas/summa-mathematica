---
title: Post Quantum And Zero Knowledge Preview
status: drafted
sources:
  - cryptography-source-notes section-post-quantum-and-zero-knowledge-preview
kg_deps: []
exports:
  - def:cryptography-post-quantum-and-zero-knowledge-preview
  - thm:cryptography-post-quantum-and-zero-knowledge-preview
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What should a first cryptography course say about post-quantum boundaries,
interactive proofs, and zero knowledge without pretending to finish those
subjects?

## Objections

One objection says post-quantum cryptography belongs outside classical
cryptography. Another says zero knowledge is a protocol trick, not a core idea.
A third says previews risk giving false confidence.

## On The Contrary

The boundary matters because RSA, finite-field Diffie-Hellman, and elliptic
curve Diffie-Hellman depend on assumptions broken by large fault-tolerant
quantum computers. Zero knowledge matters because it separates proving a
statement from revealing a witness.

## Main Answer

> [!def] Post Quantum And Zero Knowledge Preview Core Object {#def:cryptography-post-quantum-and-zero-knowledge-preview}
> A post-quantum or zero-knowledge preview identifies continuation topics:
> lattice-based and other quantum-resistant assumptions, interactive proof
> structure, completeness, soundness, and zero-knowledge simulation. It does
> not replace a full treatment of these theories.

> [!thm] Post Quantum And Zero Knowledge Preview Working Test {#thm:cryptography-post-quantum-and-zero-knowledge-preview}
> A responsible preview states the boundary: which classical assumptions become
> fragile under quantum algorithms, which new assumptions are being used, and
> which proof properties are asserted rather than proved in full.
> [!proof]
> A migration or proof-system claim can fail by mixing threat models. Saying
> "post-quantum" without naming the assumption gives no security target.
> Saying "zero knowledge" without completeness, soundness, and simulation gives
> no proof target. The preview is useful only when it routes the learner to the
> missing formal machinery.

Post-quantum cryptography is not "cryptography with larger keys." Symmetric
primitives are affected differently than public-key primitives: Grover-style
search changes brute-force margins, while Shor-style algorithms break the main
factoring and discrete-log assumptions behind RSA, finite-field DH, and ECC.
Lattice-based schemes use different hard problems, often phrased through noisy
linear equations or short-vector structure. Their security and implementation
hazards are their own subject.

A toy noisy-equation example shows the flavor. Work mod `17`. Let secret
`s=5`. A clean equation might reveal `a*s mod 17`; with `a=3`, this is `15`.
Add small noise `e=1` and publish `b=16`. One sample is easy to explain but not
enough to solve. Real lattice schemes use high dimension, carefully sampled
noise, and reductions connecting average-case problems to worst-case lattice
problems under specific parameters.

Interactive proofs separate verifier confidence from direct witness transfer.
Completeness says an honest prover convinces the verifier of true statements.
Soundness says a cheating prover cannot convince the verifier of false
statements except with small probability. Zero knowledge adds that the verifier
learns nothing beyond validity, formalized by a simulator that can produce an
indistinguishable transcript without the witness.

> [!example] Repeated Challenge Soundness {#ex:cryptography-post-quantum-and-zero-knowledge-preview}
> **Problem.** A toy protocol catches a cheating prover with probability `1/2`
> per independent round. What is the chance the prover survives `10` rounds?
>
> **Setup.** Assume independent challenges.
>
> **Steps.**
>
> 1. Survival in one round has probability `1/2`.
> 2. Survival in ten independent rounds has probability `(1/2)^10`.
> 3. `(1/2)^10 = 1/1024`.
>
> **Answer.** Soundness error is `1/1024` in this toy model.
>
> **Check.** Independence and correct challenge generation are assumptions.

> [!example] Lattice Boundary Computation {#ex:cryptography-lattice-boundary}
> **Problem.** In the toy equation `b=a*s+e mod 17`, compute `b` for
> `a=7`, `s=4`, and `e=-1`.
>
> **Setup.** Reduce mod `17`.
>
> **Steps.**
>
> 1. `a*s = 7*4 = 28`.
> 2. Add noise: `28-1=27`.
> 3. Reduce: `27=10 mod 17`.
>
> **Answer.** The published value is `b=10`.
>
> **Check.** This demonstrates noisy modular arithmetic, not a secure scheme.

## Working Method

1. Classify the assumption: factoring, discrete log, lattice, code, hash-based,
   multivariate, or other.
2. State the quantum threat model and parameter goal.
3. For proof systems, state completeness, soundness, and zero knowledge
   separately.
4. Identify what is only previewed and what requires a continuation chapter.
5. Avoid deploying toy protocols or unreviewed parameter sets.

## Common Failure Modes

- Saying "quantum-safe" without naming algorithm, parameter set, and migration
  context.
- Assuming ECC can be rescued by increasing curve size.
- Confusing zero knowledge with encryption.
- Ignoring Fiat-Shamir assumptions when turning interactive protocols into
  noninteractive proofs.
- Treating a toy noisy equation as a lattice scheme.

## Exercises

1. Explain why Shor-style attacks threaten RSA and ECC assumptions.
2. Compute `b=a*s+e mod 23` for `a=6`, `s=9`, `e=2`.
3. State completeness and soundness for a proof protocol.
4. Explain what a simulator is meant to show in zero knowledge.
5. List two reasons post-quantum migration is a protocol task, not only a
   primitive swap.

## Replies

To the first objection: post-quantum boundaries explain when earlier chapters'
assumptions stop applying. To the second: zero knowledge is a definition-level
change in what a proof reveals. To the third: the preview is useful only because
it marks its own limits.

## Source Notes

This chapter uses the source map for lattice boundaries, interactive proofs,
and zero-knowledge boundaries. It provides original toy computations and leaves
full theory to continuation work.
