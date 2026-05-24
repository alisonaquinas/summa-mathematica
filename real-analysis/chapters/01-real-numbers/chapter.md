---
title: Real Numbers
status: tested
sources:
  - real-analysis-repo-derived section 1
  - Lebl I 1.1-1.4; Trench 1.1; Knapp I review.
kg_deps:
  def:real-analysis-real-numbers: []
  def:real-analysis-real-numbers-working-vocabulary:
    - def:real-analysis-real-numbers
  thm:real-analysis-real-numbers-test:
    - def:real-analysis-real-numbers
  lemma:real-analysis-real-numbers-boundary-example:
    - def:real-analysis-real-numbers
exports:
  - def:real-analysis-real-numbers
  - thm:real-analysis-real-numbers-test
  - def:real-analysis-real-numbers-working-vocabulary
  - lemma:real-analysis-real-numbers-boundary-example
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use real numbers as real-analysis machinery rather than as a list of topic names?

## Objections

One objection says examples can carry the subject without exact hypotheses. A second says theorem names are enough. A third says edge cases can wait until after the main computation.

## On The Contrary

Real analysis is controlled by definitions, hypotheses, proof mechanisms, and counterexamples. The method is not reliable until those parts are explicit.

## Main Answer

> [!def] Complete ordered field and least upper bound {#def:real-analysis-real-numbers}
> The real numbers form a complete ordered field. The field and order laws govern algebra and inequalities, and completeness says that every nonempty subset of R that is bounded above has a least upper bound. A number s is sup A when it is an upper bound for A and no smaller number is an upper bound.

> [!def] Working Vocabulary {#def:real-analysis-real-numbers-working-vocabulary}
> The chapter uses these terms as operational tests:
> - ordered field operations
> - least upper bound
> - infimum
> - Archimedean property

> [!thm] Supremum completeness test {#thm:real-analysis-real-numbers-test}
> For a nonempty bounded-above set A, s=sup A iff s is an upper bound and for every epsilon>0 there is a in A with s-epsilon<a<=s.
> [!proof]
> Leastness gives the epsilon condition because otherwise s-epsilon would still be an upper bound. Conversely, the epsilon condition prevents any t<s from being an upper bound.

The load-bearing ideas are:

- ordered field operations
- least upper bound
- infimum
- Archimedean property
- density of Q
- absolute value intervals

Source alignment: Lebl I 1.1-1.4; Trench 1.1; Knapp I review. The first-wave chapters follow the undergraduate real-analysis spine; measure, Lebesgue integration, convergence theorems, and L^p spaces use the Knapp-indexed advanced roadmap recorded in the repository source notes.

> [!example] Worked Example {#ex:01-real-numbers-routine}
> **Problem.** Find sup and inf of A={x in R: x^2<2 and x>0}.
>
> **Solution.** A is nonempty and bounded. Completeness gives s=sup A. If s^2<2, a small increase keeps the square below 2; if s^2>2, a small decrease is still an upper bound. Hence s^2=2 and s>0, so sup A=sqrt(2). Since positive elements approach 0, inf A=0.
>
> **Check.** The answer verifies the definition or theorem hypotheses directly.

> [!example] Diagnostic Example {#ex:01-real-numbers-diagnostic}
> **Problem.** Diagnose a tempting failure mode for this topic.
>
> **Solution.** The false proof '1.414 is the largest element' fails because decimal evidence is not an upper-bound proof and A has no largest element.
>
> **Check.** The diagnosis names the missing definition, hypothesis, or convergence mode.

> [!lemma] Boundary Example {#lemma:real-analysis-real-numbers-boundary-example}
> Q is an ordered field but not complete: {q in Q: q^2<2, q>0} has no rational supremum.

## Working Method

1. State the object and the exact definition being used.
2. List the hypotheses before invoking a theorem.
3. Convert the goal into estimates, set containments, or measurable preimages.
4. Use a worked example only after checking the same hypotheses.
5. Test the result against a counterexample where one hypothesis fails.

## Exercise Set

1. **routine.** Prove sup(0,1)=1 and inf(0,1)=0.
   **Solution.** 1 bounds (0,1) above, and any u<1 is beaten by a point of (0,1), for instance (u+1)/2 when u>0. Similarly 0 bounds below and any l>0 is beaten below by l/2.
2. **conceptual.** Explain why no positive real is smaller than every 1/n.
   **Solution.** If x>0 and x<1/n for all n, then n<1/x for all n, contradicting the Archimedean property.
3. **derivation.** Prove density of rationals between a<b.
   **Solution.** Choose n with n(b-a)>1. Pick an integer m with na<m<nb. Then a<m/n<b.
4. **synthesis.** Convert |x-c|<r into an interval statement.
   **Solution.** It is equivalent to -r<x-c<r, hence c-r<x<c+r.
5. **error-diagnosis.** Why does a bounded set need not have a maximum?
   **Solution.** Completeness gives a supremum, not membership. (0,1) has supremum 1 but no maximum.

## Replies

To the first objection: examples teach only when definitions explain why the steps are legal. To the second: theorem names without hypotheses are ambiguous. To the third: edge cases are part of the method because they identify when a theorem is unavailable.
