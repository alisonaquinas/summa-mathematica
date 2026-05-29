---
title: Abstract Algebra Synthesis
status: tested
sources:
  - abstract-algebra-repo-derived
  - judson-aata Ch. 3-23
  - dummit-foote-abstract-algebra Part I Ch. 1-4; Part II Ch. 7-9; Part III Ch. 10-12; Part IV Ch. 13-14; Appendix II
  - pinter-book-of-abstract-algebra Ch. 3-33
kg_deps:
  def:integrated-algebra-map:
    - 01-groups#def:abstract-algebra-groups
    - 03-homomorphisms#def:abstract-algebra-homomorphisms
    - 06-rings#def:ring
    - 09-modules#def:left-module
    - 10-fields#def:field
    - 12-galois-correspondence#def:abstract-algebra-galois-correspondence
    - 13-categories#def:category
  def:recurring-algebraic-construction:
    - def:integrated-algebra-map
    - 03-homomorphisms#def:homomorphism-kernel
    - 07-ideals-and-quotients#def:ring-kernel-image
    - 05-group-actions#def:group-action
    - 14-universal-properties#def:universal-property
  def:representation-as-action:
    - 05-group-actions#def:group-action
    - 03-homomorphisms#def:abstract-algebra-homomorphisms
    - 09-modules#def:left-module
  thm:synthesis-verification-test:
    - def:recurring-algebraic-construction
    - 14-universal-properties#def:universal-property
  def:abstract-algebra-abstract-algebra-synthesis:
    - def:integrated-algebra-map
    - def:recurring-algebraic-construction
    - def:representation-as-action
  thm:abstract-algebra-abstract-algebra-synthesis-test:
    - thm:synthesis-verification-test
exports:
  - def:integrated-algebra-map
  - def:recurring-algebraic-construction
  - def:representation-as-action
  - thm:synthesis-verification-test
  - def:abstract-algebra-abstract-algebra-synthesis
  - thm:abstract-algebra-abstract-algebra-synthesis-test
  - ex:quotient-field-module-universal
  - ex:galois-root-action-synthesis
  - ex:pid-module-presentation-synthesis
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Whether abstract algebra is a sequence of separate topics, or one language of
objects, maps, kernels, quotients, actions, representations, and universal
properties.

## Learning Targets

- Follow one construction through groups, rings, modules, fields, Galois
  theory, and categories.
- Decide when a kernel creates a quotient and when a quotient needs a normal
  subgroup, ideal, or submodule.
- Use an action or representation as a structure-preserving homomorphism into
  transformations of another object.
- Recognize a universal property as a test for the maps out of or into a
  constructed object.
- Solve capstone problems that combine polynomial quotients, Galois actions,
  and modules over PIDs.

## Prerequisites

