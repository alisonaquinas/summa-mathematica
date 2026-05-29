---
title: Hilbert Space Quantum Mechanics
status: drafted
sources:
  - mathematical-physics-source-notes section-hilbert-space-quantum-mechanics
kg_deps: []
exports:
  - def:mathematical-physics-hilbert-space-quantum-mechanics
  - thm:mathematical-physics-hilbert-space-quantum-mechanics
---

<!-- markdownlint-disable MD028 -->

## Question

What does the Hilbert-space formalism add beyond vectors and matrices, and how do states, observables, and spectral measures produce numerical predictions?

## Learning Targets

- Distinguish vectors, rays, density operators, and expectation functionals.
- Compute probabilities from a finite spectral decomposition.
- Explain why self-adjointness is a property of observables, not cosmetic notation.
- Identify when finite-dimensional intuition hides an infinite-dimensional domain issue.

## Prerequisites

This chapter assumes functional analysis, differential geometry, Lie theory, and partial differential equations at the level listed in `book.json`. It uses `docs/mathematical-physics-source-notes.md` and `sources/mathematical-physics/` as source boundaries. The exposition below is clean-room synthesis: no restricted cache prose is copied or reconstructed.

## Motivation

Mathematical physics is not one method. It is a disciplined match between a physical question and the mathematical structure that can carry it. For this chapter the load-bearing targets are states, observables, and spectral measures. The learner should leave able to name the model data, choose the correct route, carry out one derivation, and say what the answer means physically.

A reliable habit is to separate four layers:

1. State space: where possible states live.
2. Generator: what produces motion, evolution, or constraint.
3. Observable: what can be measured or compared.
4. Boundary data: what domains, endpoints, gauges, or asymptotics are part of the model.

Skipping one layer is usually how formal calculations become wrong.

## Core Definitions

> [!def] Hilbert Space Quantum Mechanics Core Object {#def:mathematical-physics-hilbert-space-quantum-mechanics}
> A Hilbert-space quantum model consists of a complex Hilbert space, states represented by unit vectors up to phase or by positive trace-one operators, and observables represented by self-adjoint operators. A spectral measure decomposes an observable into measurement alternatives and assigns probabilities through the state.

> [!thm] Hilbert Space Quantum Mechanics Working Test {#thm:mathematical-physics-hilbert-space-quantum-mechanics}
> A calculation belongs here when it ends in expectation values, transition amplitudes, or spectral probabilities. If it only manipulates formal differential expressions, route first to unbounded operators. If it only solves a PDE after the Hamiltonian is known, route to Schrodinger evolution or Fourier methods.

## Standard Workflow

1. Name the state space before writing equations.
2. State the generator: action, Hamiltonian, operator, connection, or field equation.
3. Record domains, boundary conditions, and symmetry assumptions.
4. Compute in the representation where the structure is simplest.
5. Translate the answer back into physical language and check limiting cases.

This workflow keeps the learner from using a famous formula outside the hypotheses that make the formula true.

## Worked Route: two-level measurement

Let H = C^2 with normalized state psi = a e_+ + b e_- and |a|^2 + |b|^2 = 1. Define the spin-z observable by A e_+ = alpha e_+ and A e_- = beta e_-. The spectral projections are P_alpha psi = a e_+ and P_beta psi = b e_-.

```text
Prob(alpha) = ||P_alpha psi||^2 = |a|^2,
Prob(beta) = ||P_beta psi||^2 = |b|^2.
```

The expectation is `<psi, A psi> = alpha |a|^2 + beta |b|^2`. For a mixed state rho, the same observable gives expectation tr(rho A). If rho is diagonal with entries r and 1-r in this basis, the outcome probabilities are r and 1-r. Off-diagonal terms appear only after measuring in a basis that can see the corresponding coherence.

## Physical Interpretation

Quantum probability is not an extra layer placed after linear algebra. The projection-valued decomposition of the observable is the bridge from linear operators to observed alternatives.

## Boundary Cases And Nonexamples

Finite matrices can be diagonalized without discussing domains. Differential observables on L2 spaces cannot. Treating every Hermitian-looking formula as an observable is the main error this chapter prepares the learner to avoid.

A useful nonexample is any solution that keeps the vocabulary but drops the structure. If a problem mentions states but never specifies a state space or admissible maps, the words are not doing mathematical work yet.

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

- states: concrete example, nonexample, and routing cue.
- observables: concrete example, nonexample, and routing cue.
- spectral measures: concrete example, nonexample, and routing cue.

## Exercises

1. Write the core state space, observable rule, and evolution rule for the worked model in this chapter.
2. Reproduce the main derivation with one hypothesis changed, and state exactly where the route breaks or still works.
3. Give one problem that belongs in this chapter and one that must route to a prerequisite or continuation chapter.
4. Explain the physical interpretation of the main formula without changing the mathematical assumptions.

## Source Notes

- Primary index: `docs/mathematical-physics-source-notes.md`.
- Source cache family: `sources/mathematical-physics/`.
- Source posture: clean-room authoring from standard mathematical knowledge and repo source boundaries; no restricted source prose or unavailable cache text used.
