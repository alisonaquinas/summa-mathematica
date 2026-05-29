# Source Map

- Clean-room source: `algebra-foundations-repo-derived` section 10.
- Source-note evidence consulted in the parent repository: repo-derived algebra coverage for exponential functions, growth and decay, compound interest, half-life and doubling time, transformations, horizontal asymptotes, and modeling checks. No external prose was copied or paraphrased into the chapter.

## Load-Bearing Coverage

| Chapter claim | Local anchor | Source role |
|---|---|---|
| Exponential models use constant multiplicative change over equal input intervals. | `def:algebra-foundations-exponential-models`; `def:exponential-function` | Required audit repair: model type before formula choice. |
| Growth and decay are determined by the base or continuous rate. | `def:exponential-growth-and-decay`; `ex:continuous-decay-interpretation` | Required audit repair: bases, rates, units, and interpretation. |
| A discrete exponential model can be derived from two positive data points. | `def:discrete-exponential-model`; `thm:two-point-exponential-parameter-test`; `ex:build-discrete-growth-model` | Required audit repair: parameter derivation from data and verification. |
| Continuous exponential models use \(A_0e^{kt}\) with a signed rate constant. | `def:continuous-exponential-model`; `ex:continuous-decay-interpretation` | Required audit repair: discrete versus continuous models. |
| Compound interest uses compounding periods, while continuous compounding uses \(Pe^{rt}\). | `def:compound-interest-model`; `ex:compound-interest-comparison` | Required audit repair: compound interest and unit handling. |
| Doubling time and half-life are time intervals, not additive amounts. | `def:doubling-time-and-half-life`; `ex:half-life-prediction` | Required audit repair: half-life and doubling-time modeling. |
| Transformed exponential functions have shifted horizontal asymptotes. | `def:exponential-transformation`; `ex:transformed-exponential-features` | Required audit repair: transformations and horizontal asymptotes. |
| Fitted exponential models require residual checks and approximate-use warnings. | `def:exponential-data-fitting`; `ex:exponential-fit-residuals`; `exr:exponential-models-fit-residuals` | 2026-05-28 audit repair: OpenStax 6.8 data-fitting/noisy-data lane. |
| Model use requires reproduction of given data and prediction-limit warnings. | `thm:exponential-model-verification-test`; `thm:algebra-foundations-exponential-models-test`; `ex:diagnose-non-exponential-data` | Required audit repair: verification and prediction limits. |

## Originality Notes

- Examples use constructed cell-culture, interest, half-life, graph-feature, and data-diagnosis scenarios.
- The presentation is organized by model type, parameter derivation, verification, and limitations rather than by copying a source sequence.
- No source examples, tables, or exercise prompts are copied.
