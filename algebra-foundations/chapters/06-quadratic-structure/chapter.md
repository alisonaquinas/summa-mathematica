---
title: Quadratic Structure
status: tested
sources:
  - algebra-foundations-repo-derived section 6
kg_deps:
  def:algebra-foundations-quadratic-structure:
    - def:algebra-foundations-function
  def:quadratic-equation-standard-form:
    - def:algebra-foundations-quadratic-structure
  def:quadratic-function-forms:
    - def:algebra-foundations-quadratic-structure
  def:discriminant:
    - def:quadratic-equation-standard-form
  def:vertex-and-axis:
    - def:quadratic-function-forms
  thm:zero-product-and-square-root-methods:
    - def:quadratic-equation-standard-form
  thm:completing-square-quadratic-formula:
    - def:quadratic-equation-standard-form
    - def:discriminant
  thm:quadratic-graph-test:
    - def:quadratic-function-forms
    - def:vertex-and-axis
    - def:discriminant
exports:
  - def:algebra-foundations-quadratic-structure
  - def:quadratic-equation-standard-form
  - def:quadratic-function-forms
  - def:discriminant
  - def:vertex-and-axis
  - thm:zero-product-and-square-root-methods
  - thm:completing-square-quadratic-formula
  - thm:quadratic-graph-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner choose among factoring, square roots, completing the
square, and the quadratic formula while also reading the graph of a quadratic?

## Learning Targets

- Recognize a quadratic equation and a quadratic function from the nonzero
  squared term.
- Solve selected quadratic equations by factoring, the square-root method,
  completing the square, and the quadratic formula.
- Use the discriminant to predict the number and type of real roots.
- Convert between standard, factored, and vertex forms when the conversion is
  useful.
- Read vertex, axis of symmetry, intercepts, opening direction, and minimum or
  maximum value from an appropriate form.
- Check roots by substitution in the original equation.
- Diagnose common errors in factoring and completing the square.

## Prerequisites

This chapter uses legal equation moves from the linear-equation chapter,
function notation and graph vocabulary from the functions chapter, and exact
arithmetic with fractions and radicals. It also uses the zero-product property:
if a product of real numbers is \(0\), then at least one factor is \(0\).

## Objections

One objection says that the quadratic formula solves every quadratic equation,
so other methods only add needless choices. Another objection says that graph
features are separate from algebraic solving because a parabola picture is only
an illustration.

## On The Contrary

The same quadratic can reveal different information in different forms.
Factored form makes zeros visible, vertex form makes turning behavior visible,
and the quadratic formula gives a general fallback when a special structure is
not visible.

## Main Answer

