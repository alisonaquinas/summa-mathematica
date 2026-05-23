---
title: Groups
status: tested
sources:
  - judson-aata ch.3
  - judson-aata ch.4
  - judson-aata ch.5
  - judson-aata ch.11
  - dummit-foote-abstract-algebra ch.1
  - pinter-book-of-abstract-algebra ch.3-11
  - abstract-algebra-repo-derived ch.1
kg_deps: []
exports:
  - def:abstract-algebra-groups
  - thm:abstract-algebra-groups-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Whether a group is best learned as a list of familiar examples, or as an
axiomatic structure that can be recognized in many different settings.

## Learning Targets

- State the group axioms for a set with one binary operation.
- Decide whether a proposed operation gives a group.
- Compute the order of a finite group and of selected elements.
- Recognize cyclic, permutation, dihedral, matrix, and unit groups.
- Prove identity uniqueness, inverse uniqueness, and cancellation.

## Prerequisites

This chapter uses sets, functions, integer arithmetic modulo $n$, and proof by
equational reasoning. Composition of functions is read from right to left:
$(\sigma\tau)(x)=\sigma(\tau(x))$.

## Objections

One objection says that the usual examples already show what a group is, so
the axioms are unnecessary. Another objection says that the axioms are too
abstract: a learner can compute in $\mathbb{Z}/n\mathbb{Z}$ without naming
identity or inverses.

## On The Contrary

The same four axioms govern addition modulo $n$, permutations, symmetries of a
polygon, invertible matrices, and arithmetic units. The examples are different
because the operations are different, but the verification pattern is the same.

## I Answer That

