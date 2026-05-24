---
title: Functions And Graphs
status: tested
sources:
  - algebra-foundations-repo-derived section 4
kg_deps:
  def:algebra-foundations-functions-and-graphs:
    - def:algebra-foundations-function
    - def:algebra-foundations-domain-range
    - def:algebra-foundations-transformations-composition
  thm:algebra-foundations-functions-and-graphs-test:
    - def:algebra-foundations-function
    - def:algebra-foundations-domain-range
exports:
  - def:algebra-foundations-functions-and-graphs
  - def:algebra-foundations-function
  - def:algebra-foundations-domain-range
  - def:algebra-foundations-transformations-composition
  - thm:algebra-foundations-functions-and-graphs-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner decide what a function says, what its graph permits, and
which algebraic changes preserve the same input-output rule?

## Learning Targets

- Distinguish a relation from a function.
- Use function notation to evaluate, compare, and translate statements.
- Read domain, range, intercepts, intervals of increase or decrease, and
  endpoint inclusion from equations, tables, contexts, and graphs.
- Predict the effect of shifts, reflections, and stretches on a graph.
- Compose functions where the output of the first lies in the domain of the
  second.
- Recognize when an inverse relation is a function.

## Prerequisites

This chapter uses signed numbers, interval notation, equations, and inequalities
from the first three chapters. It also uses the habit of checking an answer
against the original condition rather than against a memorized pattern.

## Objections

One objection says that a graph is only a picture, so algebra should be enough.
Another objection says that function notation is decorative: \(f(3)\) merely
means "plug in \(3\)," and no further structure is involved.

## On The Contrary

A function is a rule with a domain. A graph is evidence about that rule. If the
domain, output, or endpoint convention changes, the mathematical claim changes.

## Main Answer

