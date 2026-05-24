# Source Map

## Clean-Room Drafting Source

- `calculus-sequence-repo-derived`
  - Role: conceptual spine and repository-owned teaching intent.
  - Rights class: repo-derived.
  - Bibliography metadata: see `summa-mathematica/calculus-sequence/bibliography.yaml`.
  - Chapter use: continuity as the bridge from limits to derivative and
    integral hypotheses; emphasis on value-limit agreement, endpoint behavior,
    discontinuity diagnosis, and theorem hypotheses.

## Boundary Source Checked

- OpenStax, *Calculus Volume 1*, section 2.4, "Continuity".
  - URL: <https://openstax.org/books/calculus-volume-1/pages/2-4-continuity>
  - Access date: 2026-05-23.
  - License checked: CC BY-NC-SA 4.0 for the OpenStax Calculus series; used
    here only as a restricted boundary check, not as a drafting source.
  - Boundary facts checked: standard learning objectives include three
    conditions for continuity at a point, types of discontinuities, continuity
    on intervals, composite continuity, and the Intermediate Value Theorem.
  - Drafting constraint: no external prose, examples, exercise wording, or
    figure descriptions were copied into this chapter.

## Fact Inventory

| Topic | Chapter anchor | Source role |
|---|---|---|
| Three-part continuity at a point | `def:calculus-sequence-continuity` | repo-derived synthesis checked against boundary source |
| Procedural point test | `thm:calculus-sequence-continuity-test` | repo-derived synthesis |
| One-sided endpoint continuity | `def:calculus-sequence-one-sided-continuity` | repo-derived synthesis checked against boundary source |
| Continuity on open, closed, and half-open intervals | `def:calculus-sequence-continuity-on-interval` | repo-derived synthesis |
| Algebraic and composite continuity laws | `thm:calculus-sequence-continuity-laws` | repo-derived synthesis checked against boundary source |
| Removable discontinuity | `def:calculus-sequence-removable-discontinuity` | repo-derived synthesis |
| Jump discontinuity | `def:calculus-sequence-jump-discontinuity` | repo-derived synthesis |
| Infinite discontinuity | `def:calculus-sequence-infinite-discontinuity` | repo-derived synthesis |
| Intermediate Value Theorem and counterexamples | `thm:calculus-sequence-intermediate-value-theorem` | repo-derived synthesis checked against boundary source |

## Original Examples

- `ex:continuity-fill-hole`: parameter and point-value repair for a removable
  discontinuity.
- `ex:continuity-classify-piecewise`: one-sided limits reveal a removable
  discontinuity despite a piecewise definition.
- `ex:continuity-infinite-discontinuity`: unbounded nearby behavior prevents
  continuity.
- `ex:continuity-ivt-root`: IVT existence proof without numerical root solving.