> [!def] Group {#def:abstract-algebra-groups}
> A **group** is a pair $(G,\ast)$ consisting of a set $G$ and a binary
> operation $\ast:G\times G\to G$ such that:
>
> 1. **Associativity:** $(a\ast b)\ast c=a\ast(b\ast c)$ for all
>    $a,b,c\in G$.
> 2. **Identity:** there is an element $e\in G$ with
>    $e\ast a=a=a\ast e$ for every $a\in G$.
> 3. **Inverses:** for every $a\in G$ there is an element $a^{-1}\in G$
>    with $a\ast a^{-1}=e=a^{-1}\ast a$.
>
> Closure is included in the phrase "binary operation on $G$": the product of
> two elements of $G$ must again lie in $G$.

This definition is standard in the undergraduate and graduate abstract-algebra
sources mapped for this book [cite: judson-aata ch.3]
[cite: dummit-foote-abstract-algebra ch.1]
[cite: pinter-book-of-abstract-algebra ch.3]. The chapter uses original
wording and examples, but its load-bearing facts are checked against those
sources.

> [!thm] Group verification test {#thm:abstract-algebra-groups-test}
> To prove that a proposed pair $(G,\ast)$ is a group, verify that $\ast$ is a
> binary operation on $G$, that $\ast$ is associative on $G$, that one element
> acts as a two-sided identity, and that every element has a two-sided inverse.
> To disprove that $(G,\ast)$ is a group, it is enough to find one failed
> requirement.
>
> [!proof]
> The first sentence restates the definition in proof order. If all listed
> requirements hold, the definition applies. If any one requirement fails, the
> definition cannot apply, so the proposed structure is not a group.

The word "operation" should not be skipped. The set $\mathbb{Z}$ with addition
is a group, but the same set with subtraction is not associative:
$(8-3)-1=4$ while $8-(3-1)=6$. The set of positive integers with addition is
closed and associative but has no identity inside the set.

## Basic Examples And Nonexamples

> [!example] Additive integers and residues {#ex:additive-residue-groups}
> The integers $(\mathbb{Z},+)$ form a group. The identity is $0$, and the
> inverse of $a$ is $-a$. For any $n\ge 2$, the residue classes
> $\mathbb{Z}/n\mathbb{Z}$ form a finite group under addition modulo $n$.
> This group has order $n$.

> [!example] Units modulo twelve {#ex:unit-group-u12}
> The set $U(12)=\{1,5,7,11\}$ is a group under multiplication modulo $12$.
> Multiplication of classes relatively prime to $12$ stays relatively prime to
> $12$, so closure holds. The identity is $1$. Each listed element is its own
> inverse modulo $12$: $5^2\equiv 1$, $7^2\equiv 1$, and $11^2\equiv 1$.
> Thus $|U(12)|=4$.

> [!example] Permutations of three letters {#ex:permutation-s3}
> The set $S_3$ of all bijections from $\{1,2,3\}$ to itself is a group under
> composition [cite: judson-aata ch.5]. Its order is $3!=6$. The transposition
> $(12)$ has order $2$, while the cycle $(123)$ has order $3$.

> [!example] Symmetries of a square {#ex:dihedral-square}
> Let $D_4$ be the symmetry group of a square. It has four rotations and four
> reflections, so $|D_4|=8$. If $r$ is a quarter-turn and $s$ is a reflection,
> then $r^4=e$, $s^2=e$, and $srs=r^{-1}$. This is a dihedral group: the group
> records all rigid motions that return a regular polygon to itself
> [cite: dummit-foote-abstract-algebra ch.1].

> [!example] Invertible matrices {#ex:matrix-group}
> The set $GL_2(\mathbb{R})$ of real $2\times2$ matrices with nonzero
> determinant is a group under matrix multiplication [cite: judson-aata ch.11].
> The identity is the identity matrix, matrix multiplication is associative,
> and the determinant condition is exactly what guarantees an inverse matrix.

> [!example] Two near misses {#ex:group-nonexamples}
> The set of all $2\times2$ real matrices is not a group under multiplication:
> the zero matrix has no multiplicative inverse. The nonzero integers are not a
> group under multiplication: $2$ has inverse $1/2$, which is not an integer.

These examples are deliberately varied. Some groups are abelian, such as
$(\mathbb{Z},+)$ and $U(12)$. Others are not: in $S_3$, the products
$(12)(23)$ and $(23)(12)$ are different. The group axioms do not require
commutativity.

## Order And Cyclic Groups

> [!def] Order of a group {#def:group-order}
> The **order** of a finite group $G$ is its number of elements, written
> $|G|$.

> [!def] Order of an element {#def:element-order}
> If $g\in G$, the **order** of $g$ is the least positive integer $m$ such
> that $g^m=e$, when such an $m$ exists. In an additive group this condition is
> written $mg=0$.

> [!def] Cyclic group {#def:cyclic-group}
> A group $G$ is **cyclic** if some element $g\in G$ generates every element of
> $G$ by repeated use of the operation. In multiplicative notation,
> $G=\langle g\rangle=\{g^k:k\in\mathbb{Z}\}$.

For example, $\mathbb{Z}/6\mathbb{Z}$ under addition is cyclic because the
class $1$ generates all six classes. The class $2$ does not: repeated addition
of $2$ gives only $0,2,4$. The group $S_3$ is not cyclic because a cyclic group
of order $6$ would contain an element of order $6$, while the visible element
orders in $S_3$ are $1$, $2$, and $3$.

Cyclic groups are developed as a separate chapter topic in the source roster
[cite: judson-aata ch.4] [cite: pinter-book-of-abstract-algebra ch.7-11]. This
chapter introduces only enough to compute first orders and to distinguish
"generated by one element" from "finite".

## Elementary Consequences Of The Axioms

> [!thm] Identity and inverse uniqueness {#thm:identity-inverse-uniqueness}
> In a group, the identity element is unique. Also, each element has a unique
> inverse.
>
> [!proof]
> Suppose $e$ and $f$ are both two-sided identities. Since $e$ is an identity,
> $e\ast f=f$. Since $f$ is an identity, $e\ast f=e$. Hence $e=f$.
>
> Now fix $a\in G$. Suppose $b$ and $c$ are both two-sided inverses of $a$.
> Then
> $$
> b=b\ast e=b\ast(a\ast c)=(b\ast a)\ast c=e\ast c=c.
> $$
> Thus the inverse of $a$ is unique.

> [!thm] Cancellation laws {#thm:cancellation-laws}
> If $a,b,c\in G$, then $a\ast b=a\ast c$ implies $b=c$, and
> $b\ast a=c\ast a$ implies $b=c$.
>
> [!proof]
> For left cancellation, multiply the equation $a\ast b=a\ast c$ on the left
> by $a^{-1}$:
> $$
> a^{-1}\ast(a\ast b)=a^{-1}\ast(a\ast c).
> $$
> Associativity gives $(a^{-1}\ast a)\ast b=(a^{-1}\ast a)\ast c$, so
> $e\ast b=e\ast c$, and therefore $b=c$. Right cancellation is the same
> argument with $a^{-1}$ multiplied on the right.

These proofs show why the axioms are not ornamental. Identity and inverse
uniqueness make notation meaningful, and cancellation explains why equations
in groups can be solved without dividing by zero or choosing between possible
inverses.

## Working Method

1. Name the set and operation.
2. Check closure before using the operation as if it stayed in the set.
3. Use a known associative operation when possible, such as function
   composition or matrix multiplication.
4. Identify the two-sided identity.
5. Give a two-sided inverse for an arbitrary element, not just for examples.
6. If the structure fails, name the first failed axiom and stop.

## Exercises

1. Routine. Decide whether $2\mathbb{Z}$ is a group under addition. Compute
   the order of the element $6$ in this group if the order exists.
   {#exr:groups-even-integers}

2. Conceptual. Explain why the set of nonzero rational numbers is a group
   under multiplication, but the set of nonzero integers is not.
   {#exr:groups-rational-integer-contrast}

3. Proof. In a group $G$, prove that the equation $a\ast x=b$ has exactly one
   solution for each fixed $a,b\in G$.
   {#exr:groups-linear-equation}

4. Synthesis. Compare $U(12)$, $S_3$, and $D_4$ by order, commutativity, and
   whether the group is cyclic.
   {#exr:groups-compare-three}

5. Error diagnosis. A student writes: "The positive integers form a group
   under addition because addition is associative and every positive integer
   can be undone by subtracting it." Locate the first failed axiom and repair
   the claim by changing the set or the operation.
   {#exr:groups-positive-integers-error}

## Complete Solutions

1. The sum of two even integers is even, addition is associative, $0$ is even,
   and the inverse of $2k$ is $-2k$, also even. Hence $2\mathbb{Z}$ is a group
   under addition. The element $6$ has infinite order, since $m6=0$ in
   $\mathbb{Z}$ only when $m=0$, and element order requires a positive $m$.
   {#sol:groups-even-integers}

2. If $a,b\in\mathbb{Q}^{\times}$, then $ab\in\mathbb{Q}^{\times}$.
   Multiplication is associative, $1$ is the identity, and $a^{-1}=1/a$ is a
   nonzero rational number. Thus $\mathbb{Q}^{\times}$ is a group. For
   $\mathbb{Z}^{\times}$ as the nonzero integers, $2$ would need inverse
   $1/2$, which is not an integer. The inverse axiom fails.
   {#sol:groups-rational-integer-contrast}

3. The element $x=a^{-1}\ast b$ is a solution because
   $a\ast(a^{-1}\ast b)=(a\ast a^{-1})\ast b=e\ast b=b$. If $y$ is any
   solution, then $a\ast y=b=a\ast x$, so cancellation gives $y=x$. Thus the
   solution exists and is unique.
   {#sol:groups-linear-equation}

4. $U(12)=\{1,5,7,11\}$ has order $4$, is abelian, and is not cyclic because
   every nonidentity element has order $2$. $S_3$ has order $6$, is
   nonabelian, and is not cyclic. $D_4$ has order $8$, is nonabelian, and is
   not cyclic: a cyclic group is abelian, but reflections and rotations in
   $D_4$ do not commute.
   {#sol:groups-compare-three}

5. The first failed axiom is the identity axiom. The additive identity is $0$,
   but $0$ is not a positive integer. The proposed inverse also leaves the
   set: subtracting $a$ would require adding $-a$, not a positive integer.
   One repair is to use the set of all integers under addition. Another is to
   use positive rationals under multiplication, where identity $1$ and inverse
   $1/a$ both stay in the set.
   {#sol:groups-positive-integers-error}

## Replies

To the first objection: examples are essential, but they do not replace the
axioms. The axioms explain why examples as different as symmetries and units
can be handled by one proof pattern.

To the second objection: computation in $\mathbb{Z}/n\mathbb{Z}$ is useful
because it is a group computation. Naming closure, identity, and inverses is
what lets the same reasoning transfer to permutations, matrices, and
symmetries.
