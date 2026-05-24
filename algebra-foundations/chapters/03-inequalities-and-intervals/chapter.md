---
title: Inequalities And Intervals
status: tested
sources:
  - algebra-foundations-repo-derived ch.3
  - docs/openstax-basic-algebra-source-notes.md Chapter 2.7 section map
  - docs/openstax-basic-algebra-cross-index.md row inequality
  - docs/openstax-basic-algebra-glossary.md inequality
kg_deps:
  def:linear-inequality-one-variable:
    - def:linear-equation-one-variable
  def:inequality-solution-set:
    - def:linear-inequality-one-variable
  def:interval-notation:
    - def:inequality-solution-set
  def:endpoint-and-number-line-convention:
    - def:interval-notation
  def:equivalent-inequality-move:
    - def:linear-inequality-one-variable
  def:compound-inequality:
    - def:interval-notation
  def:absolute-value-inequality:
    - def:interval-notation
  thm:sign-reversal-rule:
    - def:equivalent-inequality-move
  thm:linear-inequality-completeness-test:
    - def:linear-inequality-one-variable
    - def:equivalent-inequality-move
    - def:interval-notation
    - thm:sign-reversal-rule
  thm:absolute-value-distance-test:
    - def:absolute-value-inequality
    - def:compound-inequality
  thm:algebra-foundations-inequalities-and-intervals-test:
    - def:inequality-solution-set
    - def:endpoint-and-number-line-convention
    - thm:linear-inequality-completeness-test
    - thm:absolute-value-distance-test
exports:
  - def:algebra-foundations-inequalities-and-intervals
  - def:linear-inequality-one-variable
  - def:inequality-solution-set
  - def:interval-notation
  - def:endpoint-and-number-line-convention
  - def:equivalent-inequality-move
  - def:compound-inequality
  - def:absolute-value-inequality
  - thm:sign-reversal-rule
  - thm:linear-inequality-completeness-test
  - thm:absolute-value-distance-test
  - thm:algebra-foundations-inequalities-and-intervals-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner solve one-variable inequalities, write the solution set in
interval notation, and check whether boundary points and number-line graphs
mean the same thing as the original inequality?

## Learning Targets

- Interpret an inequality as a condition with a solution set.
- Solve one-variable linear inequalities using equivalent moves.
- Explain exactly why multiplying or dividing by a negative reverses the
  inequality sign.
- Translate among inequality notation, set-builder notation, interval
  notation, and number-line descriptions.
- Distinguish strict endpoints from included endpoints.
- Solve compound inequalities of the `and` and `or` types.
- Solve basic absolute-value inequalities by reading absolute value as
  distance from zero.
- Use boundary points and test values to verify a proposed solution set.

## Prerequisites

This chapter depends on Chapter 1 order vocabulary, arithmetic with signed
numbers, and Chapter 2 solution-set discipline for linear equations. The new
feature is that the answer is usually not one number. It is often a ray,
bounded interval, union of rays, all real numbers, or the empty set.

## Objections

One objection says that inequalities are solved like equations except for a
single sign-flip trick, so the interval language is unnecessary. Another
objection says that drawing a number line is enough because the picture shows
which numbers are allowed.

## On The Contrary

An inequality describes an order condition on all possible values. A correct
answer must preserve that condition, mark endpoints correctly, and make the
same claim in algebraic, interval, and graph form.

## Main Answer

