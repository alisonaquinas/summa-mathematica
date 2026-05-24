---
title: Rings
status: tested
sources:
  - abstract-algebra-repo-derived §6
  - dummit-foote-abstract-algebra section 7.1
  - dummit-foote-abstract-algebra section 7.3
  - dummit-foote-abstract-algebra Part II Ch. 8
  - judson-aata Ch. 16
  - judson-aata Ch. 17
  - pinter-book-of-abstract-algebra Ch. 17
  - pinter-book-of-abstract-algebra Ch. 20
  - pinter-book-of-abstract-algebra Ch. 21
kg_deps:
  "def:ring":
    - 01-groups#def:abstract-algebra-groups
  "def:ring-with-identity":
    - def:ring
  "def:commutative-ring":
    - def:ring
  "def:unit-zero-divisor":
    - def:ring-with-identity
  "def:integral-domain-field":
    - def:unit-zero-divisor
  "def:domain-tower":
    - def:integral-domain-field
  "thm:domain-tower-implications":
    - def:domain-tower
  "def:prime-maximal-ideal":
    - def:ideal-preview
    - def:integral-domain-field
  "def:polynomial-ring":
    - def:ring
  "def:matrix-ring":
    - def:ring-with-identity
  "def:ideal-preview":
    - def:ring
  "def:abstract-algebra-rings":
    - def:ring
    - def:ring-with-identity
    - def:commutative-ring
    - def:unit-zero-divisor
    - def:integral-domain-field
    - def:domain-tower
  "thm:zero-product-with-unit":
    - def:unit-zero-divisor
  "thm:field-is-domain":
    - def:integral-domain-field
  "thm:zmodn-unit-zero-divisor-test":
    - def:unit-zero-divisor
    - def:integral-domain-field
  "thm:abstract-algebra-rings-test":
    - def:ring
    - def:unit-zero-divisor
    - def:ideal-preview
exports:
  - "def:ring"
  - "def:ring-with-identity"
  - "def:commutative-ring"
  - "def:unit-zero-divisor"
  - "def:integral-domain-field"
  - "def:domain-tower"
  - "def:prime-maximal-ideal"
  - "def:polynomial-ring"
  - "def:matrix-ring"
  - "def:ideal-preview"
  - "def:abstract-algebra-rings"
  - "thm:zero-product-with-unit"
  - "thm:field-is-domain"
  - "thm:domain-tower-implications"
  - "thm:zmodn-unit-zero-divisor-test"
  - "thm:abstract-algebra-rings-test"
  - "ex:zmod-twelve-elements"
  - "ex:matrix-noncommutative-ring"
  - "ex:polynomial-ring-check"
  - "ex:domain-tower-z-and-fx"
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Whether rings are only groups with a second operation, or whether the second
operation changes the kinds of examples, failures, and proofs that must be
checked.

## Learning Targets

- State the ring axioms and distinguish rings with identity from rings without
  identity.
- Distinguish commutative rings from noncommutative rings.
- Identify units and zero divisors in familiar rings such as
  $\mathbb{Z}$, $\mathbb{Z}/n\mathbb{Z}$, polynomial rings, and matrix rings.
- Explain why integral domains and fields are special kinds of rings.
- Place fields, Euclidean domains, PIDs, UFDs, and integral domains in the
  domain tower, with examples showing that the implications do not reverse.
- Distinguish prime ideals from maximal ideals in commutative rings with $1$.
- Use ideals as the absorption condition that prepares quotient rings.

## Prerequisites

