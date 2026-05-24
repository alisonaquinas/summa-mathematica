---
title: Computational Algebra
status: tested
sources:
  - abstract-algebra-repo-derived
  - judson-aata Ch. 2, Ch. 16-18, and Sage appendices
  - dummit-foote-abstract-algebra Part II Ch. 7-9
  - pinter-book-of-abstract-algebra Ch. 23-27
  - sagemath-docs polynomial rings and ideals reference
kg_deps:
  def:computational-algebra-workflow:
    - 03-homomorphisms#def:abstract-algebra-homomorphisms
    - 06-rings#def:ring
    - 08-polynomial-rings#def:polynomial-over-ring
    - 10-fields#def:field
  def:exact-symbolic-computation:
    - def:computational-algebra-workflow
  thm:extended-euclidean-certificate:
    - def:exact-symbolic-computation
  thm:modular-inverse-criterion:
    - thm:extended-euclidean-certificate
  thm:mod-p-factor-screen:
    - 08-polynomial-rings#thm:mod-p-reduction-criterion
    - 08-polynomial-rings#def:irreducible-polynomial
  def:groebner-basis-overview:
    - 07-ideals-and-quotients#def:ideal
    - 08-polynomial-rings#def:polynomial-over-ring
  thm:buchberger-criterion-overview:
    - def:groebner-basis-overview
  thm:computational-algebra-verification-test:
    - def:computational-algebra-workflow
    - def:exact-symbolic-computation
    - thm:extended-euclidean-certificate
    - thm:mod-p-factor-screen
    - thm:buchberger-criterion-overview
exports:
  - def:computational-algebra-workflow
  - def:exact-symbolic-computation
  - thm:extended-euclidean-certificate
  - thm:modular-inverse-criterion
  - thm:mod-p-factor-screen
  - def:groebner-basis-overview
  - thm:buchberger-criterion-overview
  - thm:computational-algebra-verification-test
  - def:abstract-algebra-computational-algebra
  - thm:abstract-algebra-computational-algebra-test
  - ex:inverse-mod-seventy-nine
  - ex:factor-screen-f3
  - ex:groebner-normal-form
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Whether computation in abstract algebra is only a convenient shortcut, or a
disciplined way to produce exact certificates.

## Learning Targets

- Run the Euclidean algorithm with a Bezout certificate.
- Use modular arithmetic to compute inverses and verify congruences.
- Treat group, ring, and field computations as workflows with explicit
  objects, operations, and certificates.
- Use simple factorization tests over finite fields and explain what the
  test proves.
- State the role of a Groebner basis as a multivariable division certificate.
- Separate exact symbolic computation from numeric sampling.
- Translate hand computations into Sage/CAS-style verification without making
  the CAS output the proof.

## Prerequisites

