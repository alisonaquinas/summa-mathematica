---
title: Einstein Equations
status: drafted
sources:
  - mathematical-physics-source-notes section-einstein-equations
kg_deps: []
exports:
  - def:mathematical-physics-einstein-equations
  - thm:mathematical-physics-einstein-equations
---

<!-- markdownlint-disable MD028 -->

## Question

How do curvature and stress-energy meet in the Einstein field equation, and why is the Einstein tensor the right geometric object?

## Learning Targets

- Define stress-energy as the local density and flux of energy and momentum.
- Explain why the Einstein tensor is divergence-free.
- Read the field equation as geometry equals matter content.
- Check Newtonian and vacuum limits as sanity tests.

## Prerequisites

This chapter assumes functional analysis, differential geometry, Lie theory, and partial differential equations at the level listed in `book.json`. It uses `docs/mathematical-physics-source-notes.md` and `sources/mathematical-physics/` as source boundaries. The exposition below is clean-room synthesis: no restricted cache prose is copied or reconstructed.

## Motivation

Mathematical physics is not one method. It is a disciplined match between a physical question and the mathematical structure that can carry it. For this chapter the load-bearing targets are stress-energy, Einstein tensor, and field equation. The learner should leave able to name the model data, choose the correct route, carry out one derivation, and say what the answer means physically.

A reliable habit is to separate four layers:

1. State space: where possible states live.
2. Generator: what produces motion, evolution, or constraint.
3. Observable: what can be measured or compared.
4. Boundary data: what domains, endpoints, gauges, or asymptotics are part of the model.

Skipping one layer is usually how formal calculations become wrong.

## Core Definitions

> [!def] Einstein Equations Core Object {#def:mathematical-physics-einstein-equations}
> The Einstein field equation relates the Einstein tensor G_mu_nu, metric g_mu_nu, cosmological constant Lambda, and stress-energy tensor T_mu_nu by G_mu_nu + Lambda g_mu_nu = 8 pi G T_mu_nu in units with c = 1. The left side is geometric; the right side encodes matter and fields.

> [!thm] Einstein Equations Working Test {#thm:mathematical-physics-einstein-equations}
> A proposed relativistic model must specify the metric, compute curvature, state the stress-energy tensor, and check conservation. Vacuum does not mean flat; it means T_mu_nu = 0, so curvature can still remain through tidal degrees of freedom.

## Standard Workflow

1. Name the state space before writing equations.
2. State the generator: action, Hamiltonian, operator, connection, or field equation.
3. Record domains, boundary conditions, and symmetry assumptions.
4. Compute in the representation where the structure is simplest.
5. Translate the answer back into physical language and check limiting cases.

This workflow keeps the learner from using a famous formula outside the hypotheses that make the formula true.

## Worked Route: why conservation is built in

The Ricci tensor R_mu_nu and scalar curvature R combine to form

```text
G_mu_nu = R_mu_nu - (1/2) R g_mu_nu.
```

The contracted Bianchi identity gives nabla^mu G_mu_nu = 0. If the field equation is G_mu_nu = 8 pi G T_mu_nu, then it forces nabla^mu T_mu_nu = 0.

This is not ordinary coordinate-wise conservation of a vector. It is covariant local conservation, adjusted for curved spacetime. In weak, slowly varying fields the structure is compatible with Newtonian gravity, where a potential Phi satisfies a Poisson equation driven by mass density.

## Physical Interpretation

The equation is constrained by geometry before any particular matter model is chosen. The divergence-free left side is what makes local stress-energy conservation possible in curved spacetime.

## Boundary Cases And Nonexamples

Writing an arbitrary symmetric tensor on the right side is not enough. It must be a physically meaningful stress-energy tensor and satisfy the covariant conservation condition implied by the geometry.

A useful nonexample is any solution that keeps the vocabulary but drops the structure. If a problem mentions stress-energy but never specifies a state space or admissible maps, the words are not doing mathematical work yet.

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

- stress-energy: concrete example, nonexample, and routing cue.
- Einstein tensor: concrete example, nonexample, and routing cue.
- field equation: concrete example, nonexample, and routing cue.

## Exercises

1. Write the core state space, observable rule, and evolution rule for the worked model in this chapter.
2. Reproduce the main derivation with one hypothesis changed, and state exactly where the route breaks or still works.
3. Give one problem that belongs in this chapter and one that must route to a prerequisite or continuation chapter.
4. Explain the physical interpretation of the main formula without changing the mathematical assumptions.

## Source Notes

- Primary index: `docs/mathematical-physics-source-notes.md`.
- Source cache family: `sources/mathematical-physics/`.
- Source posture: clean-room authoring from standard mathematical knowledge and repo source boundaries; no restricted source prose or unavailable cache text used.