> [!def] Functions And Graphs Anchor {#def:algebra-foundations-functions-and-graphs}
> In Algebra Foundations, functions and graphs connect four representations of
> the same input-output relation: a verbal rule, a table, an equation, and a
> graph. A correct solution keeps the chosen domain, output values, and endpoint
> conventions fixed while moving between those representations.

The useful habit is to separate five questions before calculating.

| Piece | What to ask |
|-------|-------------|
| Input set | Which \(x\)-values are allowed by the formula, table, graph, or context? |
| Output rule | Does each allowed input have exactly one output? |
| Representation | Is the information given as words, a table, an equation, or a graph? |
| Behavior | Where are values positive, negative, increasing, decreasing, or constant? |
| Check | Does the final statement still use the original domain and endpoints? |

> [!def] Function, Domain, And Range {#def:algebra-foundations-function}
> A relation assigns possible outputs to inputs. A function is a relation in
> which each input in the domain has exactly one output. The domain is the set
> of allowed inputs. The range is the set of outputs actually produced from that
> domain.

The words "exactly one output" govern all representations.

| Representation | Function test |
|----------------|---------------|
| Table | No input appears with two different outputs. |
| Equation | Each allowed \(x\) determines one \(y\). |
| Graph | Every vertical line meets the graph at most once. |
| Context | One stated input gives one stated result in the modeled situation. |

For a table

| \(x\) | -2 | -1 | 0 | 1 | 2 |
|------|----|----|---|---|---|
| \(f(x)\) | 6 | 3 | 2 | 3 | 6 |

the domain is \(\{-2,-1,0,1,2\}\) and the range is \(\{2,3,6\}\). Repeated
outputs do not violate the function rule; repeated inputs with conflicting
outputs do.

> [!def] Domain And Range From A Graph {#def:algebra-foundations-domain-range}
> When a graph is given, the domain is read from left to right along the
> \(x\)-axis, and the range is read from bottom to top along the \(y\)-axis.
> A filled endpoint is included. An open endpoint is excluded.

Suppose a graph begins with an open point at \((-3,2)\), descends to a filled
point at \((1,-4)\), and then rises to a filled point at \((5,0)\), with no
breaks between the drawn pieces. The domain is \((-3,5]\). The range is
\([-4,2)\). The value \(x=-3\) is excluded because the endpoint is open, but
\(y=-4\) is included because the lowest point is filled.

Function notation records both the rule and the input. If \(f(x)=2x^2-3x\),
then
\[
f(-1)=2(-1)^2-3(-1)=5.
\]
The expression \(f(a+h)\) is not found by changing only the final \(x\). It is
found by substituting the whole input:
\[
f(a+h)=2(a+h)^2-3(a+h).
\]

Graph behavior is read over intervals of inputs. For example, a graph can be
negative on \((-2,1)\), increasing on \([0,4]\), and constant on \([4,7]\).
These statements concern whole intervals, not single points.

> [!def] Transformations, Composition, And Inverses {#def:algebra-foundations-transformations-composition}
> If \(g(x)=a f(x-h)+k\), then \(h\) shifts the graph horizontally, \(k\)
> shifts it vertically, \(a\) stretches, compresses, or reflects the outputs,
> and the domain must shift with the inputs. The composition \(g\circ f\) is
> defined at \(x\) only when \(x\) is in the domain of \(f\) and \(f(x)\) is in
> the domain of \(g\). An inverse relation reverses inputs and outputs; it is an
> inverse function only when the original function has no two different inputs
> with the same output.

Transformations change graphs in predictable ways.

| New rule | Effect on graph of \(f\) |
|----------|--------------------------|
| \(f(x)+3\) | shift up 3 |
| \(f(x-4)\) | shift right 4 |
| \(-f(x)\) | reflect across the \(x\)-axis |
| \(f(-x)\) | reflect across the \(y\)-axis |
| \(2f(x)\) | double every output |

Composition is order-sensitive. If \(f(x)=x^2+1\) and \(g(x)=3x-2\), then
\[
(g\circ f)(x)=g(f(x))=3(x^2+1)-2=3x^2+1,
\]
while
\[
(f\circ g)(x)=f(g(x))=(3x-2)^2+1.
\]
The two rules usually differ.

> [!example] Reading a function from mixed data {#ex:function-table-domain-range}
> **Problem.** A rule is given by the table below. Decide whether it is a
> function, then state the domain and range.
>
> | input | -1 | 0 | 2 | 2 | 4 |
> |------:|---:|--:|--:|--:|--:|
> | output | 5 | 1 | 7 | 9 | 3 |
>
> **Setup.** A table represents a function only if no input has two different
> outputs.
> **Steps.**
> 1. Compare repeated inputs before listing sets.
> 2. Notice that input \(2\) appears twice.
> 3. Compare its outputs: \(7\) and \(9\).
> 4. Since one input has two outputs, reject function status.
> **Answer.** The relation is not a function. It has no function domain or
> range as a function, though its relation inputs are \(\{-1,0,2,4\}\).
> **Check.** The failure comes from one input with two outputs, not from
> repeated output values.

> [!example] Translating notation and transformations {#ex:function-notation-transform}
> **Problem.** Let \(f(x)=x^2-4x\). Find \(f(3)\), \(f(t+1)\), and describe
> the graph of \(h(x)=-f(x-2)+5\) relative to the graph of \(f\).
> **Setup.** Substitute the entire input expression. For \(h\), read operations
> from inside to outside.
> **Steps.**
> 1. Compute \(f(3)=3^2-4\cdot3=-3\).
> 2. Compute \(f(t+1)=(t+1)^2-4(t+1)=t^2-2t-3\).
> 3. The input \(x-2\) shifts the graph right 2.
> 4. The negative sign reflects outputs across the \(x\)-axis.
> 5. The \(+5\) shifts the reflected graph up 5.
> **Answer.** \(f(3)=-3\), \(f(t+1)=t^2-2t-3\), and \(h\) is the graph of
> \(f\) shifted right 2, reflected across the \(x\)-axis, and shifted up 5.
> **Check.** Each use of \(f\) replaces every occurrence of \(x\) by the same
> input expression.

> [!example] Composition and inverse status {#ex:composition-inverse-status}
> **Problem.** Let \(p(x)=2x-1\) on \([0,4]\) and \(q(x)=\sqrt{x}\) on
> \([0,\infty)\). Find the domain of \(q\circ p\), compute \((q\circ p)(3)\),
> and decide whether \(p\) has an inverse function on its stated domain.
> **Setup.** The composition \(q(p(x))\) requires both \(x\in[0,4]\) and
> \(p(x)\ge 0\).
> **Steps.**
> 1. Solve \(2x-1\ge0\), giving \(x\ge 1/2\).
> 2. Intersect with the domain of \(p\): \([0,4]\cap[1/2,\infty)=[1/2,4]\).
> 3. Compute \((q\circ p)(3)=q(5)=\sqrt{5}\).
> 4. Since \(p(x)=2x-1\) is strictly increasing on \([0,4]\), it passes the horizontal-line test on that interval.
> **Answer.** The domain of \(q\circ p\) is \([1/2,4]\), \((q\circ p)(3)=\sqrt{5}\), and \(p\) has an inverse function on \([0,4]\).
> **Check.** The domain was not copied from \(p\) or \(q\) alone; it was found
> by requiring the output of \(p\) to be an allowed input of \(q\).

> [!thm] Functions And Graphs Test {#thm:algebra-foundations-functions-and-graphs-test}
> A solution about functions and graphs is complete when it identifies the
> domain, verifies function status, translates notation without changing the
> input rule, preserves endpoint inclusion, and checks any transformation,
> composition, or inverse claim against the original representation.
> [!proof]
> Function status is a condition on inputs and outputs. Domain and range are
> conditions on the allowed coordinates. Function notation is substitution into
> the entire input place. Transformations, compositions, and inverse claims all
> alter or reverse representations, so each must be checked against the original
> domain and graph behavior. These checks are exactly what prevent a similar
> looking statement from replacing the one given.

## Common Failure Modes

- Treating a repeated output as a violation of function status.
- Reading an open endpoint as included.
- Writing \(f(a+h)=f(a)+f(h)\) without a rule that justifies it.
- Shifting \(f(x-3)\) left instead of right.
- Giving the domain of \(g\circ f\) without checking whether \(f(x)\) lies in
  the domain of \(g\).
- Claiming every function has an inverse function.

## Practice Directions

- Evaluate functions at numbers and expressions.
- Decide function status from tables and graph descriptions.
- State domain and range in set or interval notation, including endpoint
  conventions.
- Describe transformations before simplifying formulas.
- Compute both \(g\circ f\) and \(f\circ g\) when both are defined.
- Test inverse status by checking whether distinct inputs can share one output.

## Replies

To the first objection: a graph is not a decoration. It displays the same
domain, range, and behavior constraints that an equation may hide. To the
second: function notation is not merely a plug-in signal. It names a rule and
an input, so the whole input expression must be substituted and the allowed
domain must remain visible.
