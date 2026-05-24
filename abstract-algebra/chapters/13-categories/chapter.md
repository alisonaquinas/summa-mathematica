---
title: Categories
status: tested
sources:
  - abstract-algebra-repo-derived
  - dummit-foote-abstract-algebra
  - judson-aata
  - pinter-book-of-abstract-algebra
kg_deps:
  def:category:
    - 03-homomorphisms#def:abstract-algebra-homomorphisms
  def:algebraic-categories:
    - def:category
    - 01-groups#def:abstract-algebra-groups
    - 06-rings#def:ring-with-identity
    - 09-modules#def:left-module
    - 10-fields#def:field
  prop:algebraic-examples-are-categories:
    - def:category
    - def:algebraic-categories
  def:functor:
    - def:category
  prop:forgetful-and-unit-functors:
    - def:functor
    - def:algebraic-categories
  def:natural-transformation:
    - def:functor
  thm:abstract-algebra-categories-test:
    - def:category
    - def:functor
    - def:natural-transformation
exports:
  - def:category
  - def:algebraic-categories
  - prop:algebraic-examples-are-categories
  - def:functor
  - prop:forgetful-and-unit-functors
  - def:natural-transformation
  - def:abstract-algebra-categories
  - thm:abstract-algebra-categories-test
  - ex:grp-category-check
  - ex:unit-group-functor
  - ex:double-dual-naturality
  - ex:abelianization-naturality
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Whether category language in algebra is only a new vocabulary, or a precise
way to track objects, homomorphisms, and diagrams?

## Learning Targets

- Define a category by objects, morphisms, identities, composition, and the two
  category axioms.
- Check the category axioms in `Grp`, `Ring`, and `R-Mod`.
- State the field caveat: fields form a category, but many ring-style
  constructions do not remain inside fields.
- Define a functor and prove functoriality in two algebraic examples.
- Define a natural transformation and verify a naturality square.
- Use category language only when the algebraic structure being preserved is
  explicit.

## Prerequisites

