---
title: Analytic Continuation
status: tested
sources:
  - complex-analysis-repo-derived §10
kg_deps:
  thm:complex-analysis-analytic-continuation-test:
    - def:complex-analysis-analytic-continuation
    - def:complex-analysis-identity-theorem
    - def:complex-analysis-continuation-chain
    - def:complex-analysis-branch-cut
    - def:complex-analysis-monodromy-warning
exports:
  - def:complex-analysis-analytic-continuation
  - def:complex-analysis-identity-theorem
  - def:complex-analysis-continuation-chain
  - def:complex-analysis-branch-cut
  - def:complex-analysis-monodromy-warning
  - thm:complex-analysis-analytic-continuation-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a holomorphic function defined locally be forced to extend uniquely across a connected region?

## Objections

One objection says that analytic continuation can be handled by pattern matching once formulas are visible. Another says that the domain hypotheses can be repaired after the computation is done.

## On The Contrary

The reliable route is to name the complex object, state the domain, and preserve the invariant that makes the method valid.

## Main Answer

This chapter's load-bearing content is identity theorem, continuation chains, branch cuts, uniqueness versus existence, and monodromy warnings. The working rule is to propagate agreement across overlapping domains, separate uniqueness from existence, and check singular or branch obstructions.

> [!def] Analytic continuation {#def:complex-analysis-analytic-continuation}
> Analytic continuation extends a holomorphic function from one domain to a larger connected setting by agreeing on overlaps.

> [!def] Identity theorem {#def:complex-analysis-identity-theorem}
> If two holomorphic functions on a connected domain agree on a subset with a limit point in the domain, then they agree everywhere on that domain.

> [!def] Continuation chain {#def:complex-analysis-continuation-chain}
> A continuation chain is a sequence of overlapping disks or domains on which local analytic descriptions agree on overlaps.

> [!def] Branch cut {#def:complex-analysis-branch-cut}
> A branch cut removes part of the plane so a multi-valued expression such as logarithm or root can be represented by a single holomorphic branch.

> [!def] Monodromy warning {#def:complex-analysis-monodromy-warning}
> Continuing around a loop may return a different branch unless the domain and function satisfy single-valued continuation conditions.

A power series is local, but agreement on overlaps propagates. The identity theorem forces two holomorphic descriptions to agree on a connected domain once they agree on a set with an interior limit point.

Uniqueness is not existence. Singularities, branch points, and incompatible continuation around loops can prevent extension even when any extension would be unique.

The logarithm shows the danger. Locally one can choose an argument away from zero, but a loop around zero changes the argument by `2 pi`, so a global single-valued logarithm on `C` minus `0` is impossible.

### Worked Example

> [!example] Analytic Continuation worked check {#ex:analytic-continuation-worked-check}
> **Problem.** Why does a holomorphic function that vanishes on `1/n` near `0` vanish identically on the connected domain?
> > **Setup.** The zeros have the limit point `0` inside the domain.
> > **Steps.**
> > 1. Compare with the zero function.
> > 2. Use the identity theorem.
> > 3. Conclude equality on the connected component.
> > **Answer.** The function is identically zero there.
> > **Check.** The limit point is inside the domain.

### Chapter Test

> [!thm] Analytic Continuation Test {#thm:complex-analysis-analytic-continuation-test}
> A solution using analytic continuation is complete when it identifies the object, states the domain and hypotheses, uses the chapter method, and checks the result against the original condition.
> > [!proof]
> > The object and domain determine which definitions apply. The hypotheses license the method: propagate agreement across overlapping domains, separate uniqueness from existence, and check singular or branch obstructions. The final check prevents a calculation that solves a nearby problem but not the stated one.

## Common Failure Mode

Using the identity theorem when the accumulating point is only on the boundary invalidates the argument.

## Practice Directions

- identity: If `f(1/n)=0` and `f` is holomorphic near `0`, what follows?
- overlap: What must hold on overlaps during continuation?
- branch: Why introduce a branch cut for logarithm?
- existence: What can block continuation?

## Replies

To the first objection: formulas become useful only after the object and invariant are explicit. To the second: domain hypotheses are part of the mathematical claim, not a proofreading step.
