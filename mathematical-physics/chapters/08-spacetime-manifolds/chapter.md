---
title: Spacetime Manifolds
status: drafted
sources:
  - mathematical-physics-source-notes section-spacetime-manifolds
kg_deps: []
exports:
  - def:mathematical-physics-spacetime-manifolds
  - thm:mathematical-physics-spacetime-manifolds
---

<!-- markdownlint-disable MD028 -->

## Question

What geometric data turn a manifold into spacetime, and how do connection and curvature translate physical motion into tensor equations?

## Learning Targets

- Read a Lorentzian metric as a causal and measurement structure.
- Use the Levi-Civita connection to write the geodesic equation.
- Explain curvature as failure of second covariant derivatives to commute.
- Prepare tensor notation for Einstein equations without treating indices as decoration.

## Prerequisites

This chapter assumes functional analysis, differential geometry, Lie theory, and partial differential equations at the level listed in `book.json`. It uses `docs/mathematical-physics-source-notes.md` and `sources/mathematical-physics/` as source boundaries. The exposition below is clean-room synthesis: no restricted cache prose is copied or reconstructed.

## Motivation

Mathematical physics is not one method. It is a disciplined match between a physical question and the mathematical structure that can carry it. For this chapter the load-bearing targets are Lorentzian metrics, connections, and curvature. The learner should leave able to name the model data, choose the correct route, carry out one derivation, and say what the answer means physically.

A reliable habit is to separate four layers:

1. State space: where possible states live.
2. Generator: what produces motion, evolution, or constraint.
3. Observable: what can be measured or compared.
4. Boundary data: what domains, endpoints, gauges, or asymptotics are part of the model.

Skipping one layer is usually how formal calculations become wrong.

## Core Definitions

> [!def] Spacetime Manifolds Core Object {#def:mathematical-physics-spacetime-manifolds}
> A spacetime model is a smooth manifold equipped with a Lorentzian metric, usually of signature one time direction and three space directions. The metric determines causal cones, lengths of timelike and spacelike vectors, the Levi-Civita connection, and curvature tensors.

> [!thm] Spacetime Manifolds Working Test {#thm:mathematical-physics-spacetime-manifolds}
> Use Lorentzian geometry when the metric determines causality and free-fall, not merely distance. Use connection coefficients for coordinate calculations, but return to tensor statements for invariant meaning.

## Standard Workflow

1. Name the state space before writing equations.
2. State the generator: action, Hamiltonian, operator, connection, or field equation.
3. Record domains, boundary conditions, and symmetry assumptions.
4. Compute in the representation where the structure is simplest.
5. Translate the answer back into physical language and check limiting cases.

This workflow keeps the learner from using a famous formula outside the hypotheses that make the formula true.

## Worked Route: geodesics from proper time

For a timelike curve x^mu(lambda), a convenient Lagrangian is

```text
L = (1/2) g_mu_nu(x) xdot^mu xdot^nu.
```

Euler-Lagrange equations give

```text
d/dlambda (g_alpha_nu xdot^nu)
  - (1/2) partial_alpha g_mu_nu xdot^mu xdot^nu = 0.
```

After multiplying by the inverse metric and symmetrizing derivatives, this becomes

```text
xddot^rho + Gamma^rho_mu_nu xdot^mu xdot^nu = 0.
```

Christoffel symbols are coordinate expressions for the Levi-Civita connection. The equation says the tangent vector transports itself along the curve: free particles follow geodesics.

## Physical Interpretation

The metric is not a background ruler placed on physics. It defines causal structure and inertial motion. Curvature measures how that local inertial structure fails to fit together globally.

## Boundary Cases And Nonexamples

Christoffel symbols can vanish at one point in a good coordinate system, but curvature cannot be transformed away when it is nonzero. Confusing coordinates with geometry is the standard failure mode.

A useful nonexample is any solution that keeps the vocabulary but drops the structure. If a problem mentions Lorentzian metrics but never specifies a state space or admissible maps, the words are not doing mathematical work yet.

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

- Lorentzian metrics: concrete example, nonexample, and routing cue.
- connections: concrete example, nonexample, and routing cue.
- curvature: concrete example, nonexample, and routing cue.

## Exercises

1. Write the core state space, observable rule, and evolution rule for the worked model in this chapter.
2. Reproduce the main derivation with one hypothesis changed, and state exactly where the route breaks or still works.
3. Give one problem that belongs in this chapter and one that must route to a prerequisite or continuation chapter.
4. Explain the physical interpretation of the main formula without changing the mathematical assumptions.

## Source Notes

- Primary index: `docs/mathematical-physics-source-notes.md`.
- Source cache family: `sources/mathematical-physics/`.
- Source posture: clean-room authoring from standard mathematical knowledge and repo source boundaries; no restricted source prose or unavailable cache text used.
