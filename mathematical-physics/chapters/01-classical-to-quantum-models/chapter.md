---
title: Classical To Quantum Models
status: drafted
sources:
  - mathematical-physics-source-notes section-classical-to-quantum-models
kg_deps: []
exports:
  - def:mathematical-physics-classical-to-quantum-models
  - thm:mathematical-physics-classical-to-quantum-models
---

<!-- markdownlint-disable MD028 -->

## Question

How does a classical variational model become a quantum model without losing track of the states, observables, and hypotheses that made the classical calculation meaningful?

## Learning Targets

- Derive Euler-Lagrange and Hamilton equations from one concrete action.
- Use Poisson brackets as the classical observable algebra.
- Explain what changes, and what does not change, when observables become operators.
- Route a modeling problem through Lagrangian, Hamiltonian, or quantum language.

## Prerequisites

This chapter assumes functional analysis, differential geometry, Lie theory, and partial differential equations at the level listed in `book.json`. It uses `docs/mathematical-physics-source-notes.md` and `sources/mathematical-physics/` as source boundaries. The exposition below is clean-room synthesis: no restricted cache prose is copied or reconstructed.

## Motivation

Mathematical physics is not one method. It is a disciplined match between a physical question and the mathematical structure that can carry it. For this chapter the load-bearing targets are Hamiltonian mechanics, observables, and state spaces. The learner should leave able to name the model data, choose the correct route, carry out one derivation, and say what the answer means physically.

A reliable habit is to separate four layers:

1. State space: where possible states live.
2. Generator: what produces motion, evolution, or constraint.
3. Observable: what can be measured or compared.
4. Boundary data: what domains, endpoints, gauges, or asymptotics are part of the model.

Skipping one layer is usually how formal calculations become wrong.

## Core Definitions

> [!def] Classical To Quantum Models Core Object {#def:mathematical-physics-classical-to-quantum-models}
> A classical-to-quantum model starts with a configuration space, an action or Hamiltonian, a phase space of states, and a real algebra of classical observables. Quantization replaces the classical state-observable pairing by a Hilbert-space state and operator-observable pairing while preserving the role of generators, symmetries, and measured quantities.

> [!thm] Classical To Quantum Models Working Test {#thm:mathematical-physics-classical-to-quantum-models}
> Use the Lagrangian route when constraints and variational principles are primary. Use the Hamiltonian route when conserved quantities, canonical coordinates, or time evolution are primary. Use the quantum route only after the state space, observable rule, and domain of the proposed operators are explicit.

## Standard Workflow

1. Name the state space before writing equations.
2. State the generator: action, Hamiltonian, operator, connection, or field equation.
3. Record domains, boundary conditions, and symmetry assumptions.
4. Compute in the representation where the structure is simplest.
5. Translate the answer back into physical language and check limiting cases.

This workflow keeps the learner from using a famous formula outside the hypotheses that make the formula true.

## Worked Route: oscillator from action to operator

Start with one degree of freedom and action

```text
S[q] = integral from t0 to t1 of (m qdot(t)^2/2 - k q(t)^2/2) dt.
```

Vary paths with fixed endpoints: q_epsilon = q + epsilon eta and eta(t0) = eta(t1) = 0. The first variation is

```text
dS/d epsilon at 0
  = integral (m qdot eta_dot - k q eta) dt
  = [m qdot eta] from t0 to t1 - integral (m qddot + k q) eta dt.
```

The boundary term vanishes, and arbitrariness of eta gives `m qddot + k q = 0`. The momentum is p = dL/d qdot = m qdot. The Legendre transform gives

```text
H(q,p) = p qdot - L = p^2/(2m) + k q^2/2.
```

Hamilton equations recover the same motion: qdot = dH/dp = p/m and pdot = -dH/dq = -k q. Classical observables are functions f(q,p), with infinitesimal evolution df/dt = {f,H}. The quantum preview sends q and p to operators Q and P and replaces {q,p} = 1 by [Q,P] = i hbar I, but the slogan is not enough. One must also name the Hilbert space, common invariant domain, and Hamiltonian operator.

## Physical Interpretation

The action explains the equation of motion, the Hamiltonian explains conserved energy and flow, and the quantum Hamiltonian explains the generator of time evolution. The same symbol H carries different mathematical duties in the three languages.

## Boundary Cases And Nonexamples

Not every canonical-looking formula is a quantization. A nonlinear change of classical coordinates can preserve the symplectic form while making operator ordering nontrivial. Treat quantization as a routed construction, not as mechanical symbol replacement.

A useful nonexample is any solution that keeps the vocabulary but drops the structure. If a problem mentions Hamiltonian mechanics but never specifies a state space or admissible maps, the words are not doing mathematical work yet.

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

- Hamiltonian mechanics: concrete example, nonexample, and routing cue.
- observables: concrete example, nonexample, and routing cue.
- state spaces: concrete example, nonexample, and routing cue.

## Exercises

1. Write the core state space, observable rule, and evolution rule for the worked model in this chapter.
2. Reproduce the main derivation with one hypothesis changed, and state exactly where the route breaks or still works.
3. Give one problem that belongs in this chapter and one that must route to a prerequisite or continuation chapter.
4. Explain the physical interpretation of the main formula without changing the mathematical assumptions.

## Source Notes

- Primary index: `docs/mathematical-physics-source-notes.md`.
- Source cache family: `sources/mathematical-physics/`.
- Source posture: clean-room authoring from standard mathematical knowledge and repo source boundaries; no restricted source prose or unavailable cache text used.