This chapter uses homomorphisms from
[[03-homomorphisms#def:abstract-algebra-homomorphisms|Homomorphisms]], rings
and ideals from [[06-rings#def:ring|Rings]] and
[[07-ideals-and-quotients#def:ideal|Ideals and Quotients]], polynomial rings
from [[08-polynomial-rings#def:polynomial-over-ring|Polynomial Rings]], and
fields from [[10-fields#def:field|Fields]]. The algorithms are elementary:
division with remainder, reduction modulo an integer or polynomial, and
finite searches in small residue fields.

## Objections

One objection says that computation is mechanical: if a machine can compute a
gcd, factor a polynomial, or ask for a Groebner basis, the mathematics is no
longer visible. Another objection says that checking several numeric values is
enough evidence for an algebraic identity, since repeated successful checks
make failure unlikely.

## On The Contrary

An algebraic computation is reliable only when it returns a certificate in the
same exact structure as the problem: a Bezout identity, a modular inverse, a
factorization, a normal form, or a verified set of defining relations
[cite: judson-aata Ch. 2] [cite: dummit-foote-abstract-algebra Part II Ch. 7-9].

## Main Answer

> [!def] Computational algebra workflow {#def:computational-algebra-workflow}
> A **computational algebra workflow** is an exact procedure applied to a
> specified algebraic object together with a certificate that can be checked
> inside that object. For groups the certificate often checks generators,
> relations, orders, kernels, or images. For rings it checks ideals,
> quotients, divisibility, or normal forms. For fields and polynomial rings it
> checks inverses, gcds, irreducibility, and factorizations.

Computation does not replace proof. It changes the proof task. Instead of
arguing only from definitions, the learner produces a concrete witness and
then verifies the witness by the defining equations. This is why a gcd
algorithm is more than a number: it returns a divisor and often integers
$u,v$ with $ua+vb=\gcd(a,b)$. This certificate proves maximality because
every common divisor of $a$ and $b$ divides $ua+vb$.

The recurring workflow is:

1. fix the exact algebraic object;
2. choose an allowed representation;
3. run a terminating exact procedure;
4. record the certificate;
5. check the certificate in the original object.

### Exact Symbolic Computation

> [!def] Exact symbolic computation {#def:exact-symbolic-computation}
> An **exact symbolic computation** manipulates elements of a declared
> algebraic structure, such as $\mathbb Z/79\mathbb Z$, $\mathbb Q[x]$,
> $\mathbb F_3[t]$, or $\mathbb F_5[x,y]$. Its output is checked by exact
> equalities in that structure. A numeric check evaluates an expression at
> chosen floating-point or integer samples; it can disprove an identity when
> it finds a counterexample, but successful samples alone do not prove a
> polynomial, ideal, or group identity.

Thus `factor over QQ`, `factor over GF(3)`, and `evaluate at x = 2.0` are
different operations. The first two live in exact rings. The last is a sample.
The sample may be useful for diagnosis, but it is not a certificate.

Sage-style verification should make the parent object visible before any
command is run [cite: sagemath-docs polynomial rings reference].

```sage
R.<x> = PolynomialRing(QQ)
f = x^4 + 2*x^2 + 1
candidate = (x^2 + 1)^2
assert candidate == f
```

The assertion is exact because `f` belongs to $\mathbb Q[x]$. A similar
floating-point expansion can suggest the same answer, but the theorem is the
symbolic equality in the declared polynomial ring.

### Euclidean Algorithms And Modular Inverses

> [!thm] Extended Euclidean certificate {#thm:extended-euclidean-certificate}
> For integers $a,b$, the Euclidean algorithm returns
> $d=\gcd(a,b)$. The extended form returns integers $u,v$ such that
> $ua+vb=d$ [cite: judson-aata Ch. 2].
> [!proof]
> Each division step replaces a pair $(r_{i-1},r_i)$ by
> $(r_i,r_{i+1})$, where
> $r_{i-1}=q_ir_i+r_{i+1}$ and $0\le r_{i+1}<r_i$. The positive remainders
> strictly decrease, so the process terminates. The last nonzero remainder
> divides the previous remainder, then works backward through the division
> equations to divide every earlier remainder, including $a$ and $b$. Any
> common divisor of $a$ and $b$ divides every remainder, so it divides the
> last one. Back-substitution rewrites that last remainder as $ua+vb$.

Executable-style pseudocode:

```text
ExtendedEuclid(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r div r
        old_r, r = r, old_r - q*r
        old_s, s = s, old_s - q*s
        old_t, t = t, old_t - q*t
    return old_r, old_s, old_t
```

The returned triple $(d,u,v)$ must satisfy $ua+vb=d$.

> [!thm] Modular inverse criterion {#thm:modular-inverse-criterion}
> A residue class $\overline a$ has a multiplicative inverse in
> $\mathbb Z/n\mathbb Z$ exactly when $\gcd(a,n)=1$. If
> $ua+vn=1$, then $\overline u$ is the inverse of $\overline a$
> modulo $n$ [cite: judson-aata Ch. 3].
> [!proof]
> If $ua+vn=1$, then $ua\equiv 1\pmod n$, so $\overline u$ is an inverse.
> Conversely, if $ab\equiv 1\pmod n$, then $ab-kn=1$ for some integer $k$.
> Hence any common divisor of $a$ and $n$ divides $1$, so the gcd is $1$.

> [!example] Solving one modular equation {#ex:inverse-mod-seventy-nine}
> **Problem.** Solve $31x\equiv 7\pmod {79}$.
> **Setup.** Work in the exact ring $\mathbb Z/79\mathbb Z$. Since $79$ is prime and $31$ is not divisible by $79$, an inverse exists.
> **Steps.**
> 1. Run Euclid: $79=2\cdot31+17$, $31=17+14$, $17=14+3$, $14=4\cdot3+2$, $3=2+1$.
> 2. Back-substitute: $1=11\cdot79-28\cdot31$.
> 3. Thus $31^{-1}\equiv -28\equiv 51\pmod {79}$.
> 4. Multiply the equation by $51$: $x\equiv 51\cdot7\equiv 41\pmod {79}$.
> **Answer.** $x\equiv 41\pmod {79}$.
> **Check.** $31\cdot41=1271=16\cdot79+7$, so the original congruence holds.

### Group, Ring, And Field Workflows

Computational algebra must keep the object type visible.

| Object type | Typical exact input | Allowed computation | Certificate |
| --- | --- | --- | --- |
| Group | generators, relations, Cayley data, or homomorphism data | reduce words, check orders, compute kernels or images | relation checks and homomorphism equations |
| Ring | elements, ideals, quotient data | reduce modulo an ideal, test units, compute gcds or normal forms | ideal membership, quotient equality, divisibility |
| Field | finite-field elements or polynomial quotient data | invert nonzero elements, factor polynomials, reduce modulo an irreducible polynomial | inverse equation or irreducibility/factorization certificate |

For example, a homomorphism $\varphi:\mathbb Z/12\mathbb Z\to
\mathbb Z/8\mathbb Z$ is determined by $\varphi(\overline1)$. Choosing
$\varphi(\overline1)=\overline2$ is legal because
$12\cdot\overline2=\overline{24}=\overline0$ modulo $8$. The group
certificate is the relation check: the defining relation $12\overline1=0$
is preserved. Choosing $\overline3$ would fail because
$12\cdot\overline3=\overline4\ne\overline0$ modulo $8$.

### Polynomial Factorization Tests

Polynomial computations require the coefficient ring. A polynomial may factor
over one field and remain irreducible over another. The low-degree root test
and reduction modulo a prime are common exact screens
[cite: dummit-foote-abstract-algebra Part II Ch. 9]
[cite: pinter-book-of-abstract-algebra Ch. 23-27].

> [!thm] Mod-p factor screen {#thm:mod-p-factor-screen}
> Let $f\in\mathbb Z[x]$ be primitive. If a prime $p$ does not divide the
> leading coefficient and the reduction $\overline f\in\mathbb F_p[x]$ is
> irreducible with the same degree, then $f$ is irreducible over
> $\mathbb Q$ [cite: dummit-foote-abstract-algebra Part II Ch. 9].
> [!proof]
> If $f$ factored nontrivially over $\mathbb Q$, Gauss's lemma would give a
> nontrivial factorization by primitive integer polynomials. Reducing the
> factorization modulo $p$ would give a nontrivial factorization of
> $\overline f$ unless a leading coefficient vanished or degree dropped. The
> hypotheses exclude that degree drop, contradicting irreducibility of
> $\overline f$.

For quadratics and cubics over a field, irreducibility is equivalent to
having no root in that field. This gives a hand-computable test.

```text
IrreducibleQuadraticModP(f, p):
    for a in {0, 1, ..., p-1}:
        if f(a) mod p == 0:
            return "reducible: linear factor x-a"
    return "irreducible over F_p"
```

> [!example] A finite-field factor screen {#ex:factor-screen-f3}
> **Problem.** Test $x^2+1$ over $\mathbb F_3$ and infer a rational irreducibility statement for the same primitive integer polynomial.
> **Setup.** In $\mathbb F_3$, the possible roots are $0,1,2$.
> **Steps.**
> 1. Evaluate: $0^2+1=1$.
> 2. Evaluate: $1^2+1=2$.
> 3. Evaluate: $2^2+1=5\equiv2$.
> 4. No value is $0$, so the quadratic has no root in $\mathbb F_3$.
> **Answer.** $x^2+1$ is irreducible over $\mathbb F_3$. Since the integer polynomial is primitive and degree is unchanged modulo $3$, the mod-p screen proves irreducibility over $\mathbb Q$.
> **Check.** The conclusion uses exact finite-field arithmetic, not real-number plotting.

### Groebner Basis Context

One-variable division gives remainders in $F[x]$. Multivariable polynomial
rings need an extra choice: a monomial order. After the order is fixed, a
division algorithm can reduce a polynomial by a list of generators, but the
remainder may depend on the list unless the list has a special property.

> [!def] Groebner basis overview {#def:groebner-basis-overview}
> Let $F$ be a field and fix a monomial order on $F[x_1,\ldots,x_n]$. A
> **Groebner basis** for an ideal $I$ is a finite generating set
> $G=\{g_1,\ldots,g_m\}$ whose leading terms generate the ideal of leading
> terms of all elements of $I$. With such a basis, reduction to normal form
> gives an exact certificate for ideal membership: $f\in I$ exactly when the
> remainder of $f$ on division by $G$ is $0$.

> [!thm] Buchberger criterion overview {#thm:buchberger-criterion-overview}
> For a finite set $G$ in a polynomial ring over a field, $G$ is a Groebner
> basis if every S-polynomial from a pair of elements of $G$ reduces to $0$
> by $G$. This chapter uses the criterion as a verification principle; it
> does not prove Buchberger's termination theorem [cite: sagemath-docs Groebner basis reference].

The smallest useful example is already hand-checkable. Work in
$\mathbb F_5[x,y]$ with lexicographic order $x>y$. Let
$g_1=x-y$ and $g_2=y^2-1$. The leading terms are $x$ and $y^2$.
Their S-polynomial is
$$
S(g_1,g_2)=y^2(x-y)-x(y^2-1)=x-y^3.
$$
Reducing by $g_1$ replaces $x$ with $y$, giving $y-y^3$. Reducing by
$g_2$ gives $y-y(y^2)=0$. The single pair reduces to zero, so this set is a
Groebner basis by the stated criterion.

> [!example] Normal-form ideal membership {#ex:groebner-normal-form}
> **Problem.** Decide whether $f=x^2-y^2$ lies in $I=(x-y,y^2-1)\subset\mathbb F_5[x,y]$ using the Groebner basis above.
> **Setup.** Use lex order $x>y$ and $G=\{x-y,\ y^2-1\}$.
> **Steps.**
> 1. Reduce $x^2-y^2$ by $x-y$: since $x\equiv y$, the term $x^2$ reduces to $y^2$.
> 2. The expression becomes $y^2-y^2=0$.
> 3. Remainder $0$ is the membership certificate.
> **Answer.** $x^2-y^2\in I$.
> **Check.** Directly, $x^2-y^2=(x-y)(x+y)$, so the ideal membership conclusion agrees with ordinary factorization.

A CAS should expose the same certificate rather than hiding it. Sage
documentation gives exact polynomial-ring and ideal methods, including
`groebner_basis()` and `basis_is_groebner()` [cite: sagemath-docs polynomial ideal reference].

```sage
S.<x,y> = PolynomialRing(GF(5), order='lex')
I = S.ideal([x - y, y^2 - 1])
G = I.groebner_basis()
assert S.ideal(G).basis_is_groebner()
assert I.reduce(x^2 - y^2) == 0
```

The syntax is less important than the discipline: declare the coefficient
field, declare the monomial order, ask for the basis, and verify the normal
form or the Groebner-basis predicate in the same exact ring.

> [!def] Computational Algebra Anchor {#def:abstract-algebra-computational-algebra}
> Computational algebra in this book means exact group, ring, field, and
> polynomial-ring procedures together with checkable certificates. It includes
> Euclidean algorithms, modular arithmetic, polynomial factor screens,
> Groebner-basis normal forms, and CAS-style verification.

> [!thm] Computational Algebra Verification Test {#thm:computational-algebra-verification-test}
> A computational algebra solution is complete only when it declares the exact
> object, runs an allowed algorithm, records a certificate, and verifies that
> certificate in the original object.
> [!proof]
> The declared object fixes the legal operations. The algorithm produces a
> candidate witness such as a gcd, inverse, factorization, normal form, or
> Groebner basis. The certificate translates the witness into equations:
> $ua+vb=d$, $ab\equiv1$, $f=gh$, a zero remainder, or preserved defining
> relations. Checking those equations in the original object proves the
> stated algebraic claim. Without the final check, the computation may belong
> to the wrong ring, field, quotient, or monomial order.

> [!thm] Computational Algebra Test {#thm:abstract-algebra-computational-algebra-test}
> The learner's answer passes the chapter test exactly when it gives an
> object, algorithm, certificate, exact verification, and interpretation of
> what the certificate proves.
> [!proof]
> These five items prevent the standard errors: computing in the wrong parent
> object, accepting a black-box output without a certificate, replacing exact
> equality by numeric sampling, or proving a statement different from the
> original algebraic task.

## Common Failure Modes

- Running a gcd or factorization command without declaring the parent ring.
- Treating a floating-point sample as proof of a polynomial identity.
- Reducing modulo a prime that changes the degree of the polynomial.
- Asking for a Groebner basis without specifying the monomial order.
- Verifying a group homomorphism on generators but forgetting the relations.
- Reporting a CAS output without checking the exact certificate it implies.

## Exercises

**Exercise 1 {#exr:euclid-inverse}.** Use the extended Euclidean algorithm to
find the inverse of $23$ modulo $67$, then solve
$23x\equiv 5\pmod {67}$.

**Exercise 2 {#exr:finite-field-factor-test}.** Use the root test to decide
whether $t^2+t+2$ is irreducible over $\mathbb F_3$. State exactly what the
test proves.

**Exercise 3 {#exr:cyclic-homomorphism-check}.** Decide whether the rule
$\varphi(\overline n)=\overline{5n}$ defines a group homomorphism
$\mathbb Z/9\mathbb Z\to\mathbb Z/12\mathbb Z$. If it fails, identify the
failed relation.

**Exercise 4 {#exr:euclidean-certificate-proof}.** Prove that if
$ua+vb=1$, then $\overline a$ is a unit in $\mathbb Z/b\mathbb Z$ when
$b>1$. Explain why this is an exact certificate.

**Exercise 5 {#exr:groebner-membership}.** In
$\mathbb F_5[x,y]$ with lex order $x>y$, use
$G=\{x-y,\ y^2-1\}$ to decide whether $x^3-y$ lies in
$(x-y,y^2-1)$. Interpret the remainder.

**Exercise 6 {#exr:cas-verification-plan}.** A CAS reports that
$x^4+2x^2+1=(x^2+1)^2$ in $\mathbb Q[x]$ and that
$x^2+1$ is irreducible over $\mathbb F_3$. Write the exact verification plan:
parent rings, commands or algorithmic steps, and certificates.

**Exercise 7 {#exr:numeric-check-error}.** Diagnose the claim:
"I checked $f(0),f(1),f(2)$ and got zero each time, so the polynomial
$f(x)$ is the zero polynomial."

## Solutions

**Solution 1 {#sol:euclid-inverse}.** Euclid gives
$67=2\cdot23+21$, $23=21+2$, $21=10\cdot2+1$. Back-substitution gives
$1=21-10(23-21)=11\cdot21-10\cdot23=11(67-2\cdot23)-10\cdot23
=11\cdot67-32\cdot23$. Thus $23^{-1}\equiv -32\equiv35\pmod {67}$.
Multiplying the congruence by $35$ gives
$x\equiv35\cdot5=175\equiv41\pmod {67}$. Check:
$23\cdot41=943=14\cdot67+5$.

**Solution 2 {#sol:finite-field-factor-test}.** Evaluate in $\mathbb F_3$:
$f(0)=2$, $f(1)=1+1+2=4\equiv1$, and
$f(2)=4+2+2=8\equiv2$. There is no root. Since a reducible quadratic over a
field has a linear factor, and a linear factor gives a root, the polynomial
is irreducible over $\mathbb F_3$. The test proves irreducibility in that
finite field, not over every field.

**Solution 3 {#sol:cyclic-homomorphism-check}.** A homomorphism out of
$\mathbb Z/9\mathbb Z$ with $\overline1\mapsto\overline5$ must preserve the
relation $9\overline1=\overline0$. The proposed image gives
$9\cdot\overline5=\overline{45}=\overline9\ne\overline0$ in
$\mathbb Z/12\mathbb Z$. Therefore the rule is not well defined on residue
classes modulo $9$, so no such homomorphism is defined by that formula.

**Solution 4 {#sol:euclidean-certificate-proof}.** Reducing
$ua+vb=1$ modulo $b$ gives $ua\equiv1\pmod b$. Hence $\overline u$ is a
multiplicative inverse for $\overline a$ in $\mathbb Z/b\mathbb Z$. The
certificate is exact because it is one integer equality whose reduction in the
target quotient ring gives the inverse equation.

**Solution 5 {#sol:groebner-membership}.** Reduce by $x-y$, so $x$ has the
same normal form as $y$. Then $x^3-y$ reduces to $y^3-y$. Since
$y^2-1$ is in the basis, $y^3-y=y(y^2-1)$ reduces to $0$. The zero remainder
certifies $x^3-y\in(x-y,y^2-1)$. Directly,
$x^3-y=(x-y)(x^2+xy+y^2)+y(y^2-1)$.

**Solution 6 {#sol:cas-verification-plan}.** Work first in
$R=\mathbb Q[x]$. Expand $(x^2+1)^2$ and check exact equality with
$x^4+2x^2+1$; the certificate is the equality in $R$. Then work in
$S=\mathbb F_3[x]$. Evaluate $x^2+1$ at $0,1,2$; the values are
$1,2,2$, so the quadratic has no root. The certificate is the finite-field
root test, which proves irreducibility over $\mathbb F_3$. The two claims
live in different parent rings and must be verified separately.

**Solution 7 {#sol:numeric-check-error}.** The claim is false without a degree
bound or a symbolic argument. Three roots prove that a polynomial of degree at
most two is zero, but they do not prove an arbitrary polynomial is zero. For
example $f(x)=x(x-1)(x-2)$ vanishes at $0,1,2$ and is not the zero
polynomial. A valid certificate would be coefficient equality in the declared
polynomial ring, or enough roots together with a stated degree bound.

## Replies

To the first objection: computation is not blind when it returns a certificate
and the certificate is checked. The visible mathematics is the certificate.
To the second: numeric checks are useful for finding mistakes, but exact
algebra needs exact equality in the stated structure. Sampling can refute a
universal identity; it cannot by itself prove one without additional
hypotheses such as a degree bound.
