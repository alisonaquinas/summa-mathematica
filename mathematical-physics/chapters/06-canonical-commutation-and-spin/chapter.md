---
title: Canonical Commutation And Spin
status: drafted
sources:
  - mathematical-physics-source-notes section-canonical-commutation-and-spin
kg_deps: []
exports:
  - def:mathematical-physics-canonical-commutation-and-spin
  - thm:mathematical-physics-canonical-commutation-and-spin
---

<!-- markdownlint-disable MD028 -->

## Question

How do canonical commutation relations encode position-momentum structure, and how does spin show a finite-dimensional symmetry route with no classical position variable?

## Learning Targets

- Distinguish formal CCR from the Weyl form of the relations.
- Explain the meaning and limits of Stone-von Neumann uniqueness.
- Compute spin commutators using Pauli matrices.
- Separate orbital degrees of freedom from internal spin degrees of freedom.

## Prerequisites

This chapter assumes functional analysis, differential geometry, Lie theory, and partial differential equations at the level listed in `book.json`. It uses `docs/mathematical-physics-source-notes.md` and `sources/mathematical-physics/` as source boundaries. The exposition below is clean-room synthesis: no restricted cache prose is copied or reconstructed.

## Motivation

Mathematical physics is not one method. It is a disciplined match between a physical question and the mathematical structure that can carry it. For this chapter the load-bearing targets are CCR, Stone-von Neumann, and SU(2) spin. The learner should leave able to name the model data, choose the correct route, carry out one derivation, and say what the answer means physically.

A reliable habit is to separate four layers:

1. State space: where possible states live.
2. Generator: what produces motion, evolution, or constraint.
3. Observable: what can be measured or compared.
4. Boundary data: what domains, endpoints, gauges, or asymptotics are part of the model.

Skipping one layer is usually how formal calculations become wrong.

## Core Definitions

> [!def] Canonical Commutation And Spin Core Object {#def:mathematical-physics-canonical-commutation-and-spin}
> The canonical commutation relation is the infinitesimal rule [Q,P] = i hbar I for position and momentum on a suitable common domain. The Weyl form uses unitary translation and modulation groups. Spin is represented by finite-dimensional unitary representations of SU(2), with angular momentum operators satisfying the same Lie algebra pattern.

> [!thm] Canonical Commutation And Spin Working Test {#thm:mathematical-physics-canonical-commutation-and-spin}
> Use CCR language only when the domains or Weyl unitaries are named. Use Stone-von Neumann only for finite-dimensional canonical degrees of freedom under the irreducibility and regularity hypotheses. Use SU(2) spin when the observable algebra comes from rotations rather than position on a line.

## Standard Workflow

1. Name the state space before writing equations.
2. State the generator: action, Hamiltonian, operator, connection, or field equation.
3. Record domains, boundary conditions, and symmetry assumptions.
4. Compute in the representation where the structure is simplest.
5. Translate the answer back into physical language and check limiting cases.

This workflow keeps the learner from using a famous formula outside the hypotheses that make the formula true.

## Worked Route: spin one-half commutators

On C^2 define Pauli matrices sigma_x, sigma_y, sigma_z and spin operators S_j = (hbar/2) sigma_j. Direct matrix multiplication gives

```text
sigma_x sigma_y - sigma_y sigma_x = 2 i sigma_z.
```

Therefore [S_x,S_y] = i hbar S_z, with cyclic permutations for the other axes. The eigenvalues of S_z are hbar/2 and -hbar/2. A normalized vector a e_+ + b e_- gives probabilities |a|^2 and |b|^2 for those outcomes.

This example is finite-dimensional, so no domain problem appears. That is exactly why it contrasts cleanly with Q and P on L2(R), where unboundedness and domains are unavoidable.

## Physical Interpretation

Position-momentum commutation and spin commutation share Lie-algebra structure, but their representations behave differently. Spin is internal and finite-dimensional; canonical position-momentum representation is infinite-dimensional and unbounded.

## Boundary Cases And Nonexamples

The Stone-von Neumann theorem is not a blanket uniqueness theorem for quantum field theory. Infinite degrees of freedom admit inequivalent representations, which is one reason QFT requires new machinery.

A useful nonexample is any solution that keeps the vocabulary but drops the structure. If a problem mentions CCR but never specifies a state space or admissible maps, the words are not doing mathematical work yet.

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

- CCR: concrete example, nonexample, and routing cue.
- Stone-von Neumann: concrete example, nonexample, and routing cue.
- SU(2) spin: concrete example, nonexample, and routing cue.

## Exercises

1. Write the core state space, observable rule, and evolution rule for the worked model in this chapter.
2. Reproduce the main derivation with one hypothesis changed, and state exactly where the route breaks or still works.
3. Give one problem that belongs in this chapter and one that must route to a prerequisite or continuation chapter.
4. Explain the physical interpretation of the main formula without changing the mathematical assumptions.

## Source Notes

- Primary index: `docs/mathematical-physics-source-notes.md`.
- Source cache family: `sources/mathematical-physics/`.
- Source posture: clean-room authoring from standard mathematical knowledge and repo source boundaries; no restricted source prose or unavailable cache text used.