This synthesis chapter uses the whole book. The most direct links are groups
and homomorphisms from [[01-groups#def:abstract-algebra-groups|Groups]] and
[[03-homomorphisms#def:abstract-algebra-homomorphisms|Homomorphisms]],
quotients from [[04-quotient-groups#def:quotient-group|Quotient Groups]] and
[[07-ideals-and-quotients#def:quotient-ring|Ideals and Quotients]], actions from
[[05-group-actions#def:group-action|Group Actions]], polynomial quotient fields
from [[08-polynomial-rings#def:irreducible-polynomial|Polynomial Rings]] and
[[10-fields#thm:irreducible-quotient-field|Fields]], modules over rings from
[[09-modules#def:left-module|Modules]], Galois symmetry from
[[12-galois-correspondence#def:abstract-algebra-galois-correspondence|Galois
Correspondence]], and organizing language from
[[13-categories#def:category|Categories]] and
[[14-universal-properties#def:universal-property|Universal Properties]].

## Objections

One objection says that synthesis is only review, so it should not introduce
new tests. Another says that categories and universal properties are optional
language, while computations with quotients and fields are the real algebra.

## On The Contrary

The same algebraic move recurs under different names. A group homomorphism has
a kernel and a normal quotient; a ring homomorphism has an ideal kernel and a
quotient ring; a module homomorphism has a submodule kernel and a quotient
module; a Galois group acts on roots and represents field symmetries by
permutations; a universal property states exactly which maps factor through a
construction [cite: judson-aata Ch. 10-11 and Ch. 23]
[cite: dummit-foote-abstract-algebra Part I Ch. 3-4, Part II Ch. 7,
Part III Ch. 10, Part IV Ch. 14, and Appendix II]
[cite: pinter-book-of-abstract-algebra Ch. 15-16, Ch. 18-20, Ch. 28,
and Ch. 32].

## Main Answer

> [!def] Integrated algebra map {#def:integrated-algebra-map}
> The integrated algebra map is the habit of reading each algebraic object by
> five linked questions: what are its operations, what maps preserve them, what
> kernels measure failure to distinguish elements, what quotients impose
> relations, and what actions or universal properties explain why the
> construction is canonical.

The map is not a slogan. It gives different checks in different chapters.

| Layer | Object | Structure-preserving maps | Kernel | Quotient | Action or representation | Universal question |
| --- | --- | --- | --- | --- | --- | --- |
| Groups | group $G$ | homomorphism $G\to H$ | normal subgroup | $G/N$ | $G\to \operatorname{Sym}(X)$ | Which maps out of $G/N$ kill $N$? |
| Rings | ring $R$ | ring homomorphism $R\to S$ | ideal | $R/I$ | units acting by multiplication or conjugation | Which maps out of $R/I$ kill $I$? |
| Modules | $R$-module $M$ | $R$-linear map $M\to N$ | submodule | $M/U$ | scalar action $R\to \operatorname{End}_{\mathbb Z}(M)$ | Which linear maps out of $M/U$ kill $U$? |
| Fields and Galois theory | extension $L/K$ | base-fixing field maps | fixed elements or fixed subgroup data | intermediate field correspondence | $\operatorname{Gal}(L/K)\to \operatorname{Sym}(\text{roots})$ | Which subgroups and fields determine each other? |
| Categories | object with arrows | morphisms, functors, natural maps | encoded by equalizing or factor conditions | encoded by coequalizing or factor conditions | representation as a functor or action-like realization | Which object makes a map problem unique? |

The table is the chapter's main compression. Earlier chapters teach the local
tests. This chapter teaches when two local tests are the same structural move
seen in different categories.

> [!def] Recurring algebraic construction {#def:recurring-algebraic-construction}
> A recurring algebraic construction is a pattern that preserves structure while
> changing presentation. The main patterns in this book are kernels, quotients,
> actions, representations, and universal properties.

The repeated pattern is:

1. A map identifies invisible sameness.
2. The kernel records what the map cannot distinguish.
3. The quotient forces that sameness into the object.
4. An action or representation realizes the object by transformations.
5. A universal property states that every compatible map factors uniquely.

> [!def] Representation as action {#def:representation-as-action}
> In this chapter, a representation means a structure-preserving realization of
> an algebraic object by transformations. A group action is the same data as a
> homomorphism $G\to \operatorname{Sym}(X)$; a permutation representation is
> this homomorphism viewed as a concrete model of $G$; an $R$-module lets the
> ring act by endomorphisms of an abelian group.

The word "representation" should not be separated from kernels. A
representation may lose information. Its kernel is the part acting trivially.
It is faithful exactly when that kernel is trivial. This is the same test used
for ordinary homomorphisms, only the target is a transformation object.

### Construction Tests

> [!thm] Synthesis verification test {#thm:synthesis-verification-test}
> A synthesis solution is complete only after it states the object, the map, the
> kernel or relation being imposed, the quotient or action produced, and the
> universal or verification property that makes the construction independent of
> presentation.
> [!proof]
> The object fixes the operation being preserved. The map fixes which
> compatibility law is required. The kernel or relation records the intended
> identification. The quotient or action changes the presentation while keeping
> the preserved structure visible. The universal or verification property then
> checks that every later computation depends only on the intended
> construction, not on a chosen name for an element.

The test has different concrete forms:

| Situation | Required verification |
| --- | --- |
| Group quotient | normality and well-defined coset multiplication |
| Ring quotient | ideal absorption and well-defined addition and multiplication |
| Module quotient | submodule closure and well-defined scalar multiplication |
| Polynomial field quotient | irreducibility of $f$ before calling $K[x]/(f)$ a field |
| Galois action | automorphisms fix the base field and permute the relevant roots |
| Universal property | existence and uniqueness of the induced map |

## Three Integrated Examples

> [!example] Polynomial quotient as field, module, and universal object {#ex:quotient-field-module-universal}
> **Problem.** Synthesize the object
> $A=\mathbb{Q}[x]/(x^2-3)$.
>
> **Setup.** Let $\alpha=x+(x^2-3)$. The polynomial $x^2-3$ has no rational
> root, so it is irreducible over $\mathbb{Q}$. Hence the quotient is a field
> by the irreducible-quotient test [cite: judson-aata Ch. 17 and Ch. 21]
> [cite: dummit-foote-abstract-algebra Part II Ch. 7 and Part IV Ch. 13].
>
> **Steps.**
> 1. Ring layer: $A$ is a quotient of $\mathbb{Q}[x]$ by the ideal generated by
>    $x^2-3$.
> 2. Field layer: irreducibility makes $(x^2-3)$ maximal in
>    $\mathbb{Q}[x]$, so $A$ is a field.
> 3. Module layer: $A$ is a two-dimensional $\mathbb{Q}$-vector space with
>    basis $1,\alpha$ and relation $\alpha^2=3$.
> 4. Universal layer: if $B$ is a $\mathbb{Q}$-algebra and $b\in B$ satisfies
>    $b^2=3$, evaluation $x\mapsto b$ factors uniquely through $A$.
>
> **Answer.** The quotient is simultaneously a ring quotient, a field
> extension, a two-dimensional module over $\mathbb{Q}$, and the universal
> $\mathbb{Q}$-algebra containing a chosen square root of $3$.
>
> **Check.** Changing the representative $p(x)$ does not change $p(\alpha)$
> because all representatives differ by a multiple of $x^2-3$.

> [!example] Galois group action on roots {#ex:galois-root-action-synthesis}
> **Problem.** Explain how the splitting field of $x^3-2$ over $\mathbb{Q}$
> combines field extensions, group actions, and quotients.
>
> **Setup.** Let $\alpha=\sqrt[3]{2}$ and let $\omega$ be a primitive cube
> root of unity. The splitting field is
> $L=\mathbb{Q}(\alpha,\omega)$, with roots
> $\alpha,\omega\alpha,\omega^2\alpha$. It is a finite Galois extension of
> $\mathbb{Q}$ because it is the splitting field of a separable polynomial in
> characteristic zero [cite: dummit-foote-abstract-algebra Part IV Ch. 13-14]
> [cite: pinter-book-of-abstract-algebra Ch. 31-32].
>
> **Steps.**
> 1. Field layer: $L/\mathbb{Q}$ is built by adjoining roots.
> 2. Group layer: every element of $G=\operatorname{Gal}(L/\mathbb{Q})$
>    permutes the three roots.
> 3. Representation layer: this gives a homomorphism
>    $G\to S_3$, the permutation representation on the root set.
> 4. Action layer: the action is faithful because an automorphism of $L$ is
>    determined by its values on $\alpha$ and $\omega$.
> 5. Quotient layer: the sign map $S_3\to C_2$ identifies the alternating
>    subgroup; in this extension, the corresponding quadratic fixed field is
>    $\mathbb{Q}(\omega)=\mathbb{Q}(\sqrt{-3})$.
>
> **Answer.** The Galois group is read by its action on roots, represented as
> permutations, and connected to intermediate fields through fixed fields and
> subgroup quotients [cite: judson-aata Ch. 23]
> [cite: dummit-foote-abstract-algebra Part IV Ch. 14].
>
> **Check.** The action must be base-fixing. A map that sends rational numbers
> elsewhere is not in the Galois group, even if it permutes the displayed roots.

> [!example] A module over a PID from a presentation {#ex:pid-module-presentation-synthesis}
> **Problem.** Synthesize
> $M=\mathbb{Z}^2/\langle(6,0),(0,10)\rangle$.
>
> **Setup.** This is a quotient module over the PID $\mathbb{Z}$. The relation
> matrix is $\operatorname{diag}(6,10)$, and Smith normal form changes the
> chosen bases without changing the isomorphism class of the quotient module
> [cite: dummit-foote-abstract-algebra Part III Ch. 10-12]
> [cite: pinter-book-of-abstract-algebra Ch. 28].
>
> **Steps.**
> 1. Module layer: start with the free $\mathbb{Z}$-module $\mathbb{Z}^2$.
> 2. Kernel/relation layer: impose $6e_1=0$ and $10e_2=0$.
> 3. PID layer: Smith normal form replaces the relation matrix by
>    $\operatorname{diag}(2,30)$.
> 4. Quotient layer: $M\cong \mathbb{Z}/2\mathbb{Z}\oplus
>    \mathbb{Z}/30\mathbb{Z}$.
> 5. Universal layer: any homomorphism from $\mathbb{Z}^2$ that kills
>    $(6,0)$ and $(0,10)$ factors uniquely through $M$.
>
> **Answer.** The module is not merely two cyclic relations side by side. Its
> invariant-factor form is $\mathbb{Z}/2\mathbb{Z}\oplus
> \mathbb{Z}/30\mathbb{Z}$.
>
> **Check.** The product of invariant factors is $60$, matching the index of
> the relation submodule in $\mathbb{Z}^2$; also $2\mid 30$, as required for
> invariant factors over a PID.

> [!def] Abstract Algebra Synthesis Anchor {#def:abstract-algebra-abstract-algebra-synthesis}
> Abstract algebra synthesis is the practice of moving between algebraic
> layers without losing the governing structure: groups by actions, rings by
> ideals, modules by linear maps, fields by polynomial quotients, Galois
> extensions by automorphism groups, and categories by universal properties.

> [!thm] Abstract Algebra Synthesis Test {#thm:abstract-algebra-abstract-algebra-synthesis-test}
> A capstone algebra argument passes the synthesis test when it correctly
> identifies every active layer, uses the right kernel or quotient condition at
> each layer, states the relevant action or representation, and verifies the
> construction by a universal property or by direct well-definedness.
> [!proof]
> Each layer has its own legal maps. A group quotient needs normality, a ring
> quotient needs an ideal, a module quotient needs a submodule, and a field
> quotient needs irreducibility before it is called a field. An action or
> representation is again a homomorphism, so its kernel measures loss of
> information. Universal properties and well-definedness tests then ensure that
> computations respect the intended quotient or action. Therefore all active
> layers must be named and checked.

## Common Failure Modes

- Calling $K[x]/(f)$ a field before checking that $f$ is irreducible.
- Treating a subgroup like a kernel without proving normality.
- Treating a subring like an ideal without checking absorption.
- Assuming every action or representation is faithful.
- Using the Galois correspondence before proving the extension is Galois.
- Quoting a universal property without proving the induced map exists and is
  unique.

## Capstone Exercises

**Exercise 1 {#exr:f3-quadratic-quotient-synthesis}.** Let
$A=\mathbb{F}_3[x]/(x^2+1)$.
Show that $A$ is a field, write its elements as a two-dimensional
$\mathbb{F}_3$-vector space, and compute $(1+\alpha)^2$ where
$\alpha=x+(x^2+1)$.

**Exercise 2 {#exr:construction-table-concept}.** For each object
$G/N$, $R/I$, $M/U$, and $K[x]/(f)$, name the ambient object, the relation or
kernel being imposed, the condition that makes the quotient legal, and the
universal property or well-definedness test.

**Exercise 3 {#exr:minimal-polynomial-factor-proof}.** Let $\alpha$ be
algebraic over a field $K$, and let $m_\alpha(x)$ be its minimal polynomial.
Prove that the evaluation map $K[x]\to K(\alpha)$, $p(x)\mapsto p(\alpha)$,
induces an isomorphism $K[x]/(m_\alpha)\cong K(\alpha)$.

**Exercise 4 {#exr:cubic-galois-action-capstone}.** Let
$L=\mathbb{Q}(\sqrt[3]{5},\omega)$, where $\omega$ is a primitive cube root of
unity. Explain why $\operatorname{Gal}(L/\mathbb{Q})$ acts on the three roots
of $x^3-5$, describe the resulting homomorphism to $S_3$, and identify the
quadratic fixed field corresponding to the alternating subgroup.

**Exercise 5 {#exr:pid-module-smith-capstone}.** Let
$M=\mathbb{Z}^2/\langle(4,0),(0,18)\rangle$.
Find the invariant-factor decomposition of $M$, and state the quotient
universal property for maps out of $\mathbb{Z}^2$ that kill the two displayed
relations.

**Exercise 6 {#exr:synthesis-error-diagnosis}.** Diagnose both errors in the
claim: "Since every quotient imposes relations, $R/I$ is always a field; and
since a group action represents the group by permutations, the action is always
faithful."

## Complete Solutions

**Solution 1 {#sol:f3-quadratic-quotient-synthesis}.** In
$\mathbb{F}_3$, the squares are $0$ and $1$. Thus $x^2+1$ has no root because
$a^2+1$ is $1$ when $a=0$ and $2$ when $a=\pm1$. A quadratic over a field with
no root is irreducible, so the quotient is a field. Every element has the form
$a+b\alpha$ with $a,b\in\mathbb{F}_3$, and $\alpha^2=-1=2$. Hence
$(1+\alpha)^2=1+2\alpha+\alpha^2=1+2\alpha+2=2\alpha$ in
$\mathbb{F}_3$.

**Solution 2 {#sol:construction-table-concept}.** For $G/N$, the ambient
object is a group, the relation is equality modulo cosets of $N$, legality is
normality of $N$, and the test is well-defined coset multiplication or the
factorization of homomorphisms killing $N$. For $R/I$, the ambient object is a
ring, the relation is equality modulo $I$, legality is the ideal condition, and
the test is well-defined addition and multiplication or factorization of ring
maps killing $I$. For $M/U$, the ambient object is an $R$-module, legality is
that $U$ is a submodule, and the test is well-defined addition and scalar
multiplication. For $K[x]/(f)$, the ambient object is a polynomial ring; it is a
quotient ring for any ideal $(f)$, and it is a field only when $f$ is
irreducible over $K$.

**Solution 3 {#sol:minimal-polynomial-factor-proof}.** The evaluation map is a
ring homomorphism. Its image is $K[\alpha]$. Since $\alpha$ is algebraic,
every element of $K(\alpha)$ is represented by a polynomial in $\alpha$, so
the image is $K(\alpha)$. The kernel consists of all polynomials in $K[x]$
that vanish at $\alpha$. By definition and minimality, this kernel is the
principal ideal $(m_\alpha)$. The First Isomorphism Theorem for rings gives
$K[x]/(m_\alpha)\cong K(\alpha)$.

**Solution 4 {#sol:cubic-galois-action-capstone}.** Put
$\beta=\sqrt[3]{5}$. Eisenstein's criterion at $5$ shows that
$x^3-5$ is irreducible over $\mathbb{Q}$, so
$[\mathbb{Q}(\beta):\mathbb{Q}]=3$. The splitting field is
$L=\mathbb{Q}(\beta,\omega)$, where $\omega$ is a primitive cube root of
unity, and its roots are
$$
\beta,\qquad \omega\beta,\qquad \omega^2\beta .
$$
Because the polynomial is separable in characteristic zero and $L$ is its
splitting field, $L/\mathbb{Q}$ is finite Galois.

The field $\mathbb{Q}(\beta)$ is real, while
$\mathbb{Q}(\omega)$ is a nonreal quadratic extension. Their intersection has
degree dividing both $3$ and $2$, so the intersection is $\mathbb{Q}$ and
$[L:\mathbb{Q}]=6$. Two automorphisms generate the Galois group:
$$
\sigma(\beta)=\omega\beta,\quad \sigma(\omega)=\omega,
\qquad
\tau(\beta)=\beta,\quad \tau(\omega)=\omega^2 .
$$
The automorphism $\sigma$ cycles the three roots, and $\tau$ swaps
$\omega\beta$ and $\omega^2\beta$ while fixing $\beta$. Thus the action on
the root set gives an injective homomorphism
$$
\operatorname{Gal}(L/\mathbb{Q})\hookrightarrow S_3
$$
whose image contains a $3$-cycle and a transposition. Since both groups have
order $6$, the image is all of $S_3$.

Under this identification, $A_3=\langle\sigma\rangle$. The element $\sigma$
fixes $\omega$, so $\mathbb{Q}(\omega)\subseteq L^{A_3}$. Since $A_3$ has
order $3$, its fixed field has degree $[S_3:A_3]=2$ over $\mathbb{Q}$. Hence
$$
L^{A_3}=\mathbb{Q}(\omega)=\mathbb{Q}(\sqrt{-3}).
$$
This verifies the field-extension layer, the faithful root action, the
subgroup index, and the Galois fixed-field conclusion.

**Solution 5 {#sol:pid-module-smith-capstone}.** The relation matrix is
$\operatorname{diag}(4,18)$. The first Smith invariant is the gcd of all
entries, $2$. The product of the two invariants is the absolute determinant
$72$, so the second invariant is $36$. Thus
$M\cong\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/36\mathbb{Z}$. The quotient
property says that if $\phi:\mathbb{Z}^2\to N$ is a group homomorphism with
$\phi(4,0)=0$ and $\phi(0,18)=0$, then there is a unique homomorphism
$\bar\phi:M\to N$ satisfying $\bar\phi(v+\langle(4,0),(0,18)\rangle)=\phi(v)$.

**Solution 6 {#sol:synthesis-error-diagnosis}.** The first error omits the
field test. A ring quotient $R/I$ is a ring when $I$ is an ideal, but it is a
field only under stronger hypotheses, such as $I$ maximal when $R$ is
commutative with identity. The second error omits the kernel test. A group
action gives a homomorphism $G\to\operatorname{Sym}(X)$, but elements in its
kernel act trivially on every point. The action is faithful only when that
kernel is the identity subgroup.

## Replies

To the first objection: synthesis is not mere review. It adds the discipline of
tracking which earlier theorem is being used at each layer, so a quotient field
argument does not silently become only a quotient ring argument.

To the second objection: category language is not a replacement for
computation. It records the exact factorization test that computations must
satisfy. In capstone work, universal properties and explicit calculations are
two checks on the same construction.
