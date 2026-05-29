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

### Working With Continuation Data

A continuation problem should separate four records.

1. **Initial germ.** State the starting disk and local function, for example the branch of `sqrt z` near `1`.
2. **Allowed paths.** Identify the larger domain and which singular or branch points have been removed.
3. **Overlap checks.** Each new disk must agree with the previous representative on a nonempty overlap.
4. **Loop check.** Compare continuations around closed paths. If a loop changes the germ, the original domain cannot support a single-valued continuation.

For `sqrt z`, continuing once around `0` changes sign; for `log z`, it adds `2 pi i`. A Riemann surface records these outcomes by separating sheets so that the continued object becomes single-valued upstairs.

Runge and Mittag-Leffler are not identity-theorem tools. They solve existence problems. Runge asks whether the topology of the complement permits approximation by polynomials or requires rational functions with poles in specified holes. Mittag-Leffler starts with a discrete list of desired principal parts and builds a meromorphic function after adding correction terms that make the local data converge globally.

Weierstrass products are the zero-set analogue. A discrete set with no finite accumulation can be made into the zero set of an entire function, but convergence factors are part of the theorem. The finite product intuition is correct only when there are finitely many zeros.

### Construction Walkthroughs

Continuation chains are built locally, not guessed globally. Start with a disk `D_0` and a representative `f_0`. Choose a nearby overlapping disk `D_1`; on `D_0 cap D_1`, the new representative must agree with `f_0`. For algebraic functions this often means selecting the sign or branch that matches one sample value in the overlap. Repeating this along `D_0,D_1,...,D_n` produces a continued germ at the final disk. The identity theorem is the audit trail: once agreement holds on one nonempty overlap, there is no second compatible value on the same connected overlap. A loop test is then a separate final check. If the chain returns to the starting disk with a different representative, the continuation exists along the path but is not single-valued on the base domain.

Runge problems begin with complement geometry. Suppose `K` is a compact annulus such as `1<=|z|<=2`, and a target function is holomorphic near `K`. The complement has two components: the bounded hole `|z|<1` and the unbounded exterior. Polynomial approximation alone has no pole in the bounded hole, so it cannot model functions whose obstruction is visible around that hole, such as `1/z` on the annulus. Runge's rational version allows poles in chosen complement components. A good construction plan therefore records: target holomorphic neighborhood, compact set, complement components, and allowed pole locations. Connected complement points toward polynomials; holes point toward rational functions with poles placed in those holes.

Mittag-Leffler construction is also a convergence problem, not just a pole list. For finitely many prescribed principal parts, summing them works. For infinitely many poles `a_n`, a raw sum of principal parts can diverge on compact sets far from the poles. The theorem subtracts a holomorphic correction term from each far-away principal part so that the adjusted series converges uniformly on compact subsets away from the pole set. The corrections do not change the required principal part at `a_n`; they only tame the global infinite sum. Weierstrass products use the same discipline for zeros: each factor must approach `1` fast enough on compact sets, or the infinite product will fail to define the intended entire function.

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
> **Problem.** Compare approximation choices for a disk-like compact set and for the annulus `1<=|z|<=2`.
> **Setup.** A disk-like compact set has connected complement. The annulus has a bounded complementary hole containing `0`.
> **Steps.**
> 1. Check that the target function is holomorphic on a neighborhood of the compact set being approximated.
> 2. Inspect complement components. Connected complement gives no natural place for an allowed pole.
> 3. For connected complement, try polynomial approximation first.
> 4. For the annulus, allow rational functions with poles in the hole, for example at `0`, and in exterior components if needed.
> **Answer.** Connected complement points to polynomials; annular geometry points to rational functions with allowed poles in the hole.
> **Check.** This is an approximation theorem choice, not a claim that one Taylor series centered at a point reaches every part of `K`.

> [!example] Continuation chain for square root {#ex:analytic-continuation-sqrt-chain}
> **Problem.** Track a branch of `sqrt z` from a disk around `1` along a half-turn around the origin.
> **Setup.** Begin with the branch satisfying `sqrt(1)=1`.
> **Steps.**
> 1. Cover the upper semicircle by overlapping disks avoiding `0`.
> 2. On each overlap, choose the branch that agrees with the previous disk.
> 3. At `z=-1` after a half-turn, the continued value is `i`.
> 4. A full turn would continue from `i` to `-1` at the point `z=1`.
> **Answer.** The half-turn is consistent, but a full loop changes the starting value's sign.
> **Check.** The obstruction is loop behavior around the branch point `0`.

> [!example] Mittag-Leffler data ledger {#ex:analytic-continuation-mittag-ledger}
> **Problem.** State clean data for a meromorphic function with simple poles at the positive integers and residue `1/n^2` at `n`.
> **Setup.** The pole set `{1,2,3,...}` has no finite accumulation point.
> **Steps.**
> 1. Record each principal part as `(1/n^2)/(z-n)`.
> 2. Check discreteness in `C`; accumulation only occurs at infinity.
> 3. On a fixed compact disk, only finitely many poles lie nearby; far-away terms still need convergence control.
> 4. Subtract holomorphic Taylor-polynomial corrections from far-away principal parts so the adjusted series converges uniformly on compact sets away from the poles.
> 5. Apply the Mittag-Leffler theorem to build a meromorphic function with exactly those local principal parts.
> **Answer.** The data are valid Mittag-Leffler data on the plane.
> **Check.** The corrections do not alter the principal part at each pole, and adding any entire function preserves the same principal parts.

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
- sheet: Explain how the two sheets of `sqrt z` remove the sign change from one circuit around `0`.
- products: Why does an infinite prescribed zero set require convergence factors?

## Replies

To the first objection: formulas are useful only after the germ, domain, and overlap invariant are explicit. To the second: branches and surfaces are not decoration; they are how the subject records failure of single-valued continuation on the original domain.
