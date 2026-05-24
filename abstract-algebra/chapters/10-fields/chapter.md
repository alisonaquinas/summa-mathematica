---
title: Fields
status: tested
sources:
  - abstract-algebra-repo-derived source note
  - dummit-foote-abstract-algebra Part II Ch. 7 and Part IV Ch. 13
  - judson-aata Ch. 16, Ch. 18, Ch. 21, and Ch. 22
  - pinter-book-of-abstract-algebra Ch. 21 and Ch. 23-27
kg_deps:
  def:field:
    - 06-rings#def:ring-with-identity
    - 06-rings#def:commutative-ring
    - 06-rings#def:unit-zero-divisor
  def:characteristic-prime-field:
    - def:field
  prop:field-characteristic-prime:
    - def:characteristic-prime-field
    - 06-rings#def:integral-domain-field
  def:field-of-fractions:
    - 06-rings#def:integral-domain-field
  thm:field-of-fractions-construction:
    - def:field-of-fractions
  thm:irreducible-quotient-field:
    - 08-polynomial-rings#def:irreducible-polynomial
    - 07-ideals-and-quotients#def:quotient-ring
    - 08-polynomial-rings#thm:fx-euclidean-pid
  def:finite-field:
    - def:field
    - def:characteristic-prime-field
  prop:finite-field-size-construction:
    - def:finite-field
    - thm:irreducible-quotient-field
  def:abstract-algebra-fields:
    - def:field
    - def:field-of-fractions
    - thm:irreducible-quotient-field
    - def:finite-field
  thm:abstract-algebra-fields-test:
    - prop:field-characteristic-prime
    - thm:field-of-fractions-construction
    - prop:finite-field-size-construction
exports:
  - def:field
  - def:characteristic-prime-field
  - prop:field-characteristic-prime
  - def:field-of-fractions
  - thm:field-of-fractions-construction
  - thm:irreducible-quotient-field
  - def:finite-field
  - prop:finite-field-size-construction
  - def:abstract-algebra-fields
  - thm:abstract-algebra-fields-test
  - ex:field-domain-classification
  - ex:fraction-field-f3t
  - ex:f2-quadratic-field
  - ex:reducible-quotient-failure
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Whether a field should be treated merely as a ring where division works, or as
the base object from which fractions, finite arithmetic, and first field
extensions are built.

## Learning Targets

- Distinguish fields from integral domains and from rings with zero divisors.
- Compute characteristic and identify the prime field.
- Construct the field of fractions of an integral domain.
- Build fields of the form $F[x]/(f)$ only when $f$ is irreducible.
- Use quotient examples over finite fields as entry points to field extensions.
- Diagnose false field claims caused by missing inverses or reducible
  quotient polynomials.

## Prerequisites

