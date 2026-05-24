---
title: Polynomial Rings
status: tested
sources:
  - abstract-algebra-repo-derived section 8
  - dummit-foote-abstract-algebra Part II Ch. 7-9
  - judson-aata Ch. 17 and Ch. 21
  - pinter-book-of-abstract-algebra Ch. 23-27
kg_deps:
  def:polynomial-over-ring:
    - 06-rings#def:polynomial-ring
  def:degree-leading-monic:
    - def:polynomial-over-ring
  thm:polynomial-degree-laws:
    - def:degree-leading-monic
  thm:division-algorithm-fx:
    - def:degree-leading-monic
  thm:fx-euclidean-pid:
    - thm:division-algorithm-fx
    - 07-ideals-and-quotients#def:ideal
    - 06-rings#def:domain-tower
  def:irreducible-polynomial:
    - def:polynomial-over-ring
  thm:low-degree-root-test:
    - def:irreducible-polynomial
  thm:gauss-lemma-polynomials:
    - def:irreducible-polynomial
  thm:eisenstein-criterion:
    - thm:gauss-lemma-polynomials
  thm:mod-p-reduction-criterion:
    - thm:gauss-lemma-polynomials
  ex:mod-p-inconclusive:
    - thm:mod-p-reduction-criterion
  def:abstract-algebra-polynomial-rings:
    - def:polynomial-over-ring
    - def:irreducible-polynomial
  thm:abstract-algebra-polynomial-rings-test:
    - thm:division-algorithm-fx
    - thm:fx-euclidean-pid
    - thm:eisenstein-criterion
    - thm:mod-p-reduction-criterion
exports:
  - def:polynomial-over-ring
  - def:degree-leading-monic
  - thm:polynomial-degree-laws
  - thm:division-algorithm-fx
  - thm:fx-euclidean-pid
  - def:irreducible-polynomial
  - thm:low-degree-root-test
  - thm:gauss-lemma-polynomials
  - thm:eisenstein-criterion
  - thm:mod-p-reduction-criterion
  - ex:mod-p-inconclusive
  - def:abstract-algebra-polynomial-rings
  - thm:abstract-algebra-polynomial-rings-test
  - ex:polynomial-division-q
  - ex:principal-ideal-fx
  - ex:factor-q-r-c
  - ex:finite-field-factorization
  - ex:finite-field-squarefree-factorization
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Whether polynomial rings should be treated as formal symbol manipulation, or as
rings whose division, ideals, and factorization depend on the coefficient ring.

## Learning Targets

- Construct $R[x]$ from coefficients, not from numerical input values.
- Use degree, leading coefficient, and monic normalization correctly.
- Apply the division algorithm only when the divisor's leading coefficient is a
  unit; in particular, over a field.
- Prove that $F[x]$ is Euclidean and that every ideal of $F[x]$ is principal.
- Locate $F[x]$ in the domain tower from Chapter 6: Euclidean domain, PID,
  UFD, and usually not a field.
- Test irreducibility using roots, Gauss lemma, Eisenstein, and reduction
  modulo a prime.
- Compare factorization over $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$, and
  finite fields, including finite-field workflows beyond root testing.

## Prerequisites

