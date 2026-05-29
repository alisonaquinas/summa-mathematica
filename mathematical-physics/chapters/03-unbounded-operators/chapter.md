---
title: Unbounded Operators
status: drafted
sources:
  - mathematical-physics-source-notes section-unbounded-operators
kg_deps: []
exports:
  - def:mathematical-physics-unbounded-operators
  - thm:mathematical-physics-unbounded-operators
---

<!-- markdownlint-disable MD028 -->

## Question

Why are domains part of the data for quantum observables, and how does self-adjointness differ from formal symmetry?

## Learning Targets

- Show by integration by parts where boundary terms enter adjoint calculations.
- Separate symmetric, self-adjoint, and essentially self-adjoint operators.
- Recognize momentum and Laplacian examples where boundary conditions decide physics.
- Use domain statements before applying Stone theorem or spectral calculus.

## Prerequisites

This chapter assumes functional analysis, differential geometry, Lie theory, and partial differential equations at the level listed in `book.json`. It uses `docs/mathematical-physics-source-notes.md` and `sources/mathematical-physics/` as source boundaries. The exposition below is clean-room synthesis: no restricted cache prose is copied or reconstructed.

## Motivation

Mathematical physics is not one method. It is a disciplined match between a physical question and the mathematical structure that can carry it. For this chapter the load-bearing targets are domains, adjoints, and self-adjointness. The learner should leave able to name the model data, choose the correct route, carry out one derivation, and say what the answer means physically.

A reliable habit is to separate four layers:

1. State space: where possible states live.
2. Generator: what produces motion, evolution, or constraint.
3. Observable: what can be measured or compared.
4. Boundary data: what domains, endpoints, gauges, or asymptotics are part of the model.

Skipping one layer is usually how formal calculations become wrong.

## Core Definitions

> [!def] Unbounded Operators Core Object {#def:mathematical-physics-unbounded-operators}
> An unbounded operator T on a Hilbert space is a linear map defined on a dense domain D(T), not on the whole space. Its adjoint `T*` is defined by all vectors y for which x -> <Tx,y> is continuous on D(T). A quantum observable requires self-adjointness: `T = T*` as both rule and domain.

> [!thm] Unbounded Operators Working Test {#thm:mathematical-physics-unbounded-operators}
> Before calling an operator an observable, write its domain. Then compute or characterize the adjoint domain. Formal equality of differential expressions proves symmetry only after boundary terms vanish on the stated domain.

## Standard Workflow

1. Name the state space before writing equations.
2. State the generator: action, Hamiltonian, operator, connection, or field equation.
3. Record domains, boundary conditions, and symmetry assumptions.
4. Compute in the representation where the structure is simplest.
5. Translate the answer back into physical language and check limiting cases.

This workflow keeps the learner from using a famous formula outside the hypotheses that make the formula true.

## Worked Route: momentum on an interval

On L2(0,L), consider P = -i d/dx. Start with domain C_c^infty(0,L). For smooth compactly supported f and smooth g,

```text
<P f, g> - <f, P g> = -i f(L) conjugate(g(L)) + i f(0) conjugate(g(0)) = 0.
```

This proves symmetry on the compact-support domain, but not self-adjointness. The adjoint allows absolutely continuous g with derivative in L2 and has no compact-support endpoint restriction. The adjoint domain is larger.

A self-adjoint family appears by imposing phase-periodic boundary conditions `f(L) = exp(i theta) f(0)`. The same condition on g makes the boundary form vanish for both the operator and its adjoint domain. Different theta values represent different allowed quantum momenta on the interval.

## Physical Interpretation

Boundary conditions are not technical clutter. They decide whether a formal generator produces a unitary time evolution and which measurements are physically admissible.

## Boundary Cases And Nonexamples

A symmetric operator can have real expectation values on its domain and still fail to generate dynamics. Self-adjointness is the property needed for spectral projections and unitary evolution.

A useful nonexample is any solution that keeps the vocabulary but drops the structure. If a problem mentions domains but never specifies a state space or admissible maps, the words are not doing mathematical work yet.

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

- domains: concrete example, nonexample, and routing cue.
- adjoints: concrete example, nonexample, and routing cue.
- self-adjointness: concrete example, nonexample, and routing cue.

## Exercises

1. Write the core state space, observable rule, and evolution rule for the worked model in this chapter.
2. Reproduce the main derivation with one hypothesis changed, and state exactly where the route breaks or still works.
3. Give one problem that belongs in this chapter and one that must route to a prerequisite or continuation chapter.
4. Explain the physical interpretation of the main formula without changing the mathematical assumptions.

## Source Notes

- Primary index: `docs/mathematical-physics-source-notes.md`.
- Source cache family: `sources/mathematical-physics/`.
- Source posture: clean-room authoring from standard mathematical knowledge and repo source boundaries; no restricted source prose or unavailable cache text used.