This chapter uses rings, units, zero divisors, and integral domains from
[[06-rings#def:integral-domain-field|Rings]], quotient rings from
[[07-ideals-and-quotients#def:quotient-ring|Ideals and Quotients]], and
irreducible polynomials in $F[x]$ from
[[08-polynomial-rings#def:irreducible-polynomial|Polynomial Rings]].
Unless stated otherwise, rings are commutative and have identity.

## Objections

One objection says that fields need little separate treatment because the rule
"divide by nonzero elements" is enough. Another says that quotient fields such
as $F[x]/(f)$ can be formed from any polynomial, since a quotient ring already
has addition and multiplication.

## On The Contrary

Division by every nonzero element is a structural condition, not a notation
choice. In polynomial quotients, the condition is exactly the irreducibility of
the quotient polynomial: $F[x]/(f)$ is a field only when $(f)$ is maximal, and
in $F[x]$ this is equivalent to $f$ being irreducible
[cite: judson-aata Ch. 17 and Ch. 21]
[cite: dummit-foote-abstract-algebra Part II Ch. 7 and Part IV Ch. 13].

## Main Answer

> [!def] Field {#def:field}
> A field is a commutative ring $F$ with $1\ne 0$ in which every nonzero
> element has a multiplicative inverse. Thus $F^\times=F\setminus\{0\}$ is an
> abelian group under multiplication, while $F$ itself is an abelian group
> under addition [cite: judson-aata Ch. 16 and Ch. 21]
> [cite: pinter-book-of-abstract-algebra Ch. 21].

Every field is an integral domain. If $ab=0$ and $a\ne 0$, then multiplying by
$a^{-1}$ gives $b=0$. The converse is false for infinite domains:
$\mathbb{Z}$ has no zero divisors but $2$ has no inverse in $\mathbb{Z}$.
For finite domains, however, the converse becomes true.

> [!example] Classifying fields and domains {#ex:field-domain-classification}
> **Problem.** Decide which of
> $\mathbb{Z}/9\mathbb{Z}$, $\mathbb{Z}/11\mathbb{Z}$, and
> $\mathbb{Q}[x]/(x^2)$ are fields.
> **Setup.** A field has no zero divisors and every nonzero element must be a
> unit.
> **Steps.**
> 1. In $\mathbb{Z}/9\mathbb{Z}$, the nonzero classes $3$ and $6$ multiply to $0$.
> 2. In $\mathbb{Z}/11\mathbb{Z}$, every nonzero class has an inverse because $11$ is prime.
> 3. In $\mathbb{Q}[x]/(x^2)$, the class $\alpha=x+(x^2)$ is nonzero but $\alpha^2=0$.
> **Answer.** Only $\mathbb{Z}/11\mathbb{Z}$ is a field.
> **Check.** The failures are structural: zero divisors prevent inverses for
> all nonzero elements.

### Characteristic And Prime Fields

> [!def] Characteristic and prime field {#def:characteristic-prime-field}
> Let $R$ be a ring with identity. The characteristic of $R$ is the least
> positive integer $n$ such that $n\cdot 1_R=0$, if such an $n$ exists; if no
> such $n$ exists, the characteristic is $0$. In a field $F$, the subfield
> generated by $1_F$ is called the prime field of $F$
> [cite: judson-aata Ch. 16 and Ch. 22]
> [cite: pinter-book-of-abstract-algebra Ch. 21].

Characteristic measures repeated addition of the multiplicative identity, not
the number of elements. A field of characteristic $0$ contains copies of all
integers and hence a copy of $\mathbb{Q}$. A field of characteristic $p$
contains a copy of $\mathbb{F}_p=\mathbb{Z}/p\mathbb{Z}$.

> [!prop] Field characteristic is zero or prime {#prop:field-characteristic-prime}
> If $F$ is a field, then $\operatorname{char} F$ is either $0$ or a prime
> number. Its prime field is isomorphic to $\mathbb{Q}$ in characteristic $0$
> and to $\mathbb{F}_p$ in characteristic $p$.
> [!proof]
> Suppose $\operatorname{char} F=n>0$. If $n=ab$ with $1<a,b<n$, then
> $(a\cdot 1_F)(b\cdot 1_F)=n\cdot 1_F=0$. Minimality of $n$ makes both
> factors nonzero, contradicting the fact that a field has no zero divisors.
> Hence $n$ is prime. The map $\mathbb{Z}\to F$, $m\mapsto m\cdot 1_F$, has
> kernel $(0)$ in characteristic $0$ and kernel $(p)$ in characteristic $p$.
> In the first case the embedded copy of $\mathbb{Z}$ extends to
> $\mathbb{Q}$ by inverses; in the second case the image is
> $\mathbb{F}_p$.

### Fields Of Fractions

Integral domains may lack division, but they have enough cancellation to be
embedded into a field by adding formal quotients.

> [!def] Field of fractions {#def:field-of-fractions}
> For an integral domain $D$, the field of fractions $\operatorname{Frac}(D)$
> is built from pairs $(a,b)$ with $a,b\in D$ and $b\ne 0$, where
> $(a,b)\sim(c,d)$ when $ad=bc$. The class of $(a,b)$ is written $a/b$
> [cite: judson-aata Ch. 18] [cite: pinter-book-of-abstract-algebra Ch. 21].

The domain hypothesis matters. Without cancellation, the relation on pairs and
the inverse rule can fail to produce a field.

> [!thm] Field of fractions construction {#thm:field-of-fractions-construction}
> Every integral domain $D$ embeds in a field $\operatorname{Frac}(D)$ by
> $a\mapsto a/1$. Each element of $\operatorname{Frac}(D)$ is $a/b$ with
> $b\ne 0$, and any embedding of $D$ into a field factors through this
> fraction field [cite: judson-aata Ch. 18].
> [!proof]
> Addition and multiplication are defined by
> $a/b+c/d=(ad+bc)/(bd)$ and $(a/b)(c/d)=ac/bd$. Since $D$ has no zero
> divisors, $bd\ne 0$ when $b,d\ne 0$, so the operations remain defined.
> If the class $a/b$ is nonzero, then $a\ne 0$, so it has inverse $b/a$.
> The map $a\mapsto a/1$ preserves both operations. If $D$ sits inside a
> field $E$, then $a/b$ must map to $a b^{-1}$, so the factor map is forced
> and is well-defined by
> $ad=bc$.

> [!example] A rational function field in characteristic three {#ex:fraction-field-f3t}
> **Problem.** Describe the fraction field of $\mathbb{F}_3[t]$ and invert
> $t+1$ in it.
> **Setup.** $\mathbb{F}_3[t]$ is an integral domain, so its fractions form
> $\mathbb{F}_3(t)$.
> **Steps.**
> 1. Elements look like $a(t)/b(t)$ with $b(t)\ne 0$.
> 2. The embedded polynomial $t+1$ is $(t+1)/1$.
> 3. Its inverse is $1/(t+1)$.
> **Answer.** $\operatorname{Frac}(\mathbb{F}_3[t])=\mathbb{F}_3(t)$, and
> $(t+1)^{-1}=1/(t+1)$.
> **Check.** $(t+1)\cdot 1/(t+1)=1$ in the fraction field.

### Quotients By Irreducible Polynomials

The quotient-ring construction becomes a field construction only after a
maximal-ideal test. For one-variable polynomials over a field, irreducibility
is the practical form of that test.

> [!thm] Irreducible quotient field test {#thm:irreducible-quotient-field}
> Let $F$ be a field and let $f\in F[x]$ be nonconstant. Then
> $F[x]/(f)$ is a field if and only if $f$ is irreducible in $F[x]$
> [cite: judson-aata Ch. 17 and Ch. 21]
> [cite: pinter-book-of-abstract-algebra Ch. 23-27].
> [!proof]
> Since $F[x]$ is a principal ideal domain, the ideals containing $(f)$
> correspond to divisors of $f$. If $f$ is irreducible, no proper nonzero
> divisor gives an intermediate ideal between $(f)$ and $F[x]$, so $(f)$ is
> maximal and the quotient is a field. If $f=gh$ with both $g,h$ of positive
> degree, then the nonzero classes of $g$ and $h$ multiply to zero in
> $F[x]/(f)$. The quotient then has zero divisors and cannot be a field.

> [!example] A four element quotient field {#ex:f2-quadratic-field}
> **Problem.** Construct a field with four elements from
> $\mathbb{F}_2[x]/(x^2+x+1)$.
> **Setup.** The polynomial $x^2+x+1$ has no root in $\mathbb{F}_2$, so this
> quadratic is irreducible.
> **Steps.**
> 1. Let $\alpha=x+(x^2+x+1)$.
> 2. The relation $x^2+x+1=0$ becomes $\alpha^2=\alpha+1$.
> 3. Every class has a unique representative $a+b\alpha$ with $a,b\in\mathbb{F}_2$.
> **Answer.** The four elements are $0,1,\alpha,\alpha+1$. The nonzero
> elements have inverses: $\alpha^{-1}=\alpha+1$ and
> $(\alpha+1)^{-1}=\alpha$.
> **Check.** $\alpha(\alpha+1)=\alpha^2+\alpha=(\alpha+1)+\alpha=1$.

This example is also the first field-extension pattern. The quotient contains
the image of $\mathbb{F}_2$ and a new element $\alpha$ satisfying the relation
$\alpha^2+\alpha+1=0$. The next chapter develops such containments
$F\subseteq E$ as field extensions.

> [!example] Reducible quotient failure {#ex:reducible-quotient-failure}
> **Problem.** Decide whether $\mathbb{Q}[x]/(x^2-1)$ is a field.
> **Setup.** The polynomial $x^2-1=(x-1)(x+1)$ is reducible in
> $\mathbb{Q}[x]$.
> **Steps.**
> 1. Let $\beta=x+(x^2-1)$.
> 2. Then $(\beta-1)(\beta+1)=\beta^2-1=0$ in the quotient.
> 3. Neither $\beta-1$ nor $\beta+1$ is the zero class.
> **Answer.** The quotient is not a field.
> **Check.** A field cannot contain two nonzero elements whose product is
> zero.

### Finite Fields

> [!def] Finite field {#def:finite-field}
> A finite field is a field with finitely many elements. The prime examples
> are $\mathbb{F}_p=\mathbb{Z}/p\mathbb{Z}$ for primes $p$. Finite fields are
> also called Galois fields [cite: judson-aata Ch. 22].

Finite fields combine the characteristic theorem with finite-dimensional
linear algebra over the prime field. The full classification proves that, up
to isomorphism, there is one finite field of order $p^n$ for each prime $p$
and positive integer $n$; this chapter only needs the size rule and the
quotient construction.

> [!prop] Finite field size and quotient construction {#prop:finite-field-size-construction}
> If $K$ is a finite field, then $|K|=p^n$ for some prime $p$ and positive
> integer $n$. Conversely, if $f\in\mathbb{F}_p[x]$ is irreducible of degree
> $n$, then $\mathbb{F}_p[x]/(f)$ is a field with $p^n$ elements
> [cite: judson-aata Ch. 22].
> [!proof]
> The characteristic of $K$ is a prime $p$, so $K$ contains the prime field
> $\mathbb{F}_p$. As a finite-dimensional vector space over $\mathbb{F}_p$,
> say of dimension $n$, it has $p^n$ elements. For the quotient construction,
> irreducibility makes $\mathbb{F}_p[x]/(f)$ a field by the preceding test.
> Each class has a unique remainder of degree less than $n$, giving
> $p^n$ possible coefficient lists.

> [!def] Fields chapter anchor {#def:abstract-algebra-fields}
> Field work is the study of commutative rings in which all nonzero elements
> are invertible, together with the characteristic, prime subfield, fraction
> field, finite-field, and irreducible-polynomial quotient constructions that
> make division legitimate.

> [!thm] Fields work test {#thm:abstract-algebra-fields-test}
> A solution in this chapter is complete only when it states the candidate
> field, checks inverses or the theorem that supplies them, identifies the
> characteristic and prime field when relevant, and verifies that any quotient
> construction uses an irreducible polynomial.
> [!proof]
> The field axioms require inverses for every nonzero element. The
> characteristic and prime field record the embedded arithmetic. Fraction
> fields require an integral domain so denominators can be cancelled.
> Polynomial quotients require irreducibility because reducible polynomials
> produce zero divisors. These checks are exactly the hypotheses under which
> the chapter constructions preserve field structure.

## Common Failure Modes

- Calling an integral domain a field without finding inverses or invoking the
  finite-domain theorem.
- Computing characteristic from the number of elements without checking the
  additive order of $1$.
- Forming $F[x]/(f)$ and assuming it is a field before testing irreducibility.
- Forgetting that a finite field of characteristic $p$ is a vector space over
  $\mathbb{F}_p$.

## Exercises

**Exercise 1 {#exr:classify-basic-fields}.** Decide which of
$\mathbb{Z}/8\mathbb{Z}$, $\mathbb{Z}/13\mathbb{Z}$,
$\mathbb{Q}[x]/(x^2+1)$, and $\mathbb{Q}[x]/(x^2)$ are fields.

**Exercise 2 {#exr:characteristic-prime-field}.** Find the characteristic and
prime field of $\mathbb{Q}$, $\mathbb{F}_7$, and
$\mathbb{F}_2[x]/(x^2+x+1)$.

**Exercise 3 {#exr:fraction-field-finite-polynomial}.** Let
$D=\mathbb{F}_5[t]$. Describe $\operatorname{Frac}(D)$ and compute the inverse
of $2t+1$ in it.

**Exercise 4 {#exr:build-f4-quotient}.** In
$K=\mathbb{F}_2[x]/(x^2+x+1)$, write the multiplication table for the nonzero
elements $1,\alpha,\alpha+1$, where $\alpha=x+(x^2+x+1)$.

**Exercise 5 {#exr:finite-domain-field-proof}.** Prove that every finite
integral domain is a field.

**Exercise 6 {#exr:irreducible-quotient-proof}.** Prove directly that
$\mathbb{F}_3[x]/(x^2+1)$ is a field and list its nine elements.

**Exercise 7 {#exr:synthesize-f9-computation}.** In the field
$\mathbb{F}_3[u]/(u^2+1)$, compute $(u+1)^2$ and $(u+1)^{-1}$.

**Exercise 8 {#exr:quotient-field-error}.** A student says:
"Every quotient $F[x]/(f)$ is a field because $F$ is a field." Diagnose the
error using $F=\mathbb{Q}$ and $f=x^2-1$.

## Solutions

**Solution 1 {#sol:classify-basic-fields}.** $\mathbb{Z}/8\mathbb{Z}$ is not
a field because $2\cdot 4=0$ with both factors nonzero.
$\mathbb{Z}/13\mathbb{Z}$ is a field because $13$ is prime.
$\mathbb{Q}[x]/(x^2+1)$ is a field because $x^2+1$ is irreducible over
$\mathbb{Q}$. $\mathbb{Q}[x]/(x^2)$ is not a field because the class of $x$ is
nonzero and squares to $0$.

**Solution 2 {#sol:characteristic-prime-field}.** $\mathbb{Q}$ has
characteristic $0$ and prime field $\mathbb{Q}$. $\mathbb{F}_7$ has
characteristic $7$ and prime field $\mathbb{F}_7$.
$\mathbb{F}_2[x]/(x^2+x+1)$ has characteristic $2$ because it contains
$\mathbb{F}_2$ and $1+1=0$; its prime field is $\mathbb{F}_2$.

**Solution 3 {#sol:fraction-field-finite-polynomial}.** Since
$\mathbb{F}_5[t]$ is an integral domain,
$\operatorname{Frac}(D)=\mathbb{F}_5(t)$, the field of rational functions in
$t$ with coefficients in $\mathbb{F}_5$. The inverse of $2t+1$ is
$1/(2t+1)$.

**Solution 4 {#sol:build-f4-quotient}.** The relation is
$\alpha^2=\alpha+1$. Thus $1$ multiplies trivially,
$\alpha\cdot\alpha=\alpha+1$,
$\alpha(\alpha+1)=\alpha^2+\alpha=1$, and
$(\alpha+1)^2=\alpha^2+1=\alpha$. The nonzero elements form a cyclic group:
$\alpha^1=\alpha$, $\alpha^2=\alpha+1$, $\alpha^3=1$.

**Solution 5 {#sol:finite-domain-field-proof}.** Let $D$ be a finite integral
domain and let $a\ne 0$. The map $m_a:D\to D$ given by $x\mapsto ax$ is
injective: if $ax=ay$, then $a(x-y)=0$, so $x-y=0$ because $D$ has no zero
divisors. A finite injective map from $D$ to itself is surjective, so some
$x$ satisfies $ax=1$. Thus every nonzero $a$ has an inverse, and $D$ is a
field.

**Solution 6 {#sol:irreducible-quotient-proof}.** The polynomial $x^2+1$ has
no root in $\mathbb{F}_3$: at $0,1,2$ it takes values $1,2,2$. A quadratic
over a field is irreducible exactly when it has no root, so the quotient is a
field. Its elements are $a+b\theta$ with $a,b\in\mathbb{F}_3$, where
$\theta=x+(x^2+1)$. There are $3^2=9$ elements.

**Solution 7 {#sol:synthesize-f9-computation}.** In this quotient,
$u^2=-1=2$ in $\mathbb{F}_3$. Therefore
$(u+1)^2=u^2+2u+1=2+2u+1=2u$. For the inverse, solve
$(u+1)(a+bu)=1$. Expanding gives $(a-b)+(a+b)u=1$, so
$a-b=1$ and $a+b=0$ in $\mathbb{F}_3$. Hence $a=2$, $b=1$, and
$(u+1)^{-1}=u+2$.

**Solution 8 {#sol:quotient-field-error}.** The missing hypothesis is
irreducibility of $f$. In $\mathbb{Q}[x]$, $x^2-1=(x-1)(x+1)$ is reducible.
If $\beta=x+(x^2-1)$, then $(\beta-1)(\beta+1)=0$, while neither factor is
zero in the quotient. The quotient has zero divisors, so it is not a field.

## Replies

To the first objection: division is the defining structure, but it must be
proved or supplied by a theorem. Integral domains, finite domains, and
fraction fields show three different levels of that issue. To the second:
quotient rings exist for any ideal, but quotient fields require maximal ideals.
For $F[x]$, the usable test is irreducibility of $f$.
