---
title: Differential Equations Synthesis
status: tested
sources:
  - differential-equations-repo-derived §12
kg_deps: []
exports:
  - def:differential-equations-differential-equations-synthesis
  - thm:differential-equations-differential-equations-synthesis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use differential equations synthesis in Differential Equations without relying on
memorized patterns?

## Learning Targets

- Identify the mathematical object controlled by differential equations synthesis.
- State the operation or method that is allowed in this chapter.
- Check a proposed answer against the original condition, not against memory.
- Explain one common failure mode and how to avoid it.

## Prerequisites

This chapter assumes the earlier book prerequisites and the preceding chapters
in this volume. The immediate dependency is conceptual: the learner must know
what counts as a valid object before applying a method to it.

## Objections

One objection says that differential equations synthesis is mainly a list of techniques, so a
definition-first treatment slows the learner down. Another objection says that
worked examples are enough because the student can imitate the visible steps.

## On The Contrary

A procedure is reliable only when the object, allowed move, and verification
test are all visible.

## Main Answer

> [!def] Differential Equations Synthesis Anchor {#def:differential-equations-differential-equations-synthesis}
> Differential Equations studies unknown functions constrained by equations involving their derivatives. This chapter places differential equations synthesis
> inside that setting and identifies what can be changed, compared, estimated,
> or proved without changing the claim being made.

The useful habit is to separate four pieces.

| Piece | What to ask in this chapter |
|-------|-----------------------------|
| Object | Which object in the chapter is actually under discussion? |
| Allowed move | How may we turn derivative information into qualitative behavior, explicit formulas, or approximations? |
| Invariant | What stays true while the representation changes? |
| Test | How do we substitute the candidate function and initial or boundary data back into the equation? |

For differential equations synthesis, the learner should first name the object and then choose the
method. This order matters because the same visible symbol can have different
roles in different contexts: it may be data, a variable, a function, a map, a
space, a graph, an operator, or a statement. The method is justified only after
that role is fixed.

### Working Method

1. Restate the task in the vocabulary of Differential Equations.
2. Identify the object and the condition it must satisfy.
3. Apply the chapter method: turn derivative information into qualitative behavior, explicit formulas, or approximations.
4. Record the invariant or hypothesis that makes the move legitimate.
5. Check the result: substitute the candidate function and initial or boundary data back into the equation.

> [!example] Original worked check {#ex:differential-equations-synthesis-check}
> **Problem.** Use differential equations synthesis in a small constructed case.
> **Setup.** For y' = 3y with y(0)=2, y = 2e^(3t) satisfies both the rate law and the initial value.
> **Steps.**
> 1. Name the object.
> 2. State the allowed move.
> 3. Carry out the move without dropping hypotheses.
> 4. Check the result against the original condition.
> **Answer.** The response is acceptable only when the object, move, invariant,
> and check are all explicit.
> **Check.** The verification uses the chapter condition rather than copied
> wording from a source.

> [!thm] Differential Equations Synthesis Test {#thm:differential-equations-differential-equations-synthesis-test}
> A solution using differential equations synthesis is complete when it states the object, names
> the allowed move, preserves the relevant invariant, and verifies the result
> by the chapter test.
> [!proof]
> Naming the object fixes the type of claim. Naming the move gives the rule
> being used. Preserving the invariant prevents a disguised change of problem.
> The final check shows that the proposed answer satisfies the original
> condition and not merely a similar-looking exercise.

## Common Failure Mode

The most common failure here is solving a related algebraic equation but not checking the derivative condition. The repair is to write the
object and the test before doing any calculation, proof step, or algorithmic
transformation.

## Practice Directions

- Give one routine example where the chapter method applies directly.
- Give one near-miss where a hypothesis fails.
- Explain why the verification test detects the failure.
- Create a new exercise by changing the object while keeping the same method.

## Replies

To the first objection: procedures are included, but they are organized by the
object and invariant they act on. To the second: examples help after the
definition is stable; without the definition, imitation has no reliable target.