> [!def] Inequalities And Intervals Anchor {#def:algebra-foundations-inequalities-and-intervals}
> This chapter studies real-number conditions written with \(<\), \(>\),
> \(\le\), or \(\ge\), then records their solution sets with inequalities,
> set-builder notation, interval notation, and number-line descriptions.

The central object is not the inequality symbol by itself. It is the set of
real numbers that make the comparison true. A calculation is correct only when
the set after each legal move is the same set as before.

> [!def] Linear inequality in one variable {#def:linear-inequality-one-variable}
> A one-variable linear inequality is a comparison between two expressions in
> one variable that can be rewritten as \(ax+b<0\), \(ax+b>0\),
> \(ax+b\le 0\), or \(ax+b\ge 0\), where \(a\) and \(b\) are real numbers.

For \(3x-5\le 10\), the variable may take many values. The answer is the full
set of such values, not the boundary \(x=5\) alone. This is why inequalities
need interval notation.

> [!def] Inequality solution set {#def:inequality-solution-set}
> The solution set of an inequality is the set of all real numbers that make
> the original comparison true.

For \(x<4\), the solution set is every real number less than \(4\). The number
\(4\) itself is not included because \(4<4\) is false. For \(x\le 4\), the
number \(4\) is included because \(4\le 4\) is true.

> [!def] Interval notation {#def:interval-notation}
> Interval notation writes connected parts of the real line with parentheses
> for excluded endpoints and brackets for included endpoints. The symbols
> \(-\infty\) and \(\infty\) always use parentheses because infinity is not a
> real-number endpoint.

| Inequality form | Set-builder form | Interval form | Number-line description |
| --- | --- | --- | --- |
| \(x<4\) | \(\{x\in\mathbb R:x<4\}\) | \((-\infty,4)\) | open circle at \(4\), shaded left |
| \(x\le 4\) | \(\{x\in\mathbb R:x\le 4\}\) | \((-\infty,4]\) | closed circle at \(4\), shaded left |
| \(x> -2\) | \(\{x\in\mathbb R:x>-2\}\) | \((-2,\infty)\) | open circle at \(-2\), shaded right |
| \(x\ge -2\) | \(\{x\in\mathbb R:x\ge -2\}\) | \([-2,\infty)\) | closed circle at \(-2\), shaded right |
| \(-2<x\le 4\) | \(\{x\in\mathbb R:-2<x\le4\}\) | \((-2,4]\) | open at \(-2\), closed at \(4\), shaded between |

> [!def] Endpoint and number-line convention {#def:endpoint-and-number-line-convention}
> A strict inequality, \(<\) or \(>\), excludes its boundary point and is drawn
> with an open endpoint. A non-strict inequality, \(\le\) or \(\ge\), includes
> its boundary point and is drawn with a closed endpoint.

Endpoint notation is a truth test. If substituting the boundary point makes the
original inequality true, use a bracket or closed point. If substituting it
makes the original inequality false, use a parenthesis or open point.

### Equivalent Moves

> [!def] Equivalent inequality move {#def:equivalent-inequality-move}
> An equivalent inequality move replaces an inequality by another inequality
> with the same solution set. Adding or subtracting the same expression on both
> sides and multiplying or dividing by the same positive number preserve the
> inequality direction. Multiplying or dividing by the same negative number
> reverses the inequality direction.

The positive and negative cases differ because order on the real line has a
direction. If \(2<5\), then adding \(7\) gives \(9<12\), still true. Multiplying
by \(3\) gives \(6<15\), still true. Multiplying by \(-3\) gives \(-6\) and
\(-15\); the correct comparison is \(-6>-15\).

> [!thm] Sign reversal rule {#thm:sign-reversal-rule}
> If \(a<b\) and \(c<0\), then \(ac>bc\). The same reversal holds for
> \(>\), \(\le\), and \(\ge\) when both sides are multiplied or divided by the
> same negative number.
> [!proof]
> From \(a<b\), subtract \(a\) to get \(0<b-a\). Since \(c<0\), the product
> \(c(b-a)\) is negative, so \(c(b-a)<0\). Expanding gives \(cb-ca<0\).
> Add \(ca\) to both sides: \(cb<ca\). Thus \(ca>cb\), which is the reversed
> comparison.

### Solving Linear Inequalities

The working method is the equation method with one extra order rule.

1. Simplify both sides by distributing and combining like terms.
2. Move variable terms to one side and constants to the other.
3. If multiplying or dividing by a negative number, reverse the inequality
   symbol.
4. Write the result as an inequality, interval, and number-line description.
5. Test the boundary and at least one value on each side of the boundary in
   the original inequality.

> [!example] Solve a linear inequality with sign reversal {#ex:linear-inequality-sign-reversal}
> **Problem.** Solve \(7-3x\ge 19\). Give the answer in inequality,
> interval, and number-line form.
> **Setup.** The variable coefficient is negative after constants are moved,
> so the last division will reverse the sign.
> **Steps.**
> 1. Subtract \(7\) from both sides: \(-3x\ge 12\).
> 2. Divide by \(-3\) and reverse the sign: \(x\le -4\).
> 3. Write interval notation: \((-\infty,-4]\).
> 4. Describe the graph: closed circle at \(-4\), shaded left.
> 5. Test the boundary and one value on each side in the original inequality.
> **Answer.** The solution set is \(\{x\in\mathbb R:x\le -4\}\), or
> \((-\infty,-4]\).
> **Check.** At \(x=-4\), \(7-3(-4)=19\), so the endpoint is included.
> At \(x=-5\), \(7-3(-5)=22\ge19\), true. At \(x=0\), \(7\ge19\), false.

> [!example] Translate among forms {#ex:interval-translation}
> **Problem.** Translate \([-3,2)\) into inequalities, set-builder notation,
> and a number-line description.
> **Setup.** The left bracket includes \(-3\); the right parenthesis excludes
> \(2\).
> **Steps.**
> 1. Write the inequality form: \(-3\le x<2\).
> 2. Write set-builder notation: \(\{x\in\mathbb R:-3\le x<2\}\).
> 3. Describe the graph: closed circle at \(-3\), open circle at \(2\), shaded between.
> **Answer.** \([-3,2)=\{x\in\mathbb R:-3\le x<2\}\).
> **Check.** The endpoint \(-3\) is included because of the bracket. The
> endpoint \(2\) is excluded because of the parenthesis.

> [!thm] Linear inequality completeness test {#thm:linear-inequality-completeness-test}
> A solution to a one-variable linear inequality is complete when each
> algebraic move preserves the solution set, the final comparison is written in
> interval notation, and boundary/test values confirm the endpoint choice and
> shading direction in the original inequality.
> [!proof]
> Equivalent moves keep exactly the same satisfying values. The sign reversal
> rule covers the only linear solving move that changes the visible direction
> of the symbol. Interval notation and a number-line description then record
> the same real-number set. Boundary and side tests detect the two common
> errors: including the wrong endpoint and shading the wrong side.

### Compound Inequalities

> [!def] Compound inequality {#def:compound-inequality}
> A compound inequality joins two inequalities with `and` or `or`. An `and`
> inequality uses the intersection of the two solution sets. An `or`
> inequality uses the union of the two solution sets.

The word `and` means a number must satisfy both conditions at once. The word
`or` means a number may satisfy either condition. This is a set operation, not
a punctuation detail.

> [!example] Solve an `and` compound inequality {#ex:compound-inequality-and}
> **Problem.** Solve \(-5<2x+1\le 9\), then write the result in interval form.
> **Setup.** Both comparisons must hold, so every move is applied to all three
> parts.
> **Steps.**
> 1. Subtract \(1\) from all three parts: \(-6<2x\le 8\).
> 2. Divide all three parts by \(2\): \(-3<x\le 4\).
> 3. Translate to interval notation: \((-3,4]\).
> 4. Describe the graph: open at \(-3\), closed at \(4\), shaded between.
> **Answer.** The solution set is \((-3,4]\).
> **Check.** At \(x=-3\), \(2x+1=-5\), so the strict left endpoint is
> excluded. At \(x=4\), \(2x+1=9\), so the right endpoint is included. At
> \(x=0\), \(-5<1\le9\), true.

> [!example] Solve an `or` compound inequality {#ex:compound-inequality-or}
> **Problem.** Solve \(3x-2< -8\) or \(x+5\ge 9\).
> **Setup.** Solve the two inequalities separately, then take the union.
> **Steps.**
> 1. From \(3x-2<-8\), add \(2\): \(3x<-6\), so \(x<-2\).
> 2. From \(x+5\ge9\), subtract \(5\): \(x\ge4\).
> 3. Use the union because the connector is `or`.
> 4. Write interval notation: \((-\infty,-2)\cup[4,\infty)\).
> **Answer.** The solution set is \(x<-2\) or \(x\ge4\), namely
> \((-\infty,-2)\cup[4,\infty)\).
> **Check.** \(x=-3\) satisfies the left part. \(x=4\) satisfies the right
> part. \(x=0\) satisfies neither part, so it is outside the union.

### Absolute-Value Inequalities

> [!def] Absolute-value inequality {#def:absolute-value-inequality}
> An absolute-value inequality compares \(|u|\), the distance of \(u\) from
> \(0\), with a real number. For \(k\ge0\), \(|u|<k\) means
> \(-k<u<k\), while \(|u|>k\) means \(u<-k\) or \(u>k\). The non-strict
> versions use \(\le\) and \(\ge\).

Absolute value is a distance condition. A "less than" distance condition traps
the expression between two endpoints. A "greater than" distance condition
pushes the expression outside two endpoints.

> [!thm] Absolute-value distance test {#thm:absolute-value-distance-test}
> Let \(k\ge0\). The solution set of \(|u|\le k\) is the set of values for
> which \(-k\le u\le k\). The solution set of \(|u|\ge k\) is the union of
> the values for which \(u\le -k\) or \(u\ge k\). Strict inequalities replace
> included endpoints by excluded endpoints.
> [!proof]
> The statement \(|u|\le k\) says that the distance from \(u\) to \(0\) is at
> most \(k\), so \(u\) lies between \(-k\) and \(k\). The statement
> \(|u|\ge k\) says that the distance from \(u\) to \(0\) is at least \(k\),
> so \(u\) lies at or beyond one of the two points \(-k\) and \(k\). Replacing
> \(\le\) or \(\ge\) by strict comparison removes the boundary points.

> [!example] Solve a less-than absolute-value inequality {#ex:absolute-value-less}
> **Problem.** Solve \(|2x-1|<7\).
> **Setup.** A less-than absolute-value inequality becomes an `and`
> inequality.
> **Steps.**
> 1. Convert the distance condition: \(-7<2x-1<7\).
> 2. Add \(1\) to all three parts: \(-6<2x<8\).
> 3. Divide by \(2\): \(-3<x<4\).
> 4. Write interval notation: \((-3,4)\).
> **Answer.** The solution set is \((-3,4)\).
> **Check.** At \(x=-3\), \(|2(-3)-1|=7\), not less than \(7\), so the left
> endpoint is excluded. At \(x=0\), \(|-1|=1<7\), true. At \(x=5\),
> \(|9|=9\), false.

> [!example] Solve a greater-than absolute-value inequality {#ex:absolute-value-greater}
> **Problem.** Solve \(|x+2|\ge5\).
> **Setup.** A greater-than absolute-value inequality becomes an `or`
> inequality.
> **Steps.**
> 1. Split into \(x+2\le -5\) or \(x+2\ge5\).
> 2. Subtract \(2\) in each inequality: \(x\le -7\) or \(x\ge3\).
> 3. Write interval notation: \((-\infty,-7]\cup[3,\infty)\).
> 4. Describe the graph: closed at \(-7\) and \(3\), shaded outward.
> **Answer.** The solution set is \((-\infty,-7]\cup[3,\infty)\).
> **Check.** At \(x=-7\), \(|-5|=5\); at \(x=3\), \(|5|=5\). Both endpoints
> are included. At \(x=0\), \(|2|<5\), so the middle interval is excluded.

If \(k<0\), the distance interpretation decides the case before algebra begins.
\(|u|< -3\) has no solution because a distance cannot be negative. \(|u|> -3\)
is true for every real value of \(u\), again because every distance is at
least \(0\).

## Common Failure Modes

| Failure | Why it fails | Repair |
| --- | --- | --- |
| Dividing by a negative without reversing the sign | Order is reversed under negative scaling | Name the negative multiplier before the division |
| Writing \([a,\infty]\) | Infinity is not a real endpoint | Always use a parenthesis with \(\pm\infty\) |
| Using a bracket for \(<\) or \(>\) | Strict comparison excludes equality | Substitute the boundary point |
| Treating `or` like `and` | Union and intersection are different sets | Test one value in each region |
| Solving \(\lvert u\rvert>k\) as \(-k<u<k\) | Greater-than distance means outside, not between | Use outward rays for `greater than` |

## Practice Directions

For every exercise in this chapter, give at least two equivalent forms of the
answer. A complete routine solution normally includes an inequality form and
interval form. A complete conceptual solution also explains endpoint choices
or gives a number-line description.

> [!thm] Inequalities And Intervals Test {#thm:algebra-foundations-inequalities-and-intervals-test}
> A solution using inequalities and intervals is complete when it identifies
> the original comparison, uses only solution-set-preserving moves, reverses
> signs exactly when multiplying or dividing by a negative, records strict and
> non-strict endpoints correctly, and verifies the result by boundary and test
> values in the original inequality.
> [!proof]
> The original comparison defines the solution set. Equivalent moves preserve
> that set, while the sign reversal rule preserves order under negative
> scaling. Interval notation and number-line descriptions are correct only
> when their endpoint conventions match the truth value of the boundary
> points. Test values from each resulting region confirm that the written set
> matches the original condition rather than a similar-looking intermediate
> line.

## Replies

To the first objection: the sign-flip rule is necessary but not sufficient.
The student must also know which endpoint is included, how a union differs
from an intersection, and why an absolute-value inequality may become either a
bounded interval or two outward rays.

To the second objection: a number line is useful evidence only when it is tied
to algebraic meaning. Open and closed endpoints, shaded direction, and separated
rays must be justified by the original inequality.