This chapter uses polynomial rings from [[06-rings#def:polynomial-ring|Rings]]
and ideals from [[07-ideals-and-quotients#def:ideal|Ideals and Quotients]].
Unless stated otherwise, $R$ is a commutative ring with $1$, $D$ is an integral
domain, and $F$ is a field.

## Objections

One objection says that polynomial long division is only the school algorithm,
so it should work in every coefficient ring. Another says that irreducibility is
only a list of tricks, because the same polynomial can factor differently over
different coefficient fields.

## On The Contrary

The leading coefficient must be invertible in the division step, and a factor
must have coefficients in the field or domain being used. Thus both division and
factorization are structural statements about the chosen coefficient ring
[cite: dummit-foote-abstract-algebra Part II Ch. 7-9]
[cite: judson-aata Ch. 17] [cite: pinter-book-of-abstract-algebra Ch. 23-27].

## Main Answer

> [!def] Polynomial ring over a commutative ring {#def:polynomial-over-ring}
> A polynomial over $R$ is a finite sum
> $a_0+a_1x+\cdots+a_nx^n$ with coefficients $a_i\in R$. Addition is
> coefficientwise. Multiplication is convolution:
> the coefficient of $x^k$ in $fg$ is
> $\sum_{i+j=k}a_i b_j$. The ring of all such polynomials is $R[x]$
> [cite: judson-aata Ch. 17] [cite: pinter-book-of-abstract-algebra Ch. 23].

The symbol $x$ is formal. A polynomial in $R[x]$ is not a function until a
particular evaluation map is chosen. This is why a polynomial can be zero as a
function on a finite field without being the zero polynomial; for example,
$x^2-x$ vanishes on every element of $\mathbb{F}_2$, but it is not the zero
element of $\mathbb{F}_2[x]$.

> [!def] Degree, leading coefficient, and monic polynomial {#def:degree-leading-monic}
> For a nonzero polynomial $f=a_0+\cdots+a_nx^n$ with $a_n\ne 0$, the degree
> is $\deg f=n$, the leading coefficient is $\operatorname{lc}(f)=a_n$, and
> $f$ is monic when $a_n=1$. The zero polynomial has no ordinary degree; in
> inequalities it is often handled by the convention $\deg 0=-\infty$.

> [!thm] Degree laws {#thm:polynomial-degree-laws}
> If $f,g\in R[x]$ are nonzero, then
> $\deg(f+g)\leq \max(\deg f,\deg g)$ when $f+g\ne 0$. If $D$ is an integral
> domain and $f,g\in D[x]$ are nonzero, then
> $\deg(fg)=\deg f+\deg g$.
> [!proof]
> The largest possible term in $f+g$ can only come from the largest terms of
> $f$ and $g$, and those terms may cancel. For multiplication, if
> $\operatorname{lc}(f)=a$ and $\operatorname{lc}(g)=b$, then the coefficient
> of the top term of $fg$ is $ab$. In an integral domain, $ab\ne 0$, so no
> higher-degree term can disappear [cite: dummit-foote-abstract-algebra Part II Ch. 7].

### Division

The division algorithm is the main reason that $F[x]$ behaves like the integer
ring. The integer norm is absolute value; the polynomial norm is degree.

> [!thm] Division algorithm over a field {#thm:division-algorithm-fx}
> Let $F$ be a field and let $g\in F[x]$ be nonzero. For every
> $f\in F[x]$ there are unique $q,r\in F[x]$ such that
> $f=qg+r$ and either $r=0$ or $\deg r<\deg g$
> [cite: dummit-foote-abstract-algebra Part II Ch. 9] [cite: judson-aata Ch. 17].
> [!proof]
> If $\deg f<\deg g$, take $q=0$ and $r=f$. Otherwise write the leading term
> of $f$ as $ax^m$ and the leading term of $g$ as $bx^n$. Since $F$ is a
> field, $b^{-1}$ exists, so subtract $(ab^{-1})x^{m-n}g$ from $f$. This
> cancels the leading term and lowers degree. Repeating the step must stop,
> because degree is a nonnegative integer. For uniqueness, if
> $qg+r=q'g+r'$ with both remainders of degree less than $\deg g$, then
> $(q-q')g=r'-r$. If $q\ne q'$, the left side has degree at least
> $\deg g$, while the right side has smaller degree, a contradiction.

> [!example] Polynomial division over Q {#ex:polynomial-division-q}
> **Problem.** Divide $2x^4-x^3+3x-5$ by $x^2+1$ in $\mathbb{Q}[x]$.
> **Setup.** The divisor is monic, so the field hypothesis is satisfied.
> **Steps.**
> 1. Cancel $2x^4$ by subtracting $2x^2(x^2+1)$.
> 2. Cancel the new term $-x^3$ by subtracting $-x(x^2+1)$.
> 3. Cancel the new term $-2x^2$ by subtracting $-2(x^2+1)$.
> **Answer.** The quotient is $2x^2-x-2$ and the remainder is $4x-3$.
> **Check.** $(2x^2-x-2)(x^2+1)+(4x-3)=2x^4-x^3+3x-5$.

Division can fail over a non-field. In $\mathbb{Z}[x]$, there is no quotient
and constant remainder for dividing $x$ by $2x+1$, because the leading
coefficient $2$ cannot be inverted in $\mathbb{Z}$.

### Ideals In $F[x]$

> [!thm] $F[x]$ is Euclidean, hence a PID {#thm:fx-euclidean-pid}
> For a field $F$, the degree function makes $F[x]$ a Euclidean domain.
> Consequently every ideal of $F[x]$ is principal
> [cite: dummit-foote-abstract-algebra Part II Ch. 8-9]
> [cite: judson-aata Ch. 17].
> [!proof]
> The Euclidean step is exactly the division algorithm: for nonzero $g$,
> write $f=qg+r$ with $r=0$ or $\deg r<\deg g$. For the principal-ideal
> statement, let $I$ be a nonzero ideal of $F[x]$ and choose a nonzero
> $d\in I$ of least degree. Every $f\in I$ has $f=qd+r$ with
> $\deg r<\deg d$. Since $r=f-qd\in I$, minimality forces $r=0$. Thus
> every element of $I$ is a multiple of $d$, so $I=(d)$. The zero ideal is
> $(0)$.

This theorem places $F[x]$ in the domain tower from
[[06-rings#def:domain-tower|Rings]]: it is Euclidean, therefore a PID,
therefore a UFD, therefore an integral domain. It is not usually a field. If
$F$ is any field, $x\in F[x]$ has no polynomial inverse.

> [!example] An ideal generated by two polynomials {#ex:principal-ideal-fx}
> **Problem.** Identify $(x^3+1,\;x^2-1)$ in $\mathbb{Q}[x]$.
> **Setup.** In $F[x]$, a finitely generated ideal is generated by the gcd.
> **Steps.**
> 1. Factor $x^3+1=(x+1)(x^2-x+1)$.
> 2. Factor $x^2-1=(x-1)(x+1)$.
> 3. The common monic factor of largest degree is $x+1$.
> **Answer.** $(x^3+1,\;x^2-1)=(x+1)$.
> **Check.** Both generators are multiples of $x+1$, and Euclidean
> back-substitution gives $x+1$ as a $\mathbb{Q}[x]$-linear combination.

### Irreducibility

> [!def] Irreducible polynomial over a field {#def:irreducible-polynomial}
> Let $F$ be a field. A nonconstant polynomial $f\in F[x]$ is irreducible
> over $F$ when every factorization $f=gh$ in $F[x]$ has one factor of
> degree $0$. The degree-$0$ polynomials are precisely the units of $F[x]$.
> A factorization into positive-degree factors makes $f$ reducible
> [cite: dummit-foote-abstract-algebra Part II Ch. 9]
> [cite: pinter-book-of-abstract-algebra Ch. 24-26].

Irreducibility is relative to the coefficient field. The polynomial
$x^2+1$ is reducible over $\mathbb{C}$, because it is
$(x-i)(x+i)$, but it is irreducible over $\mathbb{R}$ and over
$\mathbb{Q}$.

> [!thm] Low-degree root test {#thm:low-degree-root-test}
> Let $F$ be a field. A polynomial of degree $2$ or $3$ in $F[x]$ is
> reducible over $F$ if and only if it has a root in $F$.
> [!proof]
> A root $a$ gives a linear factor $x-a$ by division by $x-a$. Conversely,
> if a degree-$2$ or degree-$3$ polynomial factors nontrivially, one factor
> must have degree $1$, and a degree-$1$ factor gives a root.

For integer polynomials, three standard criteria move irreducibility questions
back and forth between $\mathbb{Z}[x]$, $\mathbb{Q}[x]$, and
finite fields.

> [!thm] Gauss lemma for primitive polynomials {#thm:gauss-lemma-polynomials}
> If $f\in\mathbb{Z}[x]$ is primitive, meaning its coefficients have greatest
> common divisor $1$, then $f$ is reducible in $\mathbb{Q}[x]$ if and only
> if it factors in $\mathbb{Z}[x]$ into primitive positive-degree factors
> [cite: dummit-foote-abstract-algebra Part II Ch. 9]
> [cite: pinter-book-of-abstract-algebra Ch. 24].
> [!proof]
> Clear denominators in a rational factorization and then divide out contents
> of the integer factors. The content of a product is the product of contents
> up to sign, so a factorization over $\mathbb{Q}$ can be normalized to a
> primitive factorization over $\mathbb{Z}$.

> [!thm] Eisenstein criterion {#thm:eisenstein-criterion}
> Let $f=a_nx^n+\cdots+a_0\in\mathbb{Z}[x]$. If a prime $p$ divides
> every coefficient except $a_n$, if $p\nmid a_n$, and if $p^2\nmid a_0$,
> then $f$ is irreducible over $\mathbb{Q}$
> [cite: dummit-foote-abstract-algebra Part II Ch. 9]
> [cite: pinter-book-of-abstract-algebra Ch. 25].
> [!proof]
> By Gauss lemma it is enough to rule out a primitive integer factorization
> $f=gh$ with both factors nonconstant. Since $p\mid a_0$ but $p^2\nmid a_0$,
> exactly one constant term is divisible by $p$; say $p\mid g(0)$ and
> $p\nmid h(0)$. Let $k>0$ be the first index with the coefficient of $x^k$
> in $g$ not divisible by $p$. The coefficient of $x^k$ in $gh$ is then not
> divisible by $p$, contradicting the hypothesis that every nonleading
> coefficient of $f$ is divisible by $p$.

> [!thm] Mod-$p$ reduction criterion {#thm:mod-p-reduction-criterion}
> Let $f\in\mathbb{Z}[x]$ be primitive, and let $p$ be a prime not dividing
> the leading coefficient of $f$. If the reduction $\overline{f}$ is
> irreducible in $\mathbb{F}_p[x]$, then $f$ is irreducible in
> $\mathbb{Q}[x]$ [cite: dummit-foote-abstract-algebra Part II Ch. 9].
> The converse is false: a reducible reduction gives no conclusion.
> [!proof]
> A nontrivial factorization of $f$ over $\mathbb{Q}$ would, by Gauss lemma,
> give a nontrivial primitive factorization over $\mathbb{Z}$. Reducing its
> coefficients modulo $p$ preserves positive degree because $p$ does not
> divide the leading coefficient, contradicting irreducibility of
> $\overline{f}$.

> [!example] Reducible reduction with no rational conclusion {#ex:mod-p-inconclusive}
> **Problem.** Explain why reducing $x^4+1$ modulo $2$ cannot prove
> reducibility over $\mathbb Q$.
> **Setup.** The mod-$p$ criterion works only from irreducible reduction to
> rational irreducibility.
> **Steps.**
> 1. Modulo $2$, $x^4+1=(x+1)^4$ in $\mathbb F_2[x]$, so the reduction is reducible.
> 2. A reducible reduction gives no implication back in $\mathbb Q[x]$.
> 3. The shifted polynomial $(y+1)^4+1=y^4+4y^3+6y^2+4y+2$ is Eisenstein at $2$.
> **Answer.** The modulo-$2$ computation gives no conclusion. The polynomial
> is in fact irreducible over $\mathbb Q$ by shifted Eisenstein.
> **Check.** Only irreducible reduction is a certificate in this criterion.

> [!example] Factorization over Q R C {#ex:factor-q-r-c}
> **Problem.** Compare factorizations of $h=x^4+1$.
> **Setup.** Changing coefficient field changes available factors.
> **Steps.**
> 1. Over $\mathbb{Q}$, substitute $x=y+1$: $h(y+1)=y^4+4y^3+6y^2+4y+2$, which is Eisenstein at $2$.
> 2. Over $\mathbb{R}$, use $(x^2+\sqrt{2}x+1)(x^2-\sqrt{2}x+1)$.
> 3. Over $\mathbb{C}$, use roots $e^{i(\pi/4+k\pi/2)}$ for $k=0,1,2,3$.
> **Answer.** The polynomial is irreducible over $\mathbb{Q}$, splits into
> two irreducible quadratics over $\mathbb{R}$, and splits into four linear
> factors over $\mathbb{C}$.
> **Check.** The real quadratics have discriminant $-2$, so they do not split
> over $\mathbb{R}$.

> [!example] Finite-field factorization {#ex:finite-field-factorization}
> **Problem.** Factor $x^4+x^2+1$ and test $x^3+x+1$ in $\mathbb{F}_2[x]$.
> **Setup.** In characteristic $2$, cross terms vanish when a polynomial is
> squared.
> **Steps.**
> 1. $(x^2+x+1)^2=x^4+x^2+1$ in $\mathbb{F}_2[x]$.
> 2. The cubic $x^3+x+1$ has value $1$ at $0$ and value $1$ at $1$.
> 3. A cubic over a field is reducible exactly when it has a root.
> **Answer.** $x^4+x^2+1=(x^2+x+1)^2$, while $x^3+x+1$ is irreducible in
> $\mathbb{F}_2[x]$.
> **Check.** The cubic has no root in the only two elements of $\mathbb{F}_2$.

> [!example] Squarefree finite-field factorization {#ex:finite-field-squarefree-factorization}
> **Problem.** Factor $x^4+x^3+x^2+x+1$ in $\mathbb F_2[x]$.
> **Setup.** Root testing alone is not enough for quartics; after checking
> roots, test the only monic irreducible quadratic $x^2+x+1$.
> **Steps.**
> 1. Values at $0$ and $1$ are both $1$, so there is no linear factor.
> 2. Division by $x^2+x+1$ leaves remainder $x+1$, so this quadratic is not a factor.
> 3. A reducible quartic over a field with no linear factor must split as two quadratics.
> **Answer.** $x^4+x^3+x^2+x+1$ is irreducible in $\mathbb F_2[x]$.
> **Check.** The workflow tested all possible lower-degree factors over
> $\mathbb F_2$: the two linear polynomials and the one irreducible quadratic.

> [!def] Polynomial rings chapter anchor {#def:abstract-algebra-polynomial-rings}
> Polynomial-ring work is the study of $R[x]$ as a ring of formal finite
> coefficient lists, with degree tracking, division over fields, principal
> ideals in $F[x]$, domain-tower placement, and field-relative factorization.

> [!thm] Polynomial rings work test {#thm:abstract-algebra-polynomial-rings-test}
> A solution in this chapter is complete only when it states the coefficient
> ring, checks the hypotheses for degree, division, ideals, or irreducibility,
> and verifies the answer in that same coefficient ring.
> [!proof]
> Polynomial arithmetic needs a ring. Multiplicative degree laws need an
> integral domain. Division and the PID result need a field. Gauss,
> Eisenstein, and mod-$p$ reduction require their stated integer and prime
> hypotheses. If the coefficient ring changes, the same written polynomial
> may have a different factorization, so the final check must return to the
> ring named at the start.

## Common Failure Modes

- Dividing in $R[x]$ without checking that the leading coefficient of the
  divisor is a unit.
- Using $\deg(fg)=\deg f+\deg g$ in a ring with zero divisors.
- Calling a polynomial irreducible without naming the coefficient field.
- Treating a reducible mod-$p$ reduction as evidence of reducibility over
  $\mathbb{Q}$.

## Exercises

**Exercise 1 {#exr:polynomial-arithmetic-degree}.** In $\mathbb{Q}[x]$, let
$f=2x^3-x+4$ and $g=x^2+3$. Compute $f+g$ and $fg$, and state the degree of
each nonzero result.

**Exercise 2 {#exr:division-algorithm-q}.** Divide
$3x^4+x^2-2x+7$ by $x^2-x+2$ in $\mathbb{Q}[x]$.

**Exercise 3 {#exr:nonfield-division-failure}.** Explain why $x$ cannot be
divided by $2x+1$ in $\mathbb{Z}[x]$ with a constant remainder.

**Exercise 4 {#exr:fx-ideal-principal-proof}.** Prove that every nonzero ideal
of $F[x]$ has a monic generator.

**Exercise 5 {#exr:cubic-rational-root}.** Prove that $x^3-3x+1$ is
irreducible over $\mathbb{Q}$.

**Exercise 6 {#exr:eisenstein-quintic}.** Use Eisenstein's criterion to prove
that $x^5+6x^3+9x+3$ is irreducible over $\mathbb{Q}$.

**Exercise 7 {#exr:mod-two-quartic}.** Prove that $x^4+x+1$ is irreducible
over $\mathbb{Q}$ by reducing modulo $2$.

**Exercise 8 {#exr:factor-four-fields}.** Factor $x^4+1$ as far as possible
over $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$, and $\mathbb{F}_2$.

**Exercise 9 {#exr:reduction-error-diagnosis}.** A student says:
"Since $x^4+1$ becomes $(x+1)^4$ modulo $2$, $x^4+1$ must be reducible over
$\mathbb{Q}$." Diagnose the error and give the correct conclusion.

**Exercise 10 {#exr:finite-field-quartic-workflow}.** In $\mathbb F_2[x]$,
prove that $x^4+x^3+1$ is irreducible by checking all possible lower-degree
factor types.

## Solutions

**Solution 1 {#sol:polynomial-arithmetic-degree}.** The sum is
$2x^3+x^2-x+7$, so its degree is $3$. The product is
$2x^5+5x^3+4x^2-3x+12$, so its degree is $5$. The product degree equals
$3+2$ because $\mathbb{Q}$ is an integral domain.

**Solution 2 {#sol:division-algorithm-q}.** Long division gives
$q=3x^2+3x-2$ and $r=11-10x$. Indeed,
$(3x^2+3x-2)(x^2-x+2)+(11-10x)=3x^4+x^2-2x+7$, and
$\deg r=1<2$.

**Solution 3 {#sol:nonfield-division-failure}.** If such a division existed,
then $x=(2x+1)q+c$ with $c\in\mathbb{Z}$. Degree forces $q$ to be a constant
integer $n$ or $0$. Then the coefficient of $x$ on the right is $2n$, which
cannot equal $1$. The obstruction is that $2$ is not a unit in $\mathbb{Z}$.

**Solution 4 {#sol:fx-ideal-principal-proof}.** Choose a nonzero element
$d\in I$ of least degree. Divide any $f\in I$ by $d$: $f=qd+r$ with $r=0$ or
$\deg r<\deg d$. Since $r=f-qd\in I$, minimality gives $r=0$. Thus $I=(d)$.
Multiplying $d$ by the inverse of its leading coefficient makes the generator
monic.

**Solution 5 {#sol:cubic-rational-root}.** The polynomial is primitive. A
rational root would be an integer divisor of $1$, so only $\pm 1$ are possible.
But $1-3+1=-1$ and $-1+3+1=3$. A cubic over a field is reducible only if it
has a root, so the polynomial is irreducible over $\mathbb{Q}$.

**Solution 6 {#sol:eisenstein-quintic}.** Use $p=3$. The prime $3$ divides
all nonleading coefficients $0,6,0,9,3$, it does not divide the leading
coefficient $1$, and $9$ does not divide the constant term $3$. Eisenstein
therefore gives irreducibility over $\mathbb{Q}$.

**Solution 7 {#sol:mod-two-quartic}.** The polynomial is primitive and its
leading coefficient is not divisible by $2$. Modulo $2$, $x^4+x+1$ has no
linear root, since it evaluates to $1$ at both $0$ and $1$. The only monic
irreducible quadratic over $\mathbb{F}_2$ is $x^2+x+1$, and
$(x^2+x+1)^2=x^4+x^2+1\ne x^4+x+1$. Thus the reduction is irreducible in
$\mathbb{F}_2[x]$, so the original polynomial is irreducible over
$\mathbb{Q}$.

**Solution 8 {#sol:factor-four-fields}.** Over $\mathbb{Q}$, $x^4+1$ is
irreducible because $(y+1)^4+1=y^4+4y^3+6y^2+4y+2$ is Eisenstein at $2$.
Over $\mathbb{R}$,
$x^4+1=(x^2+\sqrt{2}x+1)(x^2-\sqrt{2}x+1)$, and both quadratics have
negative discriminant. Over $\mathbb{C}$,
$x^4+1=\prod_{k=0}^{3}(x-e^{i(\pi/4+k\pi/2)})$. Over $\mathbb{F}_2$,
$x^4+1=(x+1)^4$.

**Solution 9 {#sol:reduction-error-diagnosis}.** The mod-$p$ criterion works
only in the irreducible direction: irreducible reduction implies irreducible
over $\mathbb{Q}$ under the stated primitive and leading-coefficient
hypotheses. A reducible reduction gives no conclusion. In fact $x^4+1$ is
irreducible over $\mathbb{Q}$ by the shifted Eisenstein argument in
Solution 8.

**Solution 10 {#sol:finite-field-quartic-workflow}.** At $0$ and $1$, the
polynomial $x^4+x^3+1$ has value $1$, so it has no linear factor. A reducible
quartic with no linear factor over a field must factor as two quadratics. The
only monic irreducible quadratic over $\mathbb F_2$ is $x^2+x+1$. Dividing
$x^4+x^3+1$ by $x^2+x+1$ leaves remainder $x$, so no such quadratic factor
exists. Hence the quartic is irreducible in $\mathbb F_2[x]$.

## Replies

To the first objection: the school division algorithm hides the field
hypothesis. The leading coefficient of the divisor must be invertible, and this
is automatic in $F[x]$ but not in $\mathbb{Z}[x]$. To the second: the criteria
are not isolated tricks. They are controlled transfers among
$\mathbb{Z}[x]$, $\mathbb{Q}[x]$, and $\mathbb{F}_p[x]$, always with the
coefficient ring named.
