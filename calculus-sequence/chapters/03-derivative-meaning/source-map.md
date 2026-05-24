# Source Map

## Clean-Room Drafting Source

- `calculus-sequence-repo-derived`
  - Role: conceptual spine and repository-owned teaching intent.
  - Rights class: repo-derived.
  - Bibliography metadata: see `summa-mathematica/calculus-sequence/bibliography.yaml`.
  - Chapter use: derivative meaning as a limit of secant slopes; derivative at
    a point; derivative as a function; notation; units; differentiability
    versus continuity; local linear change.

## Boundary Sources Checked

- OpenStax, *Calculus Volume 1*, section 3.1, "Defining the Derivative".
  - URL: <https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative>
  - Authors: Gilbert Strang and Edwin "Jed" Herman.
  - Publisher: OpenStax, Houston, Texas.
  - Publication date: 2016-03-30.
  - Access date: 2026-05-24.
  - License checked: Creative Commons Attribution-NonCommercial-ShareAlike
    License for Calculus Volume 1 textbook content; used here only as a
    restricted boundary check, not as a drafting source.
  - Boundary facts checked: tangent slope as a secant-slope limit, difference
    quotient forms, derivative at a point, instantaneous velocity, and
    rate-of-change interpretation.

- OpenStax, *Calculus Volume 1*, section 3.2, "The Derivative as a Function".
  - URL: <https://openstax.org/books/calculus-volume-1/pages/3-2-the-derivative-as-a-function>
  - Authors: Gilbert Strang and Edwin "Jed" Herman.
  - Publisher: OpenStax, Houston, Texas.
  - Publication date: 2016-03-30.
  - Access date: 2026-05-24.
  - License checked: Creative Commons Attribution-NonCommercial-ShareAlike
    License for Calculus Volume 1 textbook content; used here only as a
    restricted boundary check, not as a drafting source.
  - Boundary facts checked: derivative function definition, derivative
    notation, differentiability at a point, differentiability on sets,
    differentiability implies continuity, and common derivative-failure modes.

## Drafting Constraint

External prose, examples, exercise wording, and figure descriptions were not
copied into the chapter. Boundary sources were used only to verify that the
chapter covers standard derivative-definition topics.

## Fact Inventory

| Topic | Chapter anchor | Source role |
|---|---|---|
| Secant slope as average rate | `def:calculus-sequence-secant-slope` | repo-derived synthesis checked against boundary source |
| Tangent slope as secant-slope limit | `def:calculus-sequence-derivative-at-a-point` | repo-derived synthesis checked against boundary source |
| Point derivative by `h` and `x` quotients | `def:calculus-sequence-derivative-at-a-point` | repo-derived synthesis checked against boundary source |
| Derivative as function | `def:calculus-sequence-derivative-function` | repo-derived synthesis checked against boundary source |
| Notation and units | `def:calculus-sequence-derivative-notation` | repo-derived synthesis checked against boundary source |
| Local linear approximation | `thm:calculus-sequence-derivative-meaning-test` | repo-derived synthesis |
| Differentiability at a point | `def:calculus-sequence-differentiability` | repo-derived synthesis checked against boundary source |
| Differentiability implies continuity | `thm:calculus-sequence-differentiability-implies-continuity` | repo-derived synthesis checked against boundary source |
| Continuous but not differentiable corner | `ex:derivative-continuity-not-enough` | original example checked against boundary topic |

## Original Examples

- `ex:derivative-secant-tangent`: secant slopes converge to a tangent slope.
- `ex:derivative-point-units`: point derivative of position with velocity
  units.
- `ex:derivative-function-limit`: derivative function derived from the limit
  definition before rules.
- `ex:derivative-continuity-not-enough`: continuous corner where derivative
  fails.
