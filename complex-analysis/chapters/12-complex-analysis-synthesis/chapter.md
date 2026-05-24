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

How should a learner choose between algebra, series, contour, residue, mapping, and continuation methods?

## Objections

One objection says that complex analysis synthesis can be handled by pattern matching once formulas are visible. Another says that the domain hypotheses can be repaired after the computation is done.

## On The Contrary

The reliable route is to name the complex object, state the domain, and preserve the invariant that makes the method valid.

## Main Answer

This chapter's load-bearing content is method triage, domain-singularity inventories, local-global separation, theorem selection, and verification ledgers. The working rule is to identify the object, domain, singularities, and requested output before selecting the theorem or computation.

> [!def] Complex-analysis method map {#def:complex-analysis-complex-analysis-synthesis}
> A method map records the object, domain, singularities, boundary data, and target output before choosing a theorem or computation.

> [!def] Domain-singularity inventory {#def:complex-analysis-domain-singularity-inventory}
> A domain-singularity inventory lists where the function is holomorphic, where it fails, and which failures lie inside or on relevant contours.

> [!def] Local-global split {#def:complex-analysis-local-global-split}
> The local-global split separates behavior near one point from behavior forced across a connected domain or contour.

> [!def] Method selection {#def:complex-analysis-method-selection}
> Method selection chooses algebra, CR equations, power series, Cauchy theory, residues, conformal maps, harmonic methods, or continuation according to hypotheses.

> [!def] Verification ledger {#def:complex-analysis-verification-ledger}
> A verification ledger records the hypotheses checked, the theorem used, and the final consistency test.

Start with an inventory: object, domain, known hypotheses, singularities, boundary data, and requested output. This prevents method choice from becoming guesswork.

Local questions usually ask for a derivative, CR check, Taylor or Laurent coefficient, pole order, or conformality test. Global questions usually ask for a contour integral, zero count, continuation, or boundary-controlled value.

A final answer needs a verification ledger. A correct-looking computation is unfinished until the theorem hypotheses and final result check have been stated.

### Worked Example

> [!example] Complex Analysis Synthesis worked check {#ex:complex-analysis-synthesis-worked-check}
> **Problem.** Choose a method for `int_{|z|=2} e^z/(z^2+1) dz`.
> > **Setup.** This is a contour integral with isolated simple poles.
> > **Steps.**
> > 1. List the poles `i` and `-i`.
> > 2. Check both are inside the contour.
> > 3. Choose the residue theorem.
> > **Answer.** Use residues and multiply the sum by `2 pi i`.
> > **Check.** The method matches the object and singularity inventory.

### Chapter Test

> [!thm] Complex Analysis Synthesis Test {#thm:complex-analysis-complex-analysis-synthesis-test}
> A solution using complex analysis synthesis is complete when it identifies the object, states the domain and hypotheses, uses the chapter method, and checks the result against the original condition.
> > [!proof]
> > The object and domain determine which definitions apply. The hypotheses license the method: identify the object, domain, singularities, and requested output before selecting the theorem or computation. The final check prevents a calculation that solves a nearby problem but not the stated one.

## Common Failure Mode

Choosing a familiar theorem before checking hypotheses leads to elegant wrong answers.

## Practice Directions

- triage: Which method tests holomorphicity from partial derivatives?
- triage: Which method evaluates `int_C f(z)/(z-a) dz`?
- inventory: What should be listed before residues?
- mapping: When is a conformal map natural?

## Replies

To the first objection: formulas become useful only after the object and invariant are explicit. To the second: domain hypotheses are part of the mathematical claim, not a proofreading step.
