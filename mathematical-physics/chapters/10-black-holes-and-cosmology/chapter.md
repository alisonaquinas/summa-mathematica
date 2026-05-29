---
title: Black Holes And Cosmology
status: drafted
sources:
  - mathematical-physics-source-notes section-black-holes-and-cosmology
kg_deps: []
exports:
  - def:mathematical-physics-black-holes-and-cosmology
  - thm:mathematical-physics-black-holes-and-cosmology
---

<!-- markdownlint-disable MD028 -->

## Question

How do exact spacetime metrics reveal horizons, expansion, and causal structure without reducing general relativity to coordinate formulas?

## Learning Targets

- Read the Schwarzschild metric as a vacuum, spherically symmetric solution.
- Identify horizons using causal behavior rather than coordinate panic.
- Use FLRW symmetry to reduce Einstein equations to scale-factor dynamics.
- Compare black-hole and cosmological causal diagrams conceptually.

## Prerequisites

This chapter assumes functional analysis, differential geometry, Lie theory, and partial differential equations at the level listed in `book.json`. It uses `docs/mathematical-physics-source-notes.md` and `sources/mathematical-physics/` as source boundaries. The exposition below is clean-room synthesis: no restricted cache prose is copied or reconstructed.

## Motivation

Mathematical physics is not one method. It is a disciplined match between a physical question and the mathematical structure that can carry it. For this chapter the load-bearing targets are Schwarzschild, FLRW, and causal structure. The learner should leave able to name the model data, choose the correct route, carry out one derivation, and say what the answer means physically.

A reliable habit is to separate four layers:

1. State space: where possible states live.
2. Generator: what produces motion, evolution, or constraint.
3. Observable: what can be measured or compared.
4. Boundary data: what domains, endpoints, gauges, or asymptotics are part of the model.

Skipping one layer is usually how formal calculations become wrong.

## Core Definitions

> [!def] Black Holes And Cosmology Core Object {#def:mathematical-physics-black-holes-and-cosmology}
> Schwarzschild and FLRW metrics are exact solution families of the Einstein equations under strong symmetry assumptions. Schwarzschild models the exterior field of a nonrotating spherical mass. FLRW models homogeneous and isotropic cosmology through a scale factor a(t). Causal structure records which events can influence which other events.

> [!thm] Black Holes And Cosmology Working Test {#thm:mathematical-physics-black-holes-and-cosmology}
> Use exact solutions as geometry laboratories. Ask which symmetry assumptions produced the metric, which coordinates are being used, what curves are null or timelike, and which apparent singularities are geometric rather than coordinate artifacts.

## Standard Workflow

1. Name the state space before writing equations.
2. State the generator: action, Hamiltonian, operator, connection, or field equation.
3. Record domains, boundary conditions, and symmetry assumptions.
4. Compute in the representation where the structure is simplest.
5. Translate the answer back into physical language and check limiting cases.

This workflow keeps the learner from using a famous formula outside the hypotheses that make the formula true.

## Worked Route: radial light in Schwarzschild coordinates

In geometric units, the Schwarzschild line element has radial-time part

```text
ds^2 = -(1 - 2M/r) dt^2 + (1 - 2M/r)^(-1) dr^2.
```

For radial light, ds^2 = 0 and angular terms vanish. Therefore

```text
dr/dt = plus or minus (1 - 2M/r).
```

In these coordinates, outgoing and ingoing coordinate speeds approach zero at r = 2M. This signals a horizon in the coordinate description, not a curvature blow-up there. Curvature invariants identify r = 0 as the true singularity in the idealized solution.

FLRW metrics reverse the focus: symmetry is spatial homogeneity and isotropy, and the unknown is the scale factor a(t). Einstein equations reduce to Friedmann equations relating expansion to density, pressure, curvature, and cosmological constant.

## Physical Interpretation

Black holes teach causal trapping. Cosmology teaches dynamic geometry at the largest scale. Both force the learner to separate invariant causal claims from coordinate-dependent appearances.

## Boundary Cases And Nonexamples

The event horizon is global: it depends on causal access to distant future regions, not only on a local coefficient in one coordinate chart. Coordinate calculations are clues, not final definitions.

A useful nonexample is any solution that keeps the vocabulary but drops the structure. If a problem mentions Schwarzschild but never specifies a state space or admissible maps, the words are not doing mathematical work yet.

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

- Schwarzschild: concrete example, nonexample, and routing cue.
- FLRW: concrete example, nonexample, and routing cue.
- causal structure: concrete example, nonexample, and routing cue.

## Exercises

1. Write the core state space, observable rule, and evolution rule for the worked model in this chapter.
2. Reproduce the main derivation with one hypothesis changed, and state exactly where the route breaks or still works.
3. Give one problem that belongs in this chapter and one that must route to a prerequisite or continuation chapter.
4. Explain the physical interpretation of the main formula without changing the mathematical assumptions.

## Source Notes

- Primary index: `docs/mathematical-physics-source-notes.md`.
- Source cache family: `sources/mathematical-physics/`.
- Source posture: clean-room authoring from standard mathematical knowledge and repo source boundaries; no restricted source prose or unavailable cache text used.
