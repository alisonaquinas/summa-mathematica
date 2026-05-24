---
title: Sample Spaces
status: tested
sources:
  - probability-statistics-repo-derived section 1
kg_deps:
  def:probability-statistics-sample-spaces: []
  thm:probability-statistics-sample-spaces-test:
    - def:probability-statistics-sample-spaces
exports:
  - def:probability-statistics-sample-spaces
  - thm:probability-statistics-sample-spaces-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use sample spaces to solve probability and
statistics problems without reducing the topic to a formula label?

## Objections

One objection says that the chapter title already identifies the method.
Another says that numerical examples are secondary to the rule. A third says
that assumptions can be checked after the calculation.

## On The Contrary

Probability and statistics are model-dependent. A calculation teaches only when
the random mechanism, assumptions, computation, and interpretation are visible.

## Main Answer

> [!def] Probability Statistics Sample Spaces {#def:probability-statistics-sample-spaces}
> A sample space is a set Omega of mutually exclusive outcomes detailed enough to answer the question. An event is a subset of Omega. A probability model assigns P(A) to events with P(Omega)=1, P(A)>=0, and additivity for disjoint events.

> [!thm] Probability Statistics Sample Spaces Test {#thm:probability-statistics-sample-spaces-test}
> A sample-space solution is complete when the outcome granularity is explicit, events are written as sets, the probability rule is justified, and the final probability still refers to the original experiment.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

The load-bearing ideas are:

- experiments
- outcomes
- sample spaces
- events
- complements
- unions and intersections
- probability axioms
- equally likely versus modeled probabilities

Probability starts before arithmetic. Rolling two dice can use ordered pairs (i,j), giving 36 equally likely outcomes. Using only the total gives 11 outcomes, but those totals are not equally likely.

Event algebra keeps language exact: A complement means not A, A union B means at least one occurs, and A intersect B means both occur.

The addition rule subtracts the overlap that was counted twice. In a nonuniform model, add assigned probabilities rather than counting labels.

Useful formulas and checks:

- $P(A)=|A|/|Omega| for equally likely finite outcomes$
- $P(A union B)=P(A)+P(B)-P(A intersect B)$
- $P(A complement)=1-P(A)$

A compact teaching table:

| Event | Outcomes for two fair dice | Probability |
| --- | --- | --- |
| A: sum is 7 | (1,6),(2,5),(3,4),(4,3),(5,2),(6,1) | 6/36=1/6 |
| B: first die is 4 | (4,1),...,(4,6) | 6/36=1/6 |
| A intersect B | (4,3) | 1/36 |

> [!example] Routine computation {#ex:01-sample-spaces-routine}
> **Problem.** Two fair dice are rolled. Find the probability that the sum is 7 or the first die is 4.
>
> **Setup.** Use Omega={(i,j): 1<=i<=6, 1<=j<=6}. Let A be sum 7 and B be first die 4.
>
> **Steps.**
>
> 1. There are 36 ordered outcomes.
> 2. |A|=6 and |B|=6.
> 3. A intersect B={(4,3)}, so |A intersect B|=1.
> 4. P(A union B)=(6+6-1)/36.
>
> **Answer.** P(A union B)=11/36.
>
> **Check.** The ordered-pair model avoids treating dice sums as equally likely.
> [!example] Diagnostic check {#ex:01-sample-spaces-diagnostic}
> **Problem.** A box has 3 red, 2 blue, and 1 green ticket. Explain why the color sample space is valid but not equally likely.
>
> **Setup.** The color outcomes are {red, blue, green}, but the physical tickets induce probabilities 3/6, 2/6, and 1/6.
>
> **Steps.**
>
> 1. Use color outcomes because the question asks about color.
> 2. Assign probabilities by counting tickets mapped to each color.
> 3. Compute P(not red)=P(blue)+P(green).
>
> **Answer.** P(not red)=2/6+1/6=1/2.
>
> **Check.** Using 1/3 for each color silently changes the model.

## Working Method

1. Name the experiment and stop when one outcome is complete.
2. Check whether outcomes are equally likely or merely listed.
3. Translate words into event sets before computing.
4. Use complement or addition rules only after events are defined.
5. Report the answer in the language of the original event.

## Common Failure Mode

The common error is choosing a coarse sample space and assigning equal probabilities. Repair it by returning to the physical randomizer or data-generating story.

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.
