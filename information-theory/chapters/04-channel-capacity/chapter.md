---
title: Channel Capacity
status: tested
sources:
  - information-theory-repo-derived §4
kg_deps:
  def:information-theory-channel-capacity: []
  thm:information-theory-channel-capacity-test:
    - def:information-theory-channel-capacity
exports:
  - def:information-theory-channel-capacity
  - thm:information-theory-channel-capacity-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use channel capacity without treating it as a memorized
formula list?

## Objections

One objection says that the chapter is mainly procedural, so definitions and
checks slow down the work. Another says that examples alone are enough because
the notation reveals the method. A third says that edge cases can be handled
after the main calculation.

## On The Contrary

The method is reliable only when the object, hypotheses, construction, and
verification test are all visible.

## Main Answer

> [!def] Information Theory Channel Capacity {#def:information-theory-channel-capacity}
> In this chapter, information theory channel capacity means the structured object or method used to handle Capacity as supremum achievable reliable rate, \(C=\max_{p(x)} I(X, Y)\) for DMCs, BSC/BEC capacity.

> [!thm] Information Theory Channel Capacity Test {#thm:information-theory-channel-capacity-test}
> A solution for channel capacity is complete when it states the object, verifies the required hypotheses, performs the construction, and checks the result against the original problem.
> [!proof]
> The object determines which operations are legal. The hypotheses make those operations applicable. The construction gives a candidate answer, and the final check confirms that the candidate satisfies the defining condition rather than a similar-looking task.

The load-bearing ideas are:

- Capacity as supremum achievable reliable rate
- \(C=\max_{p(x)} I(X
- Y)\) for DMCs
- BSC/BEC capacity
- symmetric channels
- AWGN capacity
- achievability/converse posture
- reliability

The learner should first identify the object under discussion. Then the
learner should choose a representation, carry out the allowed construction,
and preserve the invariant named by the chapter. The acceptance criterion is
not that the calculation resembles an example; it is that the result satisfies
the original definition, equation, region, model, or theorem hypothesis.

The recommended specification for this chapter is: Capacity as supremum achievable reliable rate, \(C=\max_{p(x)} I(X;Y)\) for DMCs, BSC/BEC capacity, symmetric channels, AWGN capacity, achievability/converse posture, reliability and cost constraints..
The material standard is: Defines capacity with channel assumptions and rate/error limit; derives or clearly motivates \(C_{\text{BSC}}=1-H_2(p)\), \(C_{\text{BEC}}=1-\epsilon\), and \(C_{\text{AWGN}}=\frac12\log(1+\mathrm{SNR})\) with stated units; aligns with Shannon, MacKay Ch 10-11, and Kramer Ch 3; includes capacity computations and exercises varying input distributions; depends on Ch 3 channel models and Ch 5 mutual information, or explicitly previews the needed mutual-information formula..

> [!example] Routine construction {#ex:04-channel-capacity-routine}
> **Problem.** Build a small example involving Capacity as supremum achievable reliable rate.
>
> **Setup.** Name the object, the allowed operation, and the condition to be
> checked.
>
> **Steps.**
>
> 1. Write the relevant definition in the notation of the problem.
> 2. Perform the computation or construction in that notation.
> 3. Compare the result with the original condition.
>
> **Answer.** The result is accepted only after the defining condition is
> verified.
>
> **Check.** The check uses the chapter criterion rather than pattern matching.

> [!example] Diagnostic check {#ex:04-channel-capacity-diagnostic}
> **Problem.** Explain how a solution can fail when handling \(C=\max_{p(x)} I(X.
>
> **Setup.** Track the hypothesis or invariant before computing.
>
> **Steps.**
>
> 1. Identify the tempting but invalid shortcut.
> 2. State which hypothesis, dimension, domain, or compatibility condition it
> ignores.
> 3. Repair the solution by returning to the definition.
>
> **Answer.** The repaired solution records the missing condition before using
> the method.
>
> **Check.** A near-miss is rejected for a stated mathematical reason.

## Working Method

1. Classify the object and the requested output.
2. List the hypotheses or compatibility conditions.
3. Choose the representation that makes the structure visible.
4. Carry out the construction without changing the object.
5. Verify the result by direct substitution, boundary check, dimension count,
   universal property, or theorem hypothesis.

## Common Failure Mode

The common failure is choosing a technique from the chapter title before
checking whether the object satisfies the hypotheses. The repair is to write a
one-sentence object-hypothesis-test summary before any calculation.

## Replies

To the first objection: procedures are included, but definitions tell when
they apply. To the second: examples help only after the object is stable. To
the third: edge cases are part of the method because they identify when the
theorem or construction is not available.
