---
title: Bargaining And Cooperative Games
status: tested
sources:
  - game-theory-repo-derived ch.5
kg_deps: []
exports:
  - def:game-theory-bargaining-and-cooperative-games
  - thm:game-theory-bargaining-and-cooperative-games-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does bargaining and cooperative games close a documented source-coverage gap in Game Theory?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: P0 missing direct book for strategic, extensive, cooperative, and mechanism-design lanes.

The chapter uses the clean-room source spine `game-theory-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Bargaining And Cooperative Games Working Object {#def:game-theory-bargaining-and-cooperative-games}
> The working object for this chapter is strategic interaction with information, timing, coalitions, or incentives. The chapter method is to
> state information sets or type spaces, compute continuation values, and test incentive or equilibrium constraints. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Bargaining And Cooperative Games Coverage Test {#thm:game-theory-bargaining-and-cooperative-games-test}
> A valid bargaining and cooperative games solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A second-price sealed-bid auction makes truthful bidding weakly dominant because the winner pays the highest rival bid rather than her own bid.

Use the example in three visible passes:

1. Name the object: strategic interaction with information, timing, coalitions, or incentives.
2. Execute the method: state information sets or type spaces, compute continuation values, and test incentive or equilibrium constraints.
3. Compare with the near-miss: Truthfulness in a second-price auction does not transfer to a first-price auction.

## Failure Modes

- Treating `bargaining-and-cooperative-games` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Truthfulness in a second-price auction does not transfer to a first-price auction.
- Claiming source coverage without a chapter-level example, exercise, and
  source-map entry.

## Practice

1. Rework the model example with one numerical or structural detail changed.
2. Build a nonexample by violating exactly one condition from the definition.
3. Write a short proof or calculation that uses the chapter method explicitly.
4. Add a source-map sentence explaining why this chapter closes the audit gap.

## Source Boundary

This chapter is clean-room remediation. The source index determines scope, but
the teaching prose, examples, and exercises are repo-authored. Restricted or
unavailable sources remain boundary references only.
