---
title: Conditional Probability
status: tested
sources:
  - probability-statistics-repo-derived ch.2
kg_deps:
  def:probability-statistics-conditional-probability: []
  thm:probability-statistics-conditional-probability-test:
    - def:probability-statistics-conditional-probability
exports:
  - def:probability-statistics-conditional-probability
  - thm:probability-statistics-conditional-probability-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use conditional probability to solve probability and
statistics problems without reducing the topic to a formula label?

## Objections

One objection says that the chapter title already identifies the method.
Another says that numerical examples are secondary to the rule. A third says
that assumptions can be checked after the calculation.

## On The Contrary

Probability and statistics are model-dependent. A calculation teaches only when
the random mechanism, assumptions, computation, and interpretation are visible.

## Main Answer

> [!def] Probability Statistics Conditional Probability {#def:probability-statistics-conditional-probability}
> Conditional probability restricts the model to cases where B occurred: for P(B)>0, P(A | B)=P(A intersect B)/P(B). Independence means P(A | B)=P(A), equivalently P(A intersect B)=P(A)P(B).

> [!thm] Probability Statistics Conditional Probability Test {#thm:probability-statistics-conditional-probability-test}
> A conditional-probability solution is complete when it names the conditioning event, computes inside that restricted denominator, and distinguishes P(A | B) from P(B | A).
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

The load-bearing ideas are:

- conditioning
- independence
- law of total probability
- Bayes rule
- base rates

Conditioning changes the denominator. If 40 of 200 students study statistics and 25 of those 40 pass, P(pass | statistics)=25/40, not 25/200.

The law of total probability combines a partition: P(A)=sum_i P(A | B_i)P(B_i). Bayes rule reverses a conditional by dividing one branch by the total probability of the evidence.

Independence is not disjointness. Nonempty disjoint events cannot be independent because observing one makes the other impossible.

Useful formulas and checks:

- $P(A | B)=P(A intersect B)/P(B)$
- $P(A)=sum_i P(A | B_i)P(B_i)$
- $P(B_j | A)=P(A | B_j)P(B_j)/sum_i P(A | B_i)P(B_i)$

A compact teaching table:

| Group | Prior | P(positive | group) | Joint positive |
| --- | --- | --- | --- |
| disease | 0.01 | 0.95 | 0.0095 |
| no disease | 0.99 | 0.05 | 0.0495 |

The same Bayes calculation can be represented as a tree or as a table. In a tree, multiply along branches to make joint probabilities, then add terminal branches that give the evidence. In a table, rows are the partition, columns are evidence and not-evidence, and the posterior is one joint cell divided by the evidence column total.

> [!example] Routine computation {#ex:02-conditional-probability-routine}
> **Problem.** A disease affects 1% of a population. A test has sensitivity 95% and false-positive rate 5%. Find P(disease | positive).
>
> **Setup.** Let D be disease and + be positive. Use the partition D and not D.
>
> **Steps.**
>
> 1. P(+ and D)=0.95*0.01=0.0095.
> 2. P(+ and not D)=0.05*0.99=0.0495.
> 3. P(+)=0.0095+0.0495=0.059.
> 4. Divide the disease-positive branch by all positives.
>
> **Answer.** P(D | +)=0.0095/0.059 approx 0.161.
>
> **Check.** The posterior is far below 95% because false positives are applied to a much larger group.
> [!example] Diagnostic check {#ex:02-conditional-probability-diagnostic}
> **Problem.** A and B satisfy P(A)=0.4, P(B)=0.5, and P(A intersect B)=0.2. Test independence.
>
> **Setup.** Compare P(A intersect B) with P(A)P(B), or compare P(A | B) with P(A).
>
> **Steps.**
>
> 1. P(A)P(B)=0.4*0.5=0.2.
> 2. P(A | B)=0.2/0.5=0.4.
> 3. Both checks agree with independence.
>
> **Answer.** A and B are independent.
>
> **Check.** They are not disjoint because P(A intersect B)=0.2.
> [!example] Tree-to-table Bayes conversion {#ex:02-conditional-probability-tree-table}
> **Problem.** A message is spam with probability 0.2. A filter flags 90% of spam and 10% of nonspam. Build the table and find P(spam | flagged).
>
> **Setup.** Partition by spam status and multiply each prior by the conditional flag rate.
>
> **Steps.**
>
> 1. Spam and flagged: 0.2*0.9=0.18.
> 2. Nonspam and flagged: 0.8*0.1=0.08.
> 3. Total flagged probability is 0.18+0.08=0.26.
> 4. Divide the spam flagged cell by the flagged column total.
>
> **Answer.** P(spam | flagged)=0.18/0.26=9/13.
>
> **Check.** The tree branches and two-way table contain the same joint probabilities.

## Working Method

1. Identify the event after the vertical bar.
2. Build a two-way table or probability tree when base rates appear.
3. Use total probability for the evidence denominator.
4. Test independence with products, not intuition.
5. Interpret the result as a conditional statement.

## Common Failure Mode

The common error is reversing conditionals: high P(positive | disease) does not imply high P(disease | positive).

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.
