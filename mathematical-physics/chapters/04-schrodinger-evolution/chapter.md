---
title: Schrodinger Evolution
status: drafted
sources:
  - mathematical-physics-source-notes section-schrodinger-evolution
kg_deps: []
exports:
  - def:mathematical-physics-schrodinger-evolution
  - thm:mathematical-physics-schrodinger-evolution
---

<!-- markdownlint-disable MD028 -->

## Question

How does a self-adjoint Hamiltonian become a time evolution, and what does the free particle solution look like in spectral variables?

## Learning Targets

- State the role of strongly continuous unitary groups.
- Use Stone theorem as the bridge between Hamiltonians and evolution.
- Solve the free Schrodinger equation in Fourier variables.
- Check conservation of norm and energy from unitarity.

## Prerequisites

This chapter assumes functional analysis, differential geometry, Lie theory, and partial differential equations at the level listed in `book.json`. It uses `docs/mathematical-physics-source-notes.md` and `sources/mathematical-physics/` as source boundaries. The exposition below is clean-room synthesis: no restricted cache prose is copied or reconstructed.

## Motivation

Mathematical physics is not one method. It is a disciplined match between a physical question and the mathematical structure that can carry it. For this chapter the load-bearing targets are unitary groups, Stone theorem, and free evolution. The learner should leave able to name the model data, choose the correct route, carry out one derivation, and say what the answer means physically.

A reliable habit is to separate four layers:

1. State space: where possible states live.
2. Generator: what produces motion, evolution, or constraint.
3. Observable: what can be measured or compared.
4. Boundary data: what domains, endpoints, gauges, or asymptotics are part of the model.

Skipping one layer is usually how formal calculations become wrong.

## Core Definitions

> [!def] Schrodinger Evolution Core Object {#def:mathematical-physics-schrodinger-evolution}
> A Schrodinger evolution is a strongly continuous unitary group U(t) on a Hilbert space together with a self-adjoint generator H satisfying U(t) = exp(-i t H / hbar). The state psi(t) = U(t) psi0 solves i hbar psi_t = H psi in the appropriate domain sense.

> [!thm] Schrodinger Evolution Working Test {#thm:mathematical-physics-schrodinger-evolution}
> Do not start with the differential equation alone. First identify a self-adjoint Hamiltonian. Then Stone theorem supplies the unitary group, and only then should pointwise or PDE formulas be interpreted as solutions.

## Standard Workflow

1. Name the state space before writing equations.
2. State the generator: action, Hamiltonian, operator, connection, or field equation.
3. Record domains, boundary conditions, and symmetry assumptions.
4. Compute in the representation where the structure is simplest.
5. Translate the answer back into physical language and check limiting cases.

This workflow keeps the learner from using a famous formula outside the hypotheses that make the formula true.

## Worked Route: free particle via Fourier transform

For a particle on the line, take

```text
H = P^2/(2m) = -(hbar^2/(2m)) d^2/dx^2
```

with its standard self-adjoint domain in L2(R). Let F denote the Fourier transform. In momentum variable xi, F H F^{-1} is multiplication by hbar^2 xi^2/(2m). Thus

```text
(F psi)(t,xi) = exp(-i t hbar xi^2/(2m)) (F psi0)(xi).
```

Returning to x-space gives a dispersive wave. Norm is conserved because multiplication by a complex number of modulus one preserves L2 norm. Energy expectation is conserved because H commutes with its own functional calculus.

## Physical Interpretation

The PDE and operator viewpoints say the same thing only after domain and self-adjointness are fixed. Fourier variables reveal why the free solution disperses but does not lose probability.

## Boundary Cases And Nonexamples

A non-self-adjoint Hamiltonian can still define a formal equation, but it need not preserve norm or probability. That is a mathematical and physical failure, not a minor technicality.

A useful nonexample is any solution that keeps the vocabulary but drops the structure. If a problem mentions unitary groups but never specifies a state space or admissible maps, the words are not doing mathematical work yet.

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

- unitary groups: concrete example, nonexample, and routing cue.
- Stone theorem: concrete example, nonexample, and routing cue.
- free evolution: concrete example, nonexample, and routing cue.

## Exercises

1. Write the core state space, observable rule, and evolution rule for the worked model in this chapter.
2. Reproduce the main derivation with one hypothesis changed, and state exactly where the route breaks or still works.
3. Give one problem that belongs in this chapter and one that must route to a prerequisite or continuation chapter.
4. Explain the physical interpretation of the main formula without changing the mathematical assumptions.

## Source Notes

- Primary index: `docs/mathematical-physics-source-notes.md`.
- Source cache family: `sources/mathematical-physics/`.
- Source posture: clean-room authoring from standard mathematical knowledge and repo source boundaries; no restricted source prose or unavailable cache text used.
