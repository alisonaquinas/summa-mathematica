---
title: Oscillator And Hydrogen
status: drafted
sources:
  - mathematical-physics-source-notes section-oscillator-and-hydrogen
kg_deps: []
exports:
  - def:mathematical-physics-oscillator-and-hydrogen
  - thm:mathematical-physics-oscillator-and-hydrogen
---

<!-- markdownlint-disable MD028 -->

## Question

Why are the harmonic oscillator and hydrogen atom the central worked spectral examples, and what methods do they teach beyond their formulas?

## Learning Targets

- Use ladder operators to obtain the oscillator energy spectrum.
- Separate variables for central potentials and read the radial/angular split.
- Connect bound-state spectra to self-adjoint Hamiltonians.
- Identify which details are model-specific and which are reusable spectral methods.

## Prerequisites

This chapter assumes functional analysis, differential geometry, Lie theory, and partial differential equations at the level listed in `book.json`. It uses `docs/mathematical-physics-source-notes.md` and `sources/mathematical-physics/` as source boundaries. The exposition below is clean-room synthesis: no restricted cache prose is copied or reconstructed.

## Motivation

Mathematical physics is not one method. It is a disciplined match between a physical question and the mathematical structure that can carry it. For this chapter the load-bearing targets are ladder operators, central potentials, and spectral examples. The learner should leave able to name the model data, choose the correct route, carry out one derivation, and say what the answer means physically.

A reliable habit is to separate four layers:

1. State space: where possible states live.
2. Generator: what produces motion, evolution, or constraint.
3. Observable: what can be measured or compared.
4. Boundary data: what domains, endpoints, gauges, or asymptotics are part of the model.

Skipping one layer is usually how formal calculations become wrong.

## Core Definitions

> [!def] Oscillator And Hydrogen Core Object {#def:mathematical-physics-oscillator-and-hydrogen}
> A spectral model problem is a self-adjoint Hamiltonian with enough symmetry or algebraic structure to compute eigenvalues and eigenvectors explicitly. The oscillator is governed by ladder operators; the Coulomb problem is governed by central-potential separation and angular momentum.

> [!thm] Oscillator And Hydrogen Working Test {#thm:mathematical-physics-oscillator-and-hydrogen}
> Use ladder operators when the Hamiltonian factors into creation and annihilation terms with controlled commutator. Use central-potential methods when rotational symmetry separates angular and radial variables. Use general spectral theory when explicit formulas stop being available.

## Standard Workflow

1. Name the state space before writing equations.
2. State the generator: action, Hamiltonian, operator, connection, or field equation.
3. Record domains, boundary conditions, and symmetry assumptions.
4. Compute in the representation where the structure is simplest.
5. Translate the answer back into physical language and check limiting cases.

This workflow keeps the learner from using a famous formula outside the hypotheses that make the formula true.

## Worked Route: oscillator ladder spectrum

Set omega = sqrt(k/m). In dimensionless form, define a = (x + d/dx)/sqrt(2) and a_star = (x - d/dx)/sqrt(2). The commutator is [a,a_star] = I and

```text
H = hbar omega (a_star a + 1/2).
```

Let N = a_star a. If N psi = n psi, then N(a_star psi) = (n+1) a_star psi and N(a psi) = (n-1) a psi. Positivity of ||a psi||^2 = <psi, N psi> prevents negative eigenvalues. Repeated lowering stops at a ground state with a psi0 = 0. Thus

```text
E_n = hbar omega (n + 1/2), n = 0,1,2,...
```

Hydrogen uses a different symmetry. Rotational invariance separates angular momentum from the radial Coulomb equation, producing bound energies controlled by a principal quantum number rather than by oscillator raising and lowering.

## Physical Interpretation

These examples are not formula museums. The oscillator teaches algebraic factorization; hydrogen teaches symmetry reduction and the force of central potentials.

## Boundary Cases And Nonexamples

Not every potential has closed-form eigenvalues. The reusable lesson is how symmetry, domains, and spectral methods cooperate, not memorization of two special spectra.

A useful nonexample is any solution that keeps the vocabulary but drops the structure. If a problem mentions ladder operators but never specifies a state space or admissible maps, the words are not doing mathematical work yet.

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

- ladder operators: concrete example, nonexample, and routing cue.
- central potentials: concrete example, nonexample, and routing cue.
- spectral examples: concrete example, nonexample, and routing cue.

## Exercises

1. Write the core state space, observable rule, and evolution rule for the worked model in this chapter.
2. Reproduce the main derivation with one hypothesis changed, and state exactly where the route breaks or still works.
3. Give one problem that belongs in this chapter and one that must route to a prerequisite or continuation chapter.
4. Explain the physical interpretation of the main formula without changing the mathematical assumptions.

## Source Notes

- Primary index: `docs/mathematical-physics-source-notes.md`.
- Source cache family: `sources/mathematical-physics/`.
- Source posture: clean-room authoring from standard mathematical knowledge and repo source boundaries; no restricted source prose or unavailable cache text used.