This chapter uses the group axioms from
[[01-groups#def:abstract-algebra-groups|Groups]] only for the additive part:
$(R,+)$ must be an abelian group. Multiplication is a separate operation. It
need not have inverses, need not commute, and in some conventions need not have
an identity.

## Objections

One objection says that a ring is just an abelian group with extra notation, so
the group habits from earlier chapters should be enough. Another objection says
that the examples are confusing because $\mathbb{Z}$, $\mathbb{Z}/6\mathbb{Z}$,
$M_2(\mathbb{R})$, and $\mathbb{Q}[x]$ all count as rings but behave very
differently.

## On The Contrary

The point of a ring is exactly the interaction between addition and
multiplication. Addition gives the abelian-group background, but
distributivity, units, zero divisors, and ideals are multiplicative tests
[cite: dummit-foote-abstract-algebra section 7.1] [cite: judson-aata Ch. 16].

## I Answer That

A ring is a setting where addition is reversible but multiplication is only
partly reversible. The learner should therefore stop asking whether every
nonzero element has an inverse. That question belongs to fields. In a general
ring one asks instead: is multiplication associative, is there a $1$, does
multiplication commute, which elements are units, which nonzero products can
become $0$, and which subsets absorb multiplication from the ambient ring?

> [!def] Ring {#def:ring}
> A **ring** is a set $R$ with operations $+$ and $\cdot$ such that:
>
> 1. $(R,+)$ is an abelian group with additive identity $0$;
> 2. multiplication is associative:
>    $(ab)c=a(bc)$ for all $a,b,c\in R$;
> 3. multiplication distributes over addition on both sides:
>    $a(b+c)=ab+ac$ and $(a+b)c=ac+bc$.
>
> This definition does not by itself require a multiplicative identity or
> commutative multiplication [cite: dummit-foote-abstract-algebra section 7.1]
> [cite: judson-aata Ch. 16].

The additive inverse of $a$ is written $-a$. Multiplicative inverses are not
automatic. The ring axioms force $0a=a0=0$ and
$(-a)b=-(ab)=a(-b)$, but they do not force cancellation for multiplication.

> [!def] Ring with identity {#def:ring-with-identity}
> A ring has **identity** or is **unital** if there is an element $1\in R$ such
> that $1a=a=a1$ for every $a\in R$. The zero ring may be treated separately;
> in this chapter, when a ring with identity is used for units or fields, the
> intended case is $1\ne 0$.

> [!def] Commutative ring {#def:commutative-ring}
> A ring is **commutative** if $ab=ba$ for all $a,b\in R$. Rings of integers,
> residue classes, and polynomials over a commutative coefficient ring are
> commutative. Matrix rings $M_n(R)$ for $n\ge 2$ are generally
> noncommutative.

> [!def] Units and zero divisors {#def:unit-zero-divisor}
> Let $R$ be a ring with identity. A **unit** is an element $u\in R$ for which
> there is a $v\in R$ with $uv=vu=1$. A nonzero element $a\in R$ is a **zero
> divisor** if there is a nonzero $b\in R$ such that $ab=0$ or $ba=0$.

The same element cannot be both a unit and a zero divisor. This simple fact is
one of the first places where multiplication, not only addition, controls the
argument.

> [!thm] Units are not zero divisors {#thm:zero-product-with-unit}
> In a ring with identity, if $u$ is a unit and $ux=0$ or $xu=0$, then $x=0$.
> Hence a unit is not a zero divisor.
>
> [!proof]
> Suppose $uv=vu=1$. If $ux=0$, multiply on the left by $v$:
> $x=1x=(vu)x=v(ux)=v0=0$. If $xu=0$, multiply on the right by $v$:
> $x=x1=x(uv)=(xu)v=0v=0$. Thus no nonzero $x$ can witness that $u$ is a zero
> divisor.

> [!def] Integral domains and fields {#def:integral-domain-field}
> An **integral domain** is a commutative ring with identity $1\ne 0$ and no
> zero divisors. A **field** is a commutative ring with identity $1\ne 0$ in
> which every nonzero element is a unit [cite: judson-aata Ch. 17]
> [cite: pinter-book-of-abstract-algebra Ch. 20]
> [cite: pinter-book-of-abstract-algebra Ch. 21].

> [!thm] Every field is an integral domain {#thm:field-is-domain}
> If $F$ is a field, then $F$ has no zero divisors.
>
> [!proof]
> Let $ab=0$ in $F$ with $a\ne 0$. Since $F$ is a field, $a$ is a unit. By the
> unit theorem, $b=0$. Therefore a product in a field can be zero only when at
> least one factor is zero.

## Domain Tower

The source of many ring-theory errors is treating all domains like fields.
There is a useful hierarchy:
$$
\text{field}\Rightarrow\text{Euclidean domain}\Rightarrow
\text{PID}\Rightarrow\text{UFD}\Rightarrow\text{integral domain}.
$$
Each arrow is a theorem, and none of the arrows reverses in general.

> [!def] Domain tower {#def:domain-tower}
> Let $R$ be an integral domain.
>
> - $R$ is a **Euclidean domain** if there is a function
>   $\delta:R\setminus\{0\}\to\mathbb N$ such that division with smaller
>   remainder is possible: for $a,b\in R$ with $b\ne0$, there are
>   $q,r\in R$ with $a=qb+r$ and either $r=0$ or $\delta(r)<\delta(b)$.
> - $R$ is a **principal ideal domain** or **PID** if every ideal is generated
>   by one element.
> - $R$ is a **unique factorization domain** or **UFD** if every nonzero
>   nonunit factors into irreducibles uniquely up to associates and order.

> [!thm] Domain tower implications {#thm:domain-tower-implications}
> Every field is Euclidean, every Euclidean domain is a PID, every PID is a
> UFD, and every UFD is an integral domain
> [cite: dummit-foote-abstract-algebra Part II Ch. 8].
>
> [!proof]
> A field is Euclidean by taking every nonzero element to have the same norm:
> divide by $b$ exactly, with remainder $0$. In a Euclidean domain, the
> least-norm nonzero element of a nonzero ideal generates the ideal by the
> same division argument used later for $F[x]$. In a PID, gcds and Bezout
> identities are controlled by principal ideals, and the standard ascending
> divisor argument gives unique factorization. A UFD is already an integral
> domain by definition.

> [!example] Locating $\mathbb Z$ and $F[x]$ in the tower {#ex:domain-tower-z-and-fx}
> **Problem.** Place $\mathbb Z$, $\mathbb Q$, and $\mathbb Q[x]$ in the
> domain tower.
> **Setup.** Use absolute value on $\mathbb Z$ and degree on $\mathbb Q[x]$.
> **Steps.**
> 1. $\mathbb Q$ is a field, hence Euclidean, PID, UFD, and domain.
> 2. $\mathbb Z$ is Euclidean by integer division, hence PID and UFD, but not a field.
> 3. $\mathbb Q[x]$ is Euclidean by polynomial division, hence PID and UFD, but not a field.
> **Answer.** All three are domains. Only $\mathbb Q$ is a field.
> **Check.** The examples show that "PID" does not imply "field":
> $\mathbb Z$ and $\mathbb Q[x]$ are PIDs with nonzero nonunits.

## Basic Ring Examples

The ring $\mathbb{Z}$ is commutative and unital. Its only units are $1$ and
$-1$, and it has no zero divisors. Thus $\mathbb{Z}$ is an integral domain,
but not a field because $2$ has no inverse in $\mathbb{Z}$.

The residue ring $\mathbb{Z}/n\mathbb{Z}$ has elements
$\overline{0},\ldots,\overline{n-1}$ with addition and multiplication modulo
$n$. It is commutative and unital. Its behavior depends on the factorization
of $n$.

> [!thm] Unit and zero-divisor test modulo n {#thm:zmodn-unit-zero-divisor-test}
> In $\mathbb{Z}/n\mathbb{Z}$, the class $\overline{a}$ is a unit exactly when
> $\gcd(a,n)=1$. If $1<\gcd(a,n)<n$, then $\overline{a}$ is a nonzero zero
> divisor. Consequently $\mathbb{Z}/n\mathbb{Z}$ is a field exactly when $n$
> is prime.
>
> [!proof]
> If $\gcd(a,n)=1$, Bezout gives integers $s,t$ with $sa+tn=1$. Modulo $n$,
> this says $\overline{s}\,\overline{a}=\overline{1}$, so $\overline{a}$ is a
> unit. Conversely, if $\overline{b}\,\overline{a}=\overline{1}$, then
> $ab-1$ is divisible by $n$, so any common divisor of $a$ and $n$ divides
> $1$. Thus $\gcd(a,n)=1$.
>
> If $d=\gcd(a,n)$ satisfies $1<d<n$, write $a=da'$ and $n=dn'$. Then
> $\overline{a}\,\overline{n'}=\overline{dn'a'}=\overline{na'}=\overline{0}$,
> while both factors are nonzero modulo $n$. Hence $\overline{a}$ is a zero
> divisor. If $n$ is prime, every nonzero class is relatively prime to $n$ and
> is therefore a unit. If $n$ is composite, a proper divisor of $n$ gives a
> nonzero zero divisor, so the ring is not a field.

> [!example] Units and zero divisors modulo twelve {#ex:zmod-twelve-elements}
> **Problem.** Classify $\overline{5}$, $\overline{8}$, and $\overline{9}$ in
> $\mathbb{Z}/12\mathbb{Z}$ as units or zero divisors.
> **Setup.** Use the gcd test with $n=12$.
> **Steps.**
> 1. $\gcd(5,12)=1$, so $\overline{5}$ is a unit.
> 2. $\gcd(8,12)=4$, so $\overline{8}$ is a zero divisor; indeed $\overline{8}\,\overline{3}=\overline{0}$.
> 3. $\gcd(9,12)=3$, so $\overline{9}$ is a zero divisor; indeed $\overline{9}\,\overline{4}=\overline{0}$.
> **Answer.** $\overline{5}$ is a unit; $\overline{8}$ and $\overline{9}$ are
> zero divisors.
> **Check.** The classifications do not depend on additive inverses. They use
> multiplication modulo $12$.

> [!def] Polynomial ring {#def:polynomial-ring}
> If $R$ is a ring, the **polynomial ring** $R[x]$ consists of expressions
> $a_0+a_1x+\cdots+a_mx^m$ with coefficients in $R$, added coefficientwise
> and multiplied by distributing terms. If $R$ is commutative with identity,
> then $R[x]$ is also a commutative ring with identity [cite: judson-aata
> Ch. 17] [cite: pinter-book-of-abstract-algebra Ch. 23].

> [!example] Checking a polynomial ring {#ex:polynomial-ring-check}
> **Problem.** Decide whether $\mathbb{F}_5[x]$ is a field, an integral
> domain, both, or neither.
> **Setup.** $\mathbb{F}_5$ is a field. Polynomial multiplication over a field
> has no zero divisors, but most nonzero polynomials have no polynomial
> inverse.
> **Steps.**
> 1. Since $\mathbb{F}_5$ is a field, $\mathbb{F}_5[x]$ is an integral domain.
> 2. The nonzero polynomial $x$ has no inverse in $\mathbb{F}_5[x]$ because a product $xg(x)$ has degree at least $1$ when $g(x)\ne 0$.
> 3. Therefore not every nonzero element is a unit.
> **Answer.** $\mathbb{F}_5[x]$ is an integral domain but not a field.
> **Check.** The answer separates the no-zero-divisor condition from the
> stronger all-nonzero-elements-are-units condition.

> [!def] Matrix ring {#def:matrix-ring}
> For a ring $R$ with identity, $M_n(R)$ is the ring of $n\times n$ matrices
> with entries in $R$, using matrix addition and matrix multiplication. For
> $n\ge 2$, this ring is usually noncommutative and has zero divisors even
> when $R$ is a field.

> [!example] Matrix multiplication need not commute {#ex:matrix-noncommutative-ring}
> **Problem.** Show that $M_2(\mathbb{R})$ is not commutative.
> **Setup.** Use two elementary matrices:
> $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ and
> $B=\begin{pmatrix}0&0\\1&0\end{pmatrix}$.
> **Steps.**
> 1. Compute $AB=\begin{pmatrix}1&0\\0&0\end{pmatrix}$.
> 2. Compute $BA=\begin{pmatrix}0&0\\0&1\end{pmatrix}$.
> 3. These products are not equal.
> **Answer.** $M_2(\mathbb{R})$ is a ring with identity, but it is not
> commutative.
> **Check.** The example uses the ring multiplication, not entrywise
> multiplication.

## Ideals As Ring-Native Subsets

Subgroups are not enough for quotient rings. Multiplication must also respect
the subset used for quotienting.

> [!def] Ideal preview {#def:ideal-preview}
> Let $R$ be a ring. A two-sided **ideal** is an additive subgroup $I\subseteq R$
> such that $ri\in I$ and $ir\in I$ for all $r\in R$ and $i\in I$
> [cite: dummit-foote-abstract-algebra section 7.3] [cite: judson-aata
> Ch. 16].

In $\mathbb{Z}$, the even integers $2\mathbb{Z}$ form an ideal: adding even
integers stays even, and multiplying an even integer by any integer stays
even. In $\mathbb{Q}$, the subset $\mathbb{Z}$ is a subring but not an ideal,
because $(1/2)\cdot 1$ is not in $\mathbb{Z}$. This is the ring-native test
that the next chapter uses to build quotient rings.

> [!def] Prime and maximal ideals {#def:prime-maximal-ideal}
> In a commutative ring with identity, a proper ideal $P$ is **prime** if
> $ab\in P$ implies $a\in P$ or $b\in P$. Equivalently, $R/P$ is an integral
> domain. A proper ideal $M$ is **maximal** if there is no ideal strictly
> between $M$ and $R$. Equivalently, $R/M$ is a field.

Every maximal ideal is prime because every field is a domain. The converse can
fail: $(0)$ is prime in $\mathbb Z$ because $\mathbb Z$ is a domain, but it is
not maximal because $\mathbb Z/(0)\cong\mathbb Z$ is not a field. In
$\mathbb Z$, the ideal $(p)$ is maximal exactly when $p$ is prime, since
$\mathbb Z/(p)\cong\mathbb F_p$.

> [!def] Rings chapter anchor {#def:abstract-algebra-rings}
> In this chapter, **rings** means the two-operation structures controlled by
> ring axioms, identity and commutativity choices, units, zero divisors,
> integral domains, fields, the domain tower, prime/maximal ideals, standard
> examples, and the ideal absorption condition.

> [!thm] Ring-work test {#thm:abstract-algebra-rings-test}
> A first ring solution is complete when it names the ambient ring, states
> whether identity and commutativity are being assumed, uses ring-native
> examples or counterexamples, and verifies the relevant condition: ring
> axioms, unit equation, zero-divisor equation, domain/field condition, or
> ideal absorption.

### Working Method

1. Name the ring and both operations.
2. State whether a multiplicative identity is present.
3. State whether multiplication is commutative.
4. For an element, test unit first by looking for a two-sided inverse.
5. Test zero divisor by producing a nonzero annihilating partner.
6. Classify domains and fields only after commutativity, identity, and zero
   divisors or units are checked.
7. Locate domains in the tower only after checking the required theorem:
   Euclidean division, principal ideals, or unique factorization.
8. For a subset intended for quotienting, check ideal absorption, not only
   closure under addition and multiplication.

## Common Failure Mode

The most common failure is importing group intuition into multiplication. In a
ring, every element has an additive inverse, but a nonzero element may fail to
have a multiplicative inverse and may even multiply a nonzero element to $0$.
The repair is to write the exact multiplicative test before classifying the
element or ring.

## Exercises

**Exercise 1 {#exr:ring-classify-basic}.** Classify each ring as commutative or
noncommutative, with identity or without identity, and domain/field/neither:
$\mathbb{Z}$, $\mathbb{Z}/7\mathbb{Z}$, $\mathbb{Z}/10\mathbb{Z}$, and
$M_2(\mathbb{R})$.

**Exercise 2 {#exr:zmod-twelve-units-zero-divisors}.** List all units and all
nonzero zero divisors in $\mathbb{Z}/12\mathbb{Z}$.

**Exercise 3 {#exr:unit-not-zero-divisor-proof}.** Prove that a unit in a ring
with identity cannot be a left or right zero divisor.

**Exercise 4 {#exr:field-domain-proof}.** Prove directly that every field is an
integral domain.

**Exercise 5 {#exr:polynomial-domain-not-field}.** Let $F$ be a field. Explain
why $F[x]$ is an integral domain but not a field.

**Exercise 6 {#exr:matrix-ring-zero-divisor}.** In $M_2(\mathbb{R})$, find two
nonzero matrices whose product is the zero matrix. Explain why this does not
contradict the fact that $\mathbb{R}$ is a field.

**Exercise 7 {#exr:ideal-vs-subring}.** Decide whether $2\mathbb{Z}$ is an
ideal of $\mathbb{Z}$ and whether $\mathbb{Z}$ is an ideal of $\mathbb{Q}$.

**Exercise 8 {#exr:ring-error-diagnosis}.** A student says:
"$\overline{4}$ in $\mathbb{Z}/12\mathbb{Z}$ has additive inverse
$\overline{8}$, so it is a unit." Diagnose the error and give the correct
classification.

**Exercise 9 {#exr:domain-tower-placement}.** Place $\mathbb Q$,
$\mathbb Z$, and $\mathbb Q[x]$ as far up the domain tower as possible. Which
of them are fields?

**Exercise 10 {#exr:prime-maximal-z}.** In $\mathbb Z$, decide whether
$(0)$, $(6)$, and $(5)$ are prime or maximal ideals.

## Complete Solutions

**Solution 1 {#sol:ring-classify-basic}.** $\mathbb{Z}$ is commutative with
identity, an integral domain, and not a field because only $\pm 1$ are units.
$\mathbb{Z}/7\mathbb{Z}$ is commutative with identity and is a field, hence an
integral domain, because $7$ is prime. $\mathbb{Z}/10\mathbb{Z}$ is
commutative with identity but neither a domain nor a field because
$\overline{2}\,\overline{5}=\overline{0}$ with both factors nonzero.
$M_2(\mathbb{R})$ has identity but is noncommutative and not a domain or field;
for instance nonzero singular matrices can multiply to $0$.

**Solution 2 {#sol:zmod-twelve-units-zero-divisors}.** The units are the classes
relatively prime to $12$:
$$
\overline{1},\overline{5},\overline{7},\overline{11}.
$$
The nonzero zero divisors are the nonzero nonunits:
$$
\overline{2},\overline{3},\overline{4},\overline{6},
\overline{8},\overline{9},\overline{10}.
$$
For example $\overline{2}\,\overline{6}=\overline{0}$,
$\overline{3}\,\overline{4}=\overline{0}$, and every listed element has
$1<\gcd(a,12)<12$ except $\overline{6}$, where $\gcd(6,12)=6$ still gives
$\overline{6}\,\overline{2}=\overline{0}$.

**Solution 3 {#sol:unit-not-zero-divisor-proof}.** Let $u$ be a unit with
inverse $v$. If $ux=0$, then $x=(vu)x=v(ux)=0$. If $xu=0$, then
$x=x(uv)=(xu)v=0$. Thus no nonzero $x$ can be killed by multiplication by
$u$ on either side.

**Solution 4 {#sol:field-domain-proof}.** Let $F$ be a field and suppose
$ab=0$. If $a=0$, there is nothing to prove. If $a\ne 0$, then $a^{-1}$ exists,
so $b=1b=(a^{-1}a)b=a^{-1}(ab)=a^{-1}0=0$. Hence one factor is zero, so $F$
has no zero divisors and is an integral domain.

**Solution 5 {#sol:polynomial-domain-not-field}.** If $f(x),g(x)\in F[x]$ are
nonzero, then their leading coefficients multiply to a nonzero element of
$F$, so $f(x)g(x)\ne 0$. Thus $F[x]$ has no zero divisors. It is not a field
because $x$ has no inverse in $F[x]$: if $xg(x)=1$, then the left side has
positive degree unless $g=0$, and $g=0$ gives $0$, not $1$.

**Solution 6 {#sol:matrix-ring-zero-divisor}.** Let
$$
A=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
B=\begin{pmatrix}0&0\\0&1\end{pmatrix}.
$$
Both are nonzero, but $AB$ is the zero matrix. This does not contradict
$\mathbb{R}$ being a field because the matrix ring $M_2(\mathbb{R})$ is not
the field $\mathbb{R}$; its multiplication has new zero divisors.

**Solution 7 {#sol:ideal-vs-subring}.** $2\mathbb{Z}$ is an ideal of
$\mathbb{Z}$ because it is closed under addition and additive inverses, and
$n(2k)=2(nk)\in 2\mathbb{Z}$ for all integers $n,k$. The subset
$\mathbb{Z}\subseteq \mathbb{Q}$ is not an ideal of $\mathbb{Q}$ because
$(1/2)\cdot 1=1/2$ is not an integer.

**Solution 8 {#sol:ring-error-diagnosis}.** The student used the additive
inverse test instead of the multiplicative inverse test. It is true that
$\overline{4}+\overline{8}=\overline{0}$, but a unit must multiply with some
class to give $\overline{1}$. Since $\gcd(4,12)=4$, $\overline{4}$ is not a
unit. It is a zero divisor because
$\overline{4}\,\overline{3}=\overline{0}$ with $\overline{3}\ne\overline{0}$.

**Solution 9 {#sol:domain-tower-placement}.** $\mathbb Q$ is a field, hence
Euclidean, PID, UFD, and domain. The ring $\mathbb Z$ is Euclidean by integer
division, hence PID and UFD, but it is not a field because $2$ is not a unit.
The ring $\mathbb Q[x]$ is Euclidean by polynomial division, hence PID and
UFD, but it is not a field because $x$ is not a unit.

**Solution 10 {#sol:prime-maximal-z}.** The ideal $(0)$ is prime because
$\mathbb Z/(0)\cong\mathbb Z$ is a domain, but it is not maximal because
$\mathbb Z$ is not a field. The ideal $(6)$ is not prime because
$2\cdot3\in(6)$ while neither $2$ nor $3$ lies in $(6)$; hence it is not
maximal. The ideal $(5)$ is maximal because
$\mathbb Z/(5)\cong\mathbb F_5$ is a field, and therefore it is also prime.

## Replies

To the first objection: rings use the additive group, but the ring-specific
work begins when multiplication is tested. Units, zero divisors, and ideals do
not reduce to group calculations.

To the second objection: the variety of examples is the lesson. The integers
show a domain that is not a field; $\mathbb{Z}/n\mathbb{Z}$ shows how
factorization creates units and zero divisors; polynomial rings separate
domains from fields; matrix rings show why commutativity cannot be assumed.
