---
title: Complex Analysis Synthesis
status: tested
sources:
  - complex-analysis-repo-derived §12
kg_deps:
  thm:complex-analysis-complex-analysis-synthesis-test:
    - def:complex-analysis-complex-analysis-synthesis
    - def:complex-analysis-domain-singularity-inventory
    - def:complex-analysis-local-global-split
    - def:complex-analysis-method-selection
    - def:complex-analysis-verification-ledger
exports:
  - def:complex-analysis-complex-analysis-synthesis
  - def:complex-analysis-domain-singularity-inventory
  - def:complex-analysis-local-global-split
  - def:complex-analysis-method-selection
  - def:complex-analysis-verification-ledger
  - thm:complex-analysis-complex-analysis-synthesis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner choose between algebra, Cauchy theory, series, residues, conformal maps, harmonic methods, and continuation?

## Objections

One objection says that a final chapter can be a checklist. Another says that once residues are known, most complex-analysis problems reduce to the same contour move.

## On The Contrary

Complex analysis is powerful because local rigidity, global topology, singular data, boundary geometry, and continuation answer different questions.

## Main Answer

This chapter's load-bearing content is method triage, domain-singularity inventories, local-global separation, theorem selection, verification ledgers, and cumulative worked problems. The working rule is to name the object, domain, singularities, boundary data, and requested output before choosing the theorem.