> [!def] Quadratic Structure Anchor {#def:algebra-foundations-quadratic-structure}
> In Algebra Foundations, quadratic structure is the information carried by an
> expression, equation, or function whose highest variable power is \(2\) and
> whose squared coefficient is nonzero. A complete solution must keep track of
> the object being studied: an expression to rewrite, an equation to solve, or a
> function to graph and interpret.

The first decision is not which formula to use. The first decision is what kind
of object is present.

| Object | Typical task | Required check |
|--------|--------------|----------------|
| Expression | rewrite or factor | expand or compare values |
| Equation | find all solutions | substitute in the original equation |
| Function | describe graph behavior | connect algebraic form to vertex, intercepts, and domain |

> [!def] Quadratic Equation In Standard Form {#def:quadratic-equation-standard-form}
> A one-variable quadratic equation in standard form is
> \[
> ax^2+bx+c=0,
> \]
> where \(a\), \(b\), and \(c\) are real numbers and \(a\ne0\). The solutions
> are the \(x\)-values that make the original equation true.

Moving every term to one side is often useful because it exposes the
coefficients \(a\), \(b\), and \(c\). It also prepares the equation for
factoring or for the quadratic formula. The movement must be an equivalent
equation move: adding, subtracting, multiplying by a nonzero constant, or
dividing by a nonzero constant on both sides.

> [!def] Quadratic Function Forms {#def:quadratic-function-forms}
> A quadratic function may be represented by standard form
> \(f(x)=ax^2+bx+c\), factored form \(f(x)=a(x-r)(x-s)\), or vertex form
> \(f(x)=a(x-h)^2+k\), with \(a\ne0\). Standard form makes the vertical
> intercept \(c\) visible. Factored form makes zeros \(r\) and \(s\) visible.
> Vertex form makes the vertex \((h,k)\) visible.

No form is the "real" form of the quadratic. Forms are representations. A good
solution chooses the representation that exposes the requested information and
then checks that any conversion preserved the same function.

> [!def] Discriminant {#def:discriminant}
> For \(ax^2+bx+c=0\), the discriminant is
> \[
> \Delta=b^2-4ac.
> \]
> If \(\Delta>0\), the equation has two distinct real roots. If \(\Delta=0\),
> it has one repeated real root. If \(\Delta<0\), it has no real roots.

The discriminant predicts real-root behavior before solving. It also predicts
how the graph meets the \(x\)-axis: two crossings, one tangent contact, or no
real-axis intersection.

> [!def] Vertex And Axis Of Symmetry {#def:vertex-and-axis}
> For \(f(x)=a(x-h)^2+k\), the vertex is \((h,k)\) and the axis of symmetry is
> \(x=h\). If \(a>0\), the vertex gives the minimum value \(k\). If \(a<0\),
> the vertex gives the maximum value \(k\).

In standard form, the vertex \(x\)-coordinate is
\[
x=-\frac{b}{2a}.
\]
Substituting that value into \(f(x)\) gives the vertex \(y\)-coordinate. This
formula is the symmetry point of the roots when real roots exist.

### Choosing A Solving Method

| Visible structure | Efficient method | Why it fits |
|-------------------|------------------|-------------|
| Product equals zero | factoring | each factor can be set to zero |
| Isolated square equals a number | square-root method | undo the square with two possible signs |
| Leading coefficient \(1\) or easy fraction after dividing | completing the square | makes a perfect square visible |
| No convenient factor or square | quadratic formula | works for every quadratic equation over the real numbers, with discriminant case analysis |

> [!thm] Zero Product And Square Root Methods {#thm:zero-product-and-square-root-methods}
> If a quadratic equation can be rewritten as \(pq=0\), then its solutions are
> found by solving \(p=0\) and \(q=0\). If it can be rewritten as
> \((x-h)^2=d\), then its real solutions are \(x=h\pm\sqrt d\) when
> \(d\ge0\), and it has no real solutions when \(d<0\).
> [!proof]
> The zero-product claim follows from the real-number property that a product
> is zero only when at least one factor is zero. The square-root claim follows
> because the numbers whose square is \(d\ge0\) are \(\sqrt d\) and
> \(-\sqrt d\). If \(d<0\), no real number has a negative square.

Factoring is powerful when it is visible, but it is also a common source of
lost solutions. After factoring, expand mentally or on paper to confirm that
the product really returns the original standard-form expression.

> [!thm] Completing The Square And The Quadratic Formula {#thm:completing-square-quadratic-formula}
> Every quadratic equation \(ax^2+bx+c=0\), with \(a\ne0\), is equivalent to
> \[
> \left(x+\frac{b}{2a}\right)^2=\frac{b^2-4ac}{4a^2}.
> \]
> Therefore its real solutions, when the discriminant is nonnegative, are
> \[
> x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}.
> \]
> [!proof]
> Divide the equation by \(a\) to get
> \(x^2+\frac ba x+\frac ca=0\). Move the constant term:
> \(x^2+\frac ba x=-\frac ca\). Add
> \(\left(\frac b{2a}\right)^2\) to both sides:
> \[
> x^2+\frac ba x+\left(\frac b{2a}\right)^2
> =-\frac ca+\frac{b^2}{4a^2}.
> \]
> The left side is
> \(\left(x+\frac b{2a}\right)^2\), and the right side is
> \(\frac{b^2-4ac}{4a^2}\). Taking square roots and isolating \(x\) gives the
> formula. The sign of \(b^2-4ac\) decides whether the square root is real.

Completing the square is not merely a way to derive the formula. It is also a
way to convert a quadratic function to vertex form, which exposes the turning
point and extreme value.

> [!thm] Quadratic Graph Test {#thm:quadratic-graph-test}
> A graph description of \(f(x)=ax^2+bx+c\) is complete when it gives the
> opening direction, vertex, axis of symmetry, vertical intercept, real
> horizontal intercepts if they exist, and minimum or maximum value.
> [!proof]
> The sign of \(a\) determines whether the parabola opens upward or downward.
> Vertex form gives the vertex and axis of symmetry. Setting \(x=0\) gives the
> vertical intercept. Setting \(f(x)=0\) gives horizontal intercepts, whose
> number is controlled by the discriminant. The opening direction decides
> whether the vertex value is a minimum or maximum.

### Working Method

1. Name the object: expression, equation, or function.
2. If solving, rewrite in standard form \(ax^2+bx+c=0\).
3. Look for visible structure: a factorable product, an isolated square, or a
   useful completing-square pattern.
4. If no special structure is efficient, use the quadratic formula.
5. Use the discriminant to state the real-root case.
6. Check each proposed root in the original equation, not only in a rewritten
   line.
7. If graphing, choose the form that exposes the requested feature and verify
   intercepts by substitution.

> [!example] Solving by factoring and checking roots {#ex:quadratic-factoring-check}
> **Problem.** Solve \(x^2-7x+10=0\), and check the roots.
> **Setup.** The equation is already in standard form with
> \(a=1\), \(b=-7\), and \(c=10\).
> **Steps.**
> 1. Find two numbers whose product is \(10\) and whose sum is \(-7\): \(-5\) and \(-2\).
> 2. Factor: \(x^2-7x+10=(x-5)(x-2)\).
> 3. Use the zero-product property: \(x-5=0\) or \(x-2=0\).
> 4. Solve to get \(x=5\) or \(x=2\).
> **Answer.** The solutions are \(x=5\) and \(x=2\).
> **Check.** In the original equation,
> \(5^2-7(5)+10=25-35+10=0\) and
> \(2^2-7(2)+10=4-14+10=0\).

> [!example] Completing the square to solve and find the vertex {#ex:quadratic-completing-square}
> **Problem.** Solve \(x^2+6x+5=0\) by completing the square. Then state the
> vertex of \(f(x)=x^2+6x+5\).
> **Setup.** Move the constant term and add the square of half the linear
> coefficient.
> **Steps.**
> 1. Rewrite the equation as \(x^2+6x=-5\).
> 2. Half of \(6\) is \(3\), and \(3^2=9\). Add \(9\) to both sides: \(x^2+6x+9=4\).
> 3. Write the left side as a square: \((x+3)^2=4\).
> 4. Take square roots: \(x+3=\pm2\).
> 5. Solve: \(x=-1\) or \(x=-5\).
> **Answer.** The solutions are \(-1\) and \(-5\). Also
> \(f(x)=(x+3)^2-4\), so the vertex is \((-3,-4)\).
> **Check.** Substitution gives
> \((-1)^2+6(-1)+5=0\) and \((-5)^2+6(-5)+5=0\).

> [!example] Using the quadratic formula and discriminant {#ex:quadratic-formula-discriminant}
> **Problem.** Solve \(3x^2+4x+5=0\) over the real numbers, and describe the
> graph's \(x\)-intercepts.
> **Setup.** Here \(a=3\), \(b=4\), and \(c=5\).
> **Steps.**
> 1. Compute the discriminant: \(\Delta=4^2-4(3)(5)=16-60=-44\).
> 2. Since \(\Delta<0\), the equation has no real roots.
> 3. The quadratic formula would require \(\sqrt{-44}\), which is not real.
> **Answer.** There are no real solutions. The graph of
> \(f(x)=3x^2+4x+5\) has no \(x\)-intercepts.
> **Check.** Since \(a>0\) and the discriminant is negative, the parabola opens
> upward and stays above the \(x\)-axis.

> [!example] Reading graph features from vertex form {#ex:quadratic-graph-features}
> **Problem.** For \(g(x)=-2(x-4)^2+18\), find the vertex, axis of symmetry,
> maximum value, vertical intercept, and horizontal intercepts.
> **Setup.** The function is in vertex form \(a(x-h)^2+k\).
> **Steps.**
> 1. Read the vertex as \((4,18)\).
> 2. The axis of symmetry is \(x=4\).
> 3. Since \(a=-2<0\), the parabola opens downward, so the maximum value is \(18\).
> 4. Find the vertical intercept: \(g(0)=-2(0-4)^2+18=-32+18=-14\).
> 5. Find horizontal intercepts by setting \(g(x)=0\): \(-2(x-4)^2+18=0\), so \((x-4)^2=9\).
> 6. Thus \(x-4=\pm3\), so \(x=1\) or \(x=7\).
> **Answer.** Vertex \((4,18)\), axis \(x=4\), maximum value \(18\),
> vertical intercept \((0,-14)\), and horizontal intercepts \((1,0)\) and
> \((7,0)\).
> **Check.** The intercepts are symmetric around \(x=4\), and
> \(g(1)=g(7)=0\).

> [!example] Choosing a method {#ex:quadratic-method-choice}
> **Problem.** Choose an efficient method for each equation:
> \(x^2-12x+36=49\), \(2x^2-5x-3=0\), and \(5x^2+x+1=0\).
> **Setup.** Match the visible structure to the method before solving.
> **Steps.**
> 1. For \(x^2-12x+36=49\), recognize \((x-6)^2=49\), so use the square-root method.
> 2. For \(2x^2-5x-3=0\), factor as \((2x+1)(x-3)=0\).
> 3. For \(5x^2+x+1=0\), compute \(\Delta=1-20=-19\), so there are no real solutions.
> **Answer.** The solutions are \(x=13\) or \(x=-1\) for the first equation,
> \(x=-\frac12\) or \(x=3\) for the second, and no real solutions for the
> third.
> **Check.** The chosen methods match visible structure: an isolated square, a
> factorable product, and a negative discriminant case.

## Common Failure Modes

- Factoring \(x^2+bx+c\) using two numbers with the right product but wrong
  sum.
- Forgetting the \(\pm\) after taking a square root.
- Adding \(\left(\frac b2\right)^2\) to one side but not the other while
  completing the square.
- Using the quadratic formula with the wrong sign for \(b\).
- Treating a negative discriminant as one real root instead of no real roots.
- Reading \((x-h)^2\) as a vertex \(x\)-coordinate of \(-h\) instead of \(h\).
- Giving roots found from a transformed equation without substituting them into
  the original equation.

## Practice Directions

- Solve one factorable quadratic and check both roots.
- Solve one equation already arranged as a square equals a number.
- Complete the square for a monic quadratic and state the vertex.
- Use the discriminant before applying the quadratic formula.
- Convert a vertex-form function into graph features.
- Explain which method is efficient for a given equation and why.
- Diagnose one factoring error and one completing-square error.

## Replies

To the first objection: the quadratic formula is complete, but it is not always
the clearest or most efficient method. Factoring can expose exact roots with
less arithmetic, and completing the square explains the vertex and the formula
itself. To the second: graph features are not decorative. They are algebraic
facts in another representation: roots are \(x\)-intercepts, the discriminant
counts real-axis contacts, and vertex form gives the extreme value.
