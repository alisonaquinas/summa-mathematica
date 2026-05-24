---
title: Riemann Integration
status: tested
sources:
  - real-analysis-repo-derived section 6
  - Lebl I 5; Trench 3; Knapp I.4.
kg_deps:
  def:real-analysis-riemann-integration: []
  def:real-analysis-riemann-integration-working-vocabulary:
    - def:real-analysis-riemann-integration
  thm:real-analysis-riemann-integration-test:
    - def:real-analysis-riemann-integration
  lemma:real-analysis-riemann-integration-boundary-example:
    - def:real-analysis-riemann-integration
exports:
  - def:real-analysis-riemann-integration
  - thm:real-analysis-riemann-integration-test
  - def:real-analysis-riemann-integration-working-vocabulary
  - lemma:real-analysis-riemann-integration-boundary-example
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use riemann integration as real-analysis machinery rather than as a list of topic names?

## Objections

One objection says examples can carry the subject without exact hypotheses. A second says theorem names are enough. A third says edge cases can wait until after the main computation.

## On The Contrary

Real analysis is controlled by definitions, hypotheses, proof mechanisms, and counterexamples. The method is not reliable until those parts are explicit.

## Main Answer

> [!def] Darboux sums and Riemann integrability {#def:real-analysis-riemann-integration}
> For bounded f on [a,b] and partition P, L(f,P) sums subinterval infima times widths and U(f,P) sums subinterval suprema times widths. f is Riemann integrable when the supremum of lower sums equals the infimum of upper sums.

> [!def] Working Vocabulary {#def:real-analysis-riemann-integration-working-vocabulary}
> The chapter uses these terms as operational tests:
> - partitions
> - upper and lower sums
> - Darboux criterion
> - integrability examples

> [!thm] Darboux integrability test {#thm:real-analysis-riemann-integration-test}
> A bounded f on [a,b] is Riemann integrable iff for every epsilon>0 some partition P has U(f,P)-L(f,P)<epsilon.
> [!proof]
> Refinement raises lower sums and lowers upper sums. Arbitrarily small gaps force the upper and lower Darboux integrals to agree, and agreement lets us choose partitions with small gaps.

The load-bearing ideas are:

- partitions
- upper and lower sums
- Darboux criterion
- integrability examples
- FTC hypotheses
- improper integral boundary

Source alignment: Lebl I 5; Trench 3; Knapp I.4. The first-wave chapters follow the undergraduate real-analysis spine; measure, Lebesgue integration, convergence theorems, and L^p spaces use the Knapp-indexed advanced roadmap recorded in the repository source notes.

> [!example] Worked Example {#ex:06-riemann-integration-routine}
> **Problem.** Show f(x)=x is integrable on [0,1].
>
> **Solution.** Using n equal subintervals, upper sum=(n+1)/(2n), lower sum=(n-1)/(2n), and the gap is 1/n. Hence the integral exists and equals 1/2.
>
> **Check.** The answer verifies the definition or theorem hypotheses directly.

> [!example] Diagnostic Example {#ex:06-riemann-integration-diagnostic}
> **Problem.** Diagnose a tempting failure mode for this topic.
>
> **Solution.** The Dirichlet function 1_Q is not Riemann integrable because every interval has infimum 0 and supremum 1.
>
> **Check.** The diagnosis names the missing definition, hypothesis, or convergence mode.

> [!lemma] Boundary Example {#lemma:real-analysis-riemann-integration-boundary-example}
> A step function with one jump is Riemann integrable; discontinuity alone is not the issue.

## Working Method

1. State the object and the exact definition being used.
2. List the hypotheses before invoking a theorem.
3. Convert the goal into estimates, set containments, or measurable preimages.
4. Use a worked example only after checking the same hypotheses.
5. Test the result against a counterexample where one hypothesis fails.

## Exercise Set

1. **routine.** Define U(f,P) and L(f,P).
   **Solution.** Use suprema and infima on each partition subinterval, multiplied by subinterval widths and summed.
2. **conceptual.** Why require boundedness?
   **Solution.** Ordinary Darboux sums require finite suprema and infima; unbounded behavior belongs to improper integration.
3. **derivation.** Prove constant c is integrable on [a,b].
   **Solution.** Every upper and lower sum equals c(b-a).
4. **synthesis.** Why does continuity on [a,b] imply Riemann integrability?
   **Solution.** Compactness gives uniform continuity, which makes oscillation on fine partition intervals uniformly small.
5. **error-diagnosis.** Why are finite upper/lower sums not enough?
   **Solution.** For 1_Q the sums are finite but never approach each other.

## Replies

To the first objection: examples teach only when definitions explain why the steps are legal. To the second: theorem names without hypotheses are ambiguous. To the third: edge cases are part of the method because they identify when a theorem is unavailable.
