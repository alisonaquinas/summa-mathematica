---
title: QFT And Scattering Preview
status: drafted
sources:
  - mathematical-physics-source-notes section-qft-and-scattering-preview
kg_deps: []
exports:
  - def:mathematical-physics-qft-and-scattering-preview
  - thm:mathematical-physics-qft-and-scattering-preview
---

<!-- markdownlint-disable MD028 -->

## Question

What changes when quantum mechanics allows variable particle number, asymptotic scattering states, and field-theoretic variational principles?

## Learning Targets

- Describe Fock space as a direct sum of n-particle sectors.
- Use creation and annihilation operators as structured maps between sectors.
- Read scattering through asymptotic comparison of interacting and free evolutions.
- Treat path integrals as a preview tied to stationary phase, not as a replacement for rigor.

## Prerequisites

This chapter assumes functional analysis, differential geometry, Lie theory, and partial differential equations at the level listed in `book.json`. It uses `docs/mathematical-physics-source-notes.md` and `sources/mathematical-physics/` as source boundaries. The exposition below is clean-room synthesis: no restricted cache prose is copied or reconstructed.

## Motivation

Mathematical physics is not one method. It is a disciplined match between a physical question and the mathematical structure that can carry it. For this chapter the load-bearing targets are Fock space, scattering, and path-integral boundary. The learner should leave able to name the model data, choose the correct route, carry out one derivation, and say what the answer means physically.

A reliable habit is to separate four layers:

1. State space: where possible states live.
2. Generator: what produces motion, evolution, or constraint.
3. Observable: what can be measured or compared.
4. Boundary data: what domains, endpoints, gauges, or asymptotics are part of the model.

Skipping one layer is usually how formal calculations become wrong.

## Core Definitions

> [!def] QFT And Scattering Preview Core Object {#def:mathematical-physics-qft-and-scattering-preview}
> A QFT preview model replaces one fixed-particle Hilbert space by Fock space, where particle number can change. Creation and annihilation operators move between sectors. Scattering theory compares interacting dynamics with free asymptotic dynamics through wave operators and an S-matrix when those objects exist.

> [!thm] QFT And Scattering Preview Working Test {#thm:mathematical-physics-qft-and-scattering-preview}
> Use this chapter as a boundary chapter. It may introduce Fock space, scattering notation, and action-functional intuition, but claims about interacting fields require extra analytic machinery not developed in the preceding quantum-mechanics chapters.

## Standard Workflow

1. Name the state space before writing equations.
2. State the generator: action, Hamiltonian, operator, connection, or field equation.
3. Record domains, boundary conditions, and symmetry assumptions.
4. Compute in the representation where the structure is simplest.
5. Translate the answer back into physical language and check limiting cases.

This workflow keeps the learner from using a famous formula outside the hypotheses that make the formula true.

## Worked Route: bosonic ladder on Fock space

For one mode, bosonic Fock space has orthonormal basis |0>, |1>, |2>, ... . Define

```text
a |n> = sqrt(n) |n-1>,
a_star |n> = sqrt(n+1) |n+1>.
```

Then a a_star |n> = (n+1) |n>, while a_star a |n> = n |n>. Hence [a,a_star] |n> = |n>. The number operator N = a_star a satisfies N |n> = n |n>. This is the oscillator algebra, but the interpretation changes: |n> records n quanta in a mode.

Scattering theory asks whether a state that looks free in the distant past evolves through interaction and again looks free in the distant future. Formally one studies wave operators Omega_- and Omega_+ and sets S = Omega_+^* Omega_- when the construction is valid.

## Physical Interpretation

The field-theory preview keeps three ideas visible: variable particle number, symmetry representation on fields, and asymptotic comparison. The path integral is introduced as stationary-phase intuition for action principles, not as license to ignore operator domains.

## Boundary Cases And Nonexamples

Many QFT formulas are formal without renormalization, domain control, or distribution-valued fields. This chapter marks the continuation map rather than pretending the whole subject follows from finite-dimensional quantum mechanics.

A useful nonexample is any solution that keeps the vocabulary but drops the structure. If a problem mentions Fock space but never specifies a state space or admissible maps, the words are not doing mathematical work yet.

## Route Selection

| Need | Use this route | Main trap |
|---|---|---|
| Equations from an action | Variational mechanics | Dropping boundary terms without checking endpoint conditions |
| Conserved quantities or flow | Hamiltonian mechanics | Treating canonical coordinates as coordinate-free data |
| Measurement predictions | Operator and spectral language | Calling a symmetric expression self-adjoint without a domain check |
| Wave propagation or inversion | PDE, Fourier, and Green methods | Forgetting boundary conditions in the kernel or spectrum |
| Spacetime or field constraints | Tensor and symmetry methods | Mistaking coordinate components for invariant statements |

## Diagnostic Checklist

- What is the state space, configuration space, manifold, or function space?
- What object generates motion: action, Hamiltonian, differential operator, connection, or field equation?
- Which observables are meaningful in this model, and where are they defined?
- Which boundary conditions, domains, gauges, or asymptotic assumptions are part of the model?
- Which symmetry is being used, and does it commute with the operator or equation in question?
- What limiting case should reproduce a familiar classical, quantum, PDE, or geometric result?

## Common Failure Modes

- Starting from a famous formula before naming its hypotheses.
- Mixing Lagrangian, Hamiltonian, and operator routes without checking that the transformations are valid.
- Suppressing domains for unbounded operators because finite matrices feel familiar.
- Using Fourier or Green formulas from the wrong boundary-value problem.
- Treating tensor equations as index manipulation rather than coordinate-independent claims.

## Mini Synthesis

A complete solution should have three visible endings: a mathematical conclusion, a physical interpretation, and a caveat saying which assumption would break the route. This habit is what turns calculation into mathematical physics rather than formal analogy.

## Worked Example Queue

- Fock space: concrete example, nonexample, and routing cue.
- scattering: concrete example, nonexample, and routing cue.
- path-integral boundary: concrete example, nonexample, and routing cue.

## Exercises

1. Write the core state space, observable rule, and evolution rule for the worked model in this chapter.
2. Reproduce the main derivation with one hypothesis changed, and state exactly where the route breaks or still works.
3. Give one problem that belongs in this chapter and one that must route to a prerequisite or continuation chapter.
4. Explain the physical interpretation of the main formula without changing the mathematical assumptions.

## Source Notes

- Primary index: `docs/mathematical-physics-source-notes.md`.
- Source cache family: `sources/mathematical-physics/`.
- Source posture: clean-room authoring from standard mathematical knowledge and repo source boundaries; no restricted source prose or unavailable cache text used.
