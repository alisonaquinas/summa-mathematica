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

How can a holomorphic function defined locally be forced, or fail, to extend across a larger connected region?

## Objections

One objection says that analytic continuation is just formula recognition. Another says that branches and Riemann surfaces are advanced decoration rather than part of the logic.

## On The Contrary

Analytic continuation is controlled by overlap agreement, topology, and singular obstructions. A formula is only one way to name a germ.

## Main Answer

This chapter's load-bearing content is identity theorem, germs and continuation chains, uniqueness versus existence, branch cuts, monodromy, Runge approximation, Mittag-Leffler principal parts, Weierstrass products, and Riemann-surface bookkeeping. The working rule is to propagate equality across overlaps, then separately check whether the requested continuation exists and is single-valued.

> [!def] Analytic continuation {#def:complex-analysis-analytic-continuation}
> Analytic continuation extends a holomorphic function from one domain to a larger connected setting by choosing holomorphic representatives that agree on nonempty overlaps.

> [!def] Identity theorem {#def:complex-analysis-identity-theorem}
> If two holomorphic functions on a connected domain agree on a subset with a limit point in the domain, then they agree everywhere on that domain.

> [!def] Continuation chain {#def:complex-analysis-continuation-chain}
> A continuation chain is a sequence of overlapping disks or domains carrying compatible holomorphic representatives of the same local germ.

> [!def] Branch cut {#def:complex-analysis-branch-cut}
> A branch cut removes enough of the plane to make a multivalued expression, such as logarithm or a root, single-valued and holomorphic on the remaining domain.

> [!def] Monodromy warning {#def:complex-analysis-monodromy-warning}
> Continuing around a loop may return a different branch unless the continuation is path-independent on the domain.

The identity theorem gives uniqueness. If two continuations ever agree on an overlap with an interior limit point, connectedness forces them to agree wherever both are defined. This is why a Taylor series germ, once continued successfully along a chain, cannot be changed later without breaking earlier overlap agreement.

Existence is a different question. A local formula may hit a pole, an essential singularity, a natural boundary, or a branch point. The geometric obstruction is often not visible from one disk. The logarithm is the standard warning: local branches exist away from `0`, but one turn around `0` changes the argument by `2 pi`, so no single-valued holomorphic logarithm exists on `C` minus `{0}`.

The source-aligned theorem ladder is:

1. Identity theorem: agreement with an accumulating set inside the domain forces equality.
2. Germ continuation: compatible local representatives glue along overlapping disks.
3. Monodromy theorem: on a simply connected domain, if continuation is possible along every path and local continuations agree under small homotopies, the result is single-valued.
4. Runge viewpoint: holomorphic functions on suitable compact sets can be approximated by rational or polynomial functions with allowed poles outside the set.
5. Mittag-Leffler viewpoint: prescribed principal parts can often be assembled into a meromorphic function after subtracting convergence-correcting holomorphic terms.
6. Weierstrass product viewpoint: prescribed zero sets without interior accumulation can often be built into entire functions using convergence factors.
7. Riemann-surface viewpoint: when a multivalued expression is natural, move to a surface where each branch becomes an ordinary local chart of one holomorphic object.

These statements have different jobs. Identity and monodromy decide uniqueness and single-valuedness. Runge, Mittag-Leffler, and Weierstrass are construction and approximation tools. Riemann surfaces are the correct language when the function is not honestly single-valued on the original plane domain.

### Worked Example

> [!example] Analytic continuation from zeros {#ex:analytic-continuation-worked-check}
> **Problem.** Let `D` be a connected domain containing `0`. If `f` is holomorphic on `D` and `f(1/n)=0` for all large `n`, prove that `f` is identically zero on `D`.
> **Setup.** The zero function is holomorphic on `D`, and the zeros `1/n` accumulate at `0`, which lies inside `D`.
> **Steps.**
> 1. Compare `f` with the zero function on the set `{1/n}`.
> 2. Check that the accumulating point `0` belongs to the same connected domain.
> 3. Apply the identity theorem to `f-0`.
> 4. Conclude that `f=0` on all of `D`, not only near `0`.
> **Answer.** The function is identically zero on `D`.
> **Check.** If `0` were only a boundary point, the argument would fail; the limit point must be inside the domain.

> [!example] Monodromy obstruction for logarithm {#ex:analytic-continuation-log-monodromy}
> **Problem.** Explain why a holomorphic `L` on `C` minus `{0}` with `exp(L(z))=z` cannot exist.
> **Setup.** Locally `L=log r+i theta`, but the argument `theta` changes by `2 pi` after one counterclockwise loop around `0`.
> **Steps.**
> 1. Continue a local logarithm along the unit circle.
> 2. Track the value after one full turn: `theta` becomes `theta+2 pi`.
> 3. The continued value is `L(z)+2 pi i`, not the starting value.
> 4. A single-valued holomorphic function cannot return two different values at the same point.
> **Answer.** The punctured plane has nontrivial loop behavior around `0`, so no global single-valued logarithm exists there.
> **Check.** On the slit plane `C` minus `(-infty,0]`, the obstruction is removed and a principal branch exists.

> [!example] Runge style approximation choice {#ex:analytic-continuation-runge-choice}
> **Problem.** A function is holomorphic near a compact set `K` whose complement is connected. Which approximation family should be tried first?
> **Setup.** The complement has no separated hole requiring an allowed pole.
> **Steps.**
> 1. Check that the target function is holomorphic on a neighborhood of `K`.
> 2. Inspect the complement of `K` for holes.
> 3. With connected complement, choose polynomial approximation.
> 4. If holes were present, allow rational functions with poles placed outside `K` in the relevant complement components.
> **Answer.** Try polynomial approximation first.
> **Check.** This is an approximation theorem choice, not a claim that the Taylor series at one point reaches all of `K`.

### Chapter Test

> [!thm] Analytic Continuation Test {#thm:complex-analysis-analytic-continuation-test}
> A solution using analytic continuation is complete when it identifies the initial germ or domain, proves uniqueness by overlap or identity logic, checks existence along the intended paths, and records any branch, singularity, or topology obstruction.
> > [!proof]
> > The initial germ determines what is being continued. Overlap agreement and the identity theorem give uniqueness. Existence requires a path-by-path or construction argument, and monodromy decides whether path continuation is single-valued. Branch points, singularities, and holes are exactly the places where a formal continuation can stop or change branch.

## Common Failure Mode

Using the identity theorem when the accumulating point is only on the boundary proves nothing. Treating a local branch as global without checking loops is the same kind of error.

## Practice Directions

- identity: If `f(1/n)=g(1/n)` and both functions are holomorphic near `0`, prove equality on the connected component.
- overlap: Explain why two continuation chains that meet on a disk cannot disagree afterward.
- branch: Construct a branch of `sqrt z` on `C` minus `(-infty,0]` and state why it cannot be global on `C` minus `{0}`.
- monodromy: State the extra topological condition that turns pathwise continuation into a single-valued function.
- Runge: Decide whether polynomial or rational approximation is natural for a compact annulus.
- Mittag-Leffler: Describe the data needed to prescribe simple poles and residues of a meromorphic function.

## Replies

To the first objection: formulas are useful only after the germ, domain, and overlap invariant are explicit. To the second: branches and surfaces are not decoration; they are how the subject records failure of single-valued continuation on the original domain.