This chapter uses homomorphisms from
[[03-homomorphisms#def:abstract-algebra-homomorphisms|Homomorphisms]], quotient
groups from [[04-quotient-groups#def:commutator-subgroup|Quotient Groups]],
rings from [[06-rings#def:ring-with-identity|Rings]], modules from
[[09-modules#def:left-module|Modules]], and fields from
[[10-fields#def:field|Fields]]. Rings in this chapter are unital, and ring
homomorphisms preserve $1$ unless stated otherwise.

## Objections

One objection says that categories are too abstract for a first algebra book:
groups, rings, and modules already have their own definitions. Another says
that a commuting diagram proves nothing unless one expands it back into
element-wise equations.

## On The Contrary

A category does not erase algebraic structure. It records which objects are
allowed, which maps preserve the structure, and which diagrams express
compatibility.

## Main Answer

> [!def] Category {#def:category}
> A **category** $\mathcal C$ consists of objects, morphisms
> $\operatorname{Hom}_{\mathcal C}(A,B)$ between each ordered pair of objects,
> identity morphisms $\operatorname{id}_A:A\to A$, and a composition operation
> sending $f:A\to B$ and $g:B\to C$ to $g\circ f:A\to C$. The data must satisfy
> associativity,
> $$
> h\circ(g\circ f)=(h\circ g)\circ f,
> $$
> and identity laws,
> $$
> f\circ\operatorname{id}_A=f,\qquad
> \operatorname{id}_B\circ f=f.
> $$
> This is the standard categorical package used in algebra
> [cite: dummit-foote-abstract-algebra Appendix II].

The word "object" is deliberately neutral. In one category an object may be a
group; in another it may be a ring, a module, or a field. The word "morphism"
is also deliberately neutral. A morphism is not every function between the
underlying sets; it is the structure-preserving map selected by the category.

The category axioms are modest. They do not say every morphism is invertible.
They say only that legal maps can be composed, that composition has no
parenthesis ambiguity, and that every object has a do-nothing map.

> [!def] Algebraic categories used here {#def:algebraic-categories}
> This chapter uses the following concrete algebraic categories.
>
> | Category | Objects | Morphisms |
> | --- | --- | --- |
> | `Grp` | groups | group homomorphisms |
> | `Ring` | unital rings | unital ring homomorphisms |
> | `R-Mod` | left modules over a fixed unital ring $R$ | $R$-linear maps |
> | `Field` | fields | unital field homomorphisms |
>
> The field row is a caveat, not a promise that every ring construction remains
> a field construction. A unital homomorphism between fields is injective, and
> quotients, kernels, and free objects behave much less flexibly inside
> `Field` than inside `Ring`, `Grp`, or `R-Mod`
> [cite: dummit-foote-abstract-algebra Appendix II]
> [cite: dummit-foote-abstract-algebra Part II Ch. 7].

The fixed-ring notation in `R-Mod` matters. If the base ring changes, the
morphism condition changes. A map $f:M\to N$ in `R-Mod` must satisfy
$$
f(m+n)=f(m)+f(n),\qquad f(rm)=rf(m)
$$
for every $m,n\in M$ and $r\in R$. It is not merely a group homomorphism of
additive groups.

> [!prop] The standard algebraic examples are categories {#prop:algebraic-examples-are-categories}
> `Grp`, `Ring`, and `R-Mod` are categories with the objects and morphisms just
> listed.
> [!proof]
> In `Grp`, the identity function on a group is a group homomorphism because it
> preserves the product. If $\varphi:G\to H$ and $\psi:H\to K$ are group
> homomorphisms, then
> $$
> (\psi\circ\varphi)(xy)=\psi(\varphi(xy))
> =\psi(\varphi(x)\varphi(y))
> =\psi(\varphi(x))\psi(\varphi(y)),
> $$
> so the composite is again a group homomorphism. Associativity and identity
> laws come from ordinary function composition. The same proof pattern works
> in `Ring`: identity maps preserve $0$, $1$, addition, and multiplication, and
> composites of unital ring homomorphisms preserve the same data. In `R-Mod`,
> identity maps are $R$-linear, and a composite of $R$-linear maps is
> $R$-linear because
> $$
> (g\circ f)(rm)=g(rf(m))=r g(f(m)).
> $$
> Again, associativity and identities are inherited from functions.

> [!example] Checking the category axioms in `Grp` {#ex:grp-category-check}
> **Problem.** Verify that the two maps
> $\varphi:\mathbb Z\to\mathbb Z/6\mathbb Z$, $\varphi(n)=\overline n$, and
> $\psi:\mathbb Z/6\mathbb Z\to\mathbb Z/3\mathbb Z$,
> $\psi(\overline n)=\overline n$, compose as morphisms in `Grp`.
> **Setup.** All groups are written additively. The target of $\varphi$ is the
> source of $\psi$, so composition is type-correct.
> **Steps.**
> 1. Check that $\varphi(m+n)=\varphi(m)+\varphi(n)$.
> 2. Check that $\psi$ is well-defined and additive.
> 3. Compute $(\psi\circ\varphi)(n)$.
> 4. Check that the composite is still a group homomorphism.
> **Answer.** The composite sends $n$ to its residue class modulo $3$:
> $$
> (\psi\circ\varphi)(n)=\overline n\in\mathbb Z/3\mathbb Z.
> $$
> It is additive, so it is a morphism in `Grp`.
> **Check.** The example checks both the algebraic condition on morphisms and
> the categorical condition that composable morphisms have a legal composite.

### Functors

> [!def] Functor {#def:functor}
> A **functor** $F:\mathcal C\to\mathcal D$ sends each object $A$ of
> $\mathcal C$ to an object $F(A)$ of $\mathcal D$ and each morphism
> $f:A\to B$ to a morphism $F(f):F(A)\to F(B)$. It must preserve identities
> and composition:
> $$
> F(\operatorname{id}_A)=\operatorname{id}_{F(A)},\qquad
> F(g\circ f)=F(g)\circ F(f).
> $$
> [cite: dummit-foote-abstract-algebra Appendix II]

A functor is not a metaphor for similarity. It is a rule with two parts: one
part on objects, one part on morphisms. Both parts must be checked.
Here `Ab` denotes the category of abelian groups and group homomorphisms.

> [!prop] Two algebraic functors {#prop:forgetful-and-unit-functors}
> The forgetful rule $U:R\text{-Mod}\to\operatorname{Ab}$ sending an
> $R$-module to its additive abelian group is a functor. The unit-group rule
> $(-)^\times:\operatorname{Ring}\to\operatorname{Grp}$ sending a unital ring
> $A$ to its group of units $A^\times$ is also a functor.
> [!proof]
> For the forgetful functor, an $R$-linear map is already a homomorphism of
> additive abelian groups. The identity $R$-linear map becomes the identity
> group homomorphism, and a composite of $R$-linear maps has the same
> underlying composite as a group homomorphism. Thus identities and
> composition are preserved.
>
> For the unit functor, let $\alpha:A\to B$ be a unital ring homomorphism. If
> $u\in A^\times$, then $u v=1_A=v u$ for some $v\in A$. Applying $\alpha$
> gives
> $$
> \alpha(u)\alpha(v)=1_B=\alpha(v)\alpha(u),
> $$
> so $\alpha(u)$ is a unit of $B$. Hence $\alpha$ restricts to a group
> homomorphism $\alpha^\times:A^\times\to B^\times$. The identity ring map
> restricts to the identity on units. If $A\xrightarrow{\alpha}B
> \xrightarrow{\beta}C$, then $(\beta\circ\alpha)^\times
> =\beta^\times\circ\alpha^\times$ on every unit $u\in A^\times$. Thus the
> unit-group rule preserves identities and composition.

> [!example] Unit-group functor on a concrete ring map {#ex:unit-group-functor}
> **Problem.** Let $\rho:\mathbb Z\to\mathbb Z/5\mathbb Z$ be the quotient
> ring homomorphism. Compute the induced group homomorphism
> $\rho^\times:\mathbb Z^\times\to(\mathbb Z/5\mathbb Z)^\times$.
> **Setup.** The units of $\mathbb Z$ are $\{1,-1\}$. The units modulo $5$ are
> $\{\overline1,\overline2,\overline3,\overline4\}$.
> **Steps.**
> 1. Restrict $\rho$ to the units of $\mathbb Z$.
> 2. Check that the images are units modulo $5$.
> 3. Verify preservation of multiplication on the two-element group.
> **Answer.** The induced map is
> $$
> \rho^\times(1)=\overline1,\qquad
> \rho^\times(-1)=\overline4.
> $$
> **Check.** Since $(-1)^2=1$ and $\overline4^2=\overline1$ modulo $5$, the
> restricted map is a group homomorphism.

### Natural Transformations

> [!def] Natural transformation {#def:natural-transformation}
> Let $F,G:\mathcal C\to\mathcal D$ be functors. A **natural transformation**
> $\eta:F\Rightarrow G$ assigns to each object $A$ of $\mathcal C$ a morphism
> $\eta_A:F(A)\to G(A)$ in $\mathcal D$ such that for every morphism
> $f:A\to B$ in $\mathcal C$,
> $$
> G(f)\circ\eta_A=\eta_B\circ F(f).
> $$
> Equivalently, every naturality square commutes
> [cite: dummit-foote-abstract-algebra Appendix II].

The equation says that applying the component first and then transporting by
$G(f)$ gives the same result as transporting by $F(f)$ first and then applying
the component. Naturality is stronger than "there is a map for every object";
the maps must be compatible with every morphism in the source category.

> [!example] Double-dual evaluation is natural {#ex:double-dual-naturality}
> **Problem.** Let $R$ be a commutative ring and let $M^*=\operatorname{Hom}_R(M,R)$.
> Show that the maps $\eta_M:M\to M^{**}$ defined by
> $\eta_M(m)(\lambda)=\lambda(m)$ form a natural transformation from the
> identity functor on `R-Mod` to the double-dual functor.
> **Setup.** For an $R$-linear map $f:M\to N$, the double-dual map
> $f^{**}:M^{**}\to N^{**}$ is defined by
> $f^{**}(\Phi)(\mu)=\Phi(\mu\circ f)$ for $\mu\in N^*$.
> **Steps.**
> 1. Start with $m\in M$ and $\mu\in N^*$.
> 2. Compute $(f^{**}\circ\eta_M)(m)(\mu)$.
> 3. Compute $(\eta_N\circ f)(m)(\mu)$.
> 4. Compare the two expressions.
> **Answer.** Both sides equal $\mu(f(m))$:
> $$
> (f^{**}\eta_M(m))(\mu)=\eta_M(m)(\mu\circ f)
> =(\mu\circ f)(m)=\mu(f(m))=\eta_N(f(m))(\mu).
> $$
> Therefore $f^{**}\circ\eta_M=\eta_N\circ f$.
> **Check.** The square commutes for an arbitrary $R$-linear map $f$, so the
> components $\eta_M$ are natural, not merely object-by-object maps.

> [!example] Abelianization quotient maps are natural {#ex:abelianization-naturality}
> **Problem.** For each group $G$, let $q_G:G\to G/[G,G]$ be the quotient by
> the commutator subgroup. Show that the maps $q_G$ form a natural
> transformation from the identity functor on `Grp` to the abelianization
> functor followed by the inclusion of abelian groups into groups.
> **Setup.** A group homomorphism $f:G\to H$ sends commutators in $G$ to
> commutators in $H$, so it induces
> $f_{\operatorname{ab}}:G/[G,G]\to H/[H,H]$ by
> $f_{\operatorname{ab}}(g[G,G])=f(g)[H,H]$.
> **Steps.**
> 1. Apply $q_G$ to $g\in G$, then apply $f_{\operatorname{ab}}$.
> 2. Apply $f$ to $g$, then apply $q_H$.
> 3. Compare the two cosets in $H/[H,H]$.
> **Answer.** Both paths send $g$ to $f(g)[H,H]$:
> $$
> (f_{\operatorname{ab}}\circ q_G)(g)=f(g)[H,H]
> =(q_H\circ f)(g).
> $$
> Hence the naturality square commutes.
> **Check.** The square is not a slogan about quotients. It uses the concrete
> fact that homomorphisms carry commutators to commutators, so the induced map
> on quotient groups is well-defined [cite: dummit-foote-abstract-algebra Ch. 5].

### What Categories Add

> [!def] Category-theoretic viewpoint in algebra {#def:abstract-algebra-categories}
> A category-theoretic statement in abstract algebra names the algebraic
> category, the morphisms allowed in it, the functor or natural transformation
> under discussion, and the diagram whose commutativity expresses the algebraic
> compatibility.

This viewpoint is useful because the same construction can appear in several
algebraic settings. Forgetting scalar multiplication sends modules to abelian
groups. Taking units sends rings to groups. Abelianization sends groups to
abelian groups. A naturality square states that these rules commute with the
homomorphisms already allowed in the relevant categories.

It is also useful because it prevents type errors. A quotient group belongs in
`Grp`; a quotient ring belongs in `Ring`; a quotient module belongs in `R-Mod`.
A quotient of a field by a nonzero ideal is not a new field example. Since a
field has only the ideals $0$ and the whole field, quotienting fields is not a
field-building mechanism in the same way quotienting rings is a ring-building
mechanism.

> [!thm] Categories Test {#thm:abstract-algebra-categories-test}
> A category-theoretic solution in this book is complete only when it states
> the category, verifies the relevant identity and composition laws or cites a
> previously checked algebraic category, proves functoriality when a functor is
> introduced, and verifies the naturality square when a natural transformation
> is claimed.
> [!proof]
> The category fixes the object and morphism types. The identity and
> composition checks ensure that diagrams can be composed without leaving the
> category. Functoriality ensures that a rule respects identities and
> composition rather than acting only on objects. Naturality ensures that the
> chosen component maps commute with every allowed morphism. These are exactly
> the checks needed to make categorical language a precise algebraic claim.

## Common Failure Modes

The first failure is using all set functions as morphisms. A function
$G\to H$ between groups is a morphism in `Grp` only if it preserves the group
operation. The second failure is changing categories mid-proof. A map may be a
group homomorphism on additive groups but fail to be $R$-linear. The third
failure is treating fields as if they behaved like all rings under quotients
and free constructions. Fields form a category, but it is not the same working
environment as `Ring`.

## Exercises

**Exercise 1 {#exr:grp-category-axioms}.** In `Grp`, prove directly that the
identity map on a group is a morphism and that the composite of two group
homomorphisms is a group homomorphism.

**Exercise 2 {#exr:rmod-category-axioms}.** Let $R$ be a unital ring. Prove
that `R-Mod` is a category by checking identity maps, composition, and
associativity.

**Exercise 3 {#exr:unit-functor-proof}.** Prove functoriality of
$(-)^\times:\operatorname{Ring}\to\operatorname{Grp}$ without using element
orders. Your proof must check identities and composition.

**Exercise 4 {#exr:double-dual-square}.** For a commutative ring $R$, an
$R$-linear map $f:M\to N$, and $\eta_M:M\to M^{**}$ defined by evaluation,
write the naturality square and prove it commutes.

**Exercise 5 {#exr:field-category-caveat}.** Diagnose this claim:
"Because fields are rings, the category of fields has the same quotient
behavior as `Ring`." State what is true and what is false.

**Exercise 6 {#exr:abelianization-square}.** Let $f:G\to H$ be a group
homomorphism. Prove that $f$ induces
$f_{\operatorname{ab}}:G/[G,G]\to H/[H,H]$ and that
$f_{\operatorname{ab}}\circ q_G=q_H\circ f$.

## Solutions

**Solution 1 {#sol:grp-category-axioms}.** For a group $G$, the identity map
preserves multiplication because $\operatorname{id}_G(xy)=xy
=\operatorname{id}_G(x)\operatorname{id}_G(y)$. If
$\varphi:G\to H$ and $\psi:H\to K$ are homomorphisms, then
$(\psi\circ\varphi)(xy)=\psi(\varphi(x)\varphi(y))
=\psi(\varphi(x))\psi(\varphi(y))$. Thus the composite is a homomorphism.
Associativity and identity laws are those of ordinary function composition.

**Solution 2 {#sol:rmod-category-axioms}.** The identity map on an
$R$-module is additive and satisfies $\operatorname{id}(rm)=r\operatorname{id}(m)$.
If $f:M\to N$ and $g:N\to P$ are $R$-linear, then $g\circ f$ is additive and
$(g\circ f)(rm)=g(rf(m))=r g(f(m))$. Function composition is associative, and
identity functions act as left and right identities. Therefore `R-Mod` is a
category.

**Solution 3 {#sol:unit-functor-proof}.** A unital ring homomorphism
$\alpha:A\to B$ sends a unit $u$ with inverse $v$ to a unit $\alpha(u)$ with
inverse $\alpha(v)$, since $\alpha(u)\alpha(v)=\alpha(1_A)=1_B$ and similarly
on the other side. Thus $\alpha$ restricts to a group homomorphism
$\alpha^\times:A^\times\to B^\times$. The identity ring homomorphism restricts
to the identity group homomorphism on units. For
$A\xrightarrow{\alpha}B\xrightarrow{\beta}C$, both
$(\beta\circ\alpha)^\times$ and $\beta^\times\circ\alpha^\times$ send
$u$ to $\beta(\alpha(u))$. Hence identities and composition are preserved.

**Solution 4 {#sol:double-dual-square}.** The square is
$$
\begin{array}{ccc}
M & \xrightarrow{\eta_M} & M^{**} \\
{\scriptstyle f}\downarrow && \downarrow{\scriptstyle f^{**}}\\
N & \xrightarrow{\eta_N} & N^{**}.
\end{array}
$$
For $m\in M$ and $\mu\in N^*$,
$(f^{**}\eta_M(m))(\mu)=\eta_M(m)(\mu\circ f)=\mu(f(m))$, while
$(\eta_N f(m))(\mu)=\mu(f(m))$. The two paths agree on every $\mu$, so the
square commutes.

**Solution 5 {#sol:field-category-caveat}.** It is true that fields with
unital field homomorphisms form a category: identity maps and composites are
field homomorphisms. It is false that quotient behavior matches `Ring`.
A field has only two ideals, $0$ and the whole field, so quotienting does not
produce the range of examples that quotient rings do. Also, a unital
homomorphism between fields is injective, so kernels are not used the same way
as in general ring theory.

**Solution 6 {#sol:abelianization-square}.** A homomorphism sends a commutator
$[x,y]$ in $G$ to $[f(x),f(y)]$ in $H$, so it sends $[G,G]$ into $[H,H]$.
Therefore the formula
$f_{\operatorname{ab}}(g[G,G])=f(g)[H,H]$ is well-defined. Then for each
$g\in G$,
$(f_{\operatorname{ab}}\circ q_G)(g)=f(g)[H,H]=(q_H\circ f)(g)$.
Thus the naturality square commutes.

## Replies

To the first objection: categories do not replace groups, rings, or modules.
They make explicit which homomorphisms are being used and which constructions
respect them. To the second: a commuting diagram is not an escape from
element-wise algebra. It is a compact record of the element-wise compatibility
already checked.