> [!def] Complex-analysis method map {#def:complex-analysis-complex-analysis-synthesis}
> A method map records the object, domain, hypotheses, singularities, boundary data, and target output before choosing a theorem or computation.

> [!def] Domain-singularity inventory {#def:complex-analysis-domain-singularity-inventory}
> A domain-singularity inventory lists where the function is holomorphic, where it fails, which failures lie inside or on relevant contours, and whether the failures are removable, poles, essential singularities, or branch obstructions.

> [!def] Local-global split {#def:complex-analysis-local-global-split}
> The local-global split separates behavior near one point from behavior forced across a connected domain, contour, boundary-value problem, or continuation path.

> [!def] Method selection {#def:complex-analysis-method-selection}
> Method selection chooses algebra, CR equations, power series, Cauchy theory, residues, conformal maps, harmonic methods, or continuation according to hypotheses and requested output.

> [!def] Verification ledger {#def:complex-analysis-verification-ledger}
> A verification ledger records hypotheses checked, theorem used, excluded singularities, orientation, branch choice, and final consistency test.

Use this selection ladder.

1. Holomorphicity question: use the derivative definition, CR equations with regularity, or closure rules.
2. Local expansion question: use Taylor series if the point is ordinary, Laurent series if the point is isolated singular, and record the annulus.
3. Boundary-to-interior question: use Cauchy's formula, derivative formulas, maximum modulus, or harmonic mean-value/Poisson tools.
4. Closed contour integral: use a primitive or Cauchy's theorem when the integrand is holomorphic inside; use residues when isolated singularities remain inside.
5. Zero and pole count: use the argument principle or Rouche after checking the contour has no zeros or poles.
6. Geometric domain problem: use Mobius maps, standard conformal maps, or a harmonic-function route and verify boundary correspondence.
7. Extension or branch problem: use identity theorem, continuation chains, monodromy, or Riemann-surface language.

The same expression can trigger different lanes depending on the question. `1/(z^2+1)` asks for quotient-domain reasoning in a holomorphicity problem, residue computation in an integral, and pole inventory in a meromorphic-function problem. The method is selected by the requested output, not by the formula alone.

### Worked Example

> [!example] Residue synthesis integral {#ex:complex-analysis-synthesis-worked-check}
> **Problem.** Evaluate `int_{|z|=2} e^z/(z^2+1) dz`, with positive orientation.
> **Setup.** The integrand is meromorphic. Its denominator factors as `(z-i)(z+i)`, and both simple poles lie inside `|z|=2`.
> **Steps.**
> 1. Build the inventory: holomorphic numerator, simple poles at `i` and `-i`, no pole on the contour.
> 2. Compute `Res(e^z/(z^2+1), i)=e^i/(2i)`.
> 3. Compute `Res(e^z/(z^2+1), -i)=e^{-i}/(-2i)`.
> 4. Sum: `e^i/(2i)-e^{-i}/(2i)=(e^i-e^{-i})/(2i)=sin(1)`.
> 5. Multiply by `2 pi i`.
> **Answer.** The integral is `2 pi i sin(1)`.
> **Check.** The answer is purely imaginary, consistent with residue sum `sin(1)` being real and orientation positive.

> [!example] Cauchy versus residue selection {#ex:complex-analysis-synthesis-cauchy-selection}
> **Problem.** Evaluate `int_{|z|=3} cos z/(z-i)^2 dz`.
> **Setup.** This is not a simple-pole residue problem first; it is Cauchy's derivative formula with `f(z)=cos z` and `a=i`.
> **Steps.**
> 1. Match the denominator to `(z-a)^(n+1)` with `n=1`.
> 2. Check that `cos z` is entire and `i` lies inside the contour.
> 3. Use `int_C f(z)/(z-a)^2 dz=2 pi i f'(a)`.
> 4. Compute `f'(z)=-sin z`, so `f'(i)=-sin i`.
> 5. Use `sin i=i sinh 1`.
> **Answer.** The integral is `2 pi sinh(1)`.
> **Check.** The result is real because `2 pi i (-i sinh 1)=2 pi sinh 1`.

> [!example] Conformal harmonic synthesis {#ex:complex-analysis-synthesis-harmonic-map}
> **Problem.** Solve a disk boundary problem by identifying a natural harmonic method: boundary values on `|z|=1` are `u(e^{it})=cos(2t)`.
> **Setup.** The boundary data is one Fourier mode. In the disk, real parts of holomorphic powers are harmonic.
> **Steps.**
> 1. Recognize `cos(2t)=Re(e^{2it})`.
> 2. Use the holomorphic function `z^2`.
> 3. Take `u(r e^{it})=Re(r^2 e^{2it})=r^2 cos(2t)`.
> 4. Check harmonicity from `u=Re(z^2)`.
> 5. Check boundary values at `r=1`.
> **Answer.** The harmonic extension is `u(r e^{it})=r^2 cos(2t)`.
> **Check.** This matches the Poisson-kernel answer for a single Fourier mode without doing the full integral.

> [!example] Continuation synthesis branch check {#ex:complex-analysis-synthesis-continuation-branch}
> **Problem.** Can a single branch of `log z` be used on the annulus `1<|z|<3`?
> **Setup.** The annulus avoids `0`, but it still contains loops winding around `0`.
> **Steps.**
> 1. Note that local logarithms exist near every point of the annulus.
> 2. Continue a branch once around a circle in the annulus.
> 3. The value changes by `2 pi i`.
> 4. A single-valued holomorphic branch would have to return to the same value.
> **Answer.** No global single-valued logarithm exists on the full annulus.
> **Check.** Cutting the annulus along one radial segment would remove the loop obstruction.

### Chapter Test

> [!thm] Complex Analysis Synthesis Test {#thm:complex-analysis-complex-analysis-synthesis-test}
> A synthesis solution is complete when it inventories the domain and singularities, separates local from global demands, chooses a theorem whose hypotheses are verified, performs the computation, and checks the result against orientation, branch, boundary, or limiting behavior.
> > [!proof]
> > The inventory prevents illegal theorem use. The local-global split determines whether a derivative, series, contour, boundary, counting, mapping, or continuation method is relevant. The verification ledger catches the usual failures: ignored singularities, wrong orientation, missing branch choice, boundary zeros, and theorem hypotheses that are not actually present.

## Common Failure Mode

Choosing a familiar theorem before checking hypotheses leads to elegant wrong answers. A residue computation cannot replace Cauchy's theorem, a conformal map cannot ignore critical points, and a continuation argument cannot ignore monodromy.

## Practice Directions

- triage: Which method tests holomorphicity from partial derivatives, and what regularity must be checked?
- cauchy: Evaluate `int_{|z|=2} z^3/(z-1) dz`.
- residues: Evaluate `int_{|z|=3} 1/(z^2-1) dz`.
- counting: Use Rouche to count zeros of `z^5+3z+1` in `|z|<2`.
- mapping: Find a Mobius map sending the unit disk to the right half-plane.
- continuation: Explain why a local square root of `z` cannot be made single-valued on `C` minus `{0}`.

## Replies

To the first objection: a checklist is useful only when it leads to worked decisions. To the second: residues are one lane; the subject also has Cauchy rigidity, conformal geometry, harmonic boundary control, zero-counting, and continuation.
