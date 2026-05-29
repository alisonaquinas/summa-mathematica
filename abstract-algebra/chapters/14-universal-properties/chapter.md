---
title: Universal Properties
status: tested
sources:
  - abstract-algebra-repo-derived
  - dummit-foote-abstract-algebra Appendix II; Part I Ch. 6; Part II Ch. 7; Part III Ch. 10
  - judson-aata Ch. 10-11 and Ch. 20
  - pinter-book-of-abstract-algebra Ch. 12-16, Ch. 18-20, and Ch. 28
kg_deps:
  def:universal-property:
    - 13-categories#def:category
  thm:unique-isomorphism-principle:
    - def:universal-property
  def:product:
    - def:universal-property
    - 13-categories#def:category
  def:coproduct:
    - def:universal-property
    - 13-categories#def:category
  def:limits-colimits:
    - def:product
    - def:coproduct
  def:equalizer-pullback:
    - def:limits-colimits
  def:pushout-coequalizer:
    - def:limits-colimits
  thm:quotient-group-universal-property:
    - def:universal-property
    - 04-quotient-groups#def:quotient-group
  thm:quotient-ring-universal-property:
    - def:universal-property
    - 07-ideals-and-quotients#def:quotient-ring
  def:free-object:
    - def:universal-property
    - 13-categories#def:functor
  thm:free-module-universal-property:
    - def:free-object
    - 09-modules#def:free-module-basis
  thm:free-group-universal-property:
    - def:free-object
    - 01-groups#def:abstract-algebra-groups
  thm:tensor-product-universal-property:
    - def:universal-property
    - 09-modules#def:tensor-product-intro
  def:adjunction:
    - def:free-object
    - thm:tensor-product-universal-property
  def:yoneda-preview:
    - def:universal-property
    - 13-categories#def:functor
  def:abstract-algebra-universal-properties:
    - def:universal-property
    - def:product
    - def:coproduct
    - def:free-object
  thm:abstract-algebra-universal-properties-test:
    - thm:unique-isomorphism-principle
    - thm:quotient-group-universal-property
    - thm:quotient-ring-universal-property
    - thm:tensor-product-universal-property
exports:
  - def:universal-property
  - thm:unique-isomorphism-principle
  - def:product
  - def:coproduct
  - def:limits-colimits
  - def:equalizer-pullback
  - def:pushout-coequalizer
  - thm:quotient-group-universal-property
  - thm:quotient-ring-universal-property
  - def:free-object
  - thm:free-module-universal-property
  - thm:free-group-universal-property
  - thm:tensor-product-universal-property
  - def:adjunction
  - def:yoneda-preview
  - def:abstract-algebra-universal-properties
  - thm:abstract-algebra-universal-properties-test
  - ex:product-zmod-projections
  - ex:module-coproduct-direct-sum
  - ex:equalizer-kernel-like
  - ex:pushout-amalgamated-modules
  - ex:quotient-group-factor-map
  - ex:quotient-ring-factor-map
  - ex:free-module-extension
  - ex:free-group-extension
  - ex:tensor-factor-map
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Whether a universal property is only elegant language, or a practical way to
construct algebraic objects by their maps.

## Learning Targets

- State a universal property with its data, existence clause, and unique
  factorization clause.
- Use products and coproducts by their projection and injection maps.
- Recognize products, equalizers, and pullbacks as limits, and coproducts,
  coequalizers, and pushouts as colimits.
- State quotient group and quotient ring universal properties with explicit
  factor maps.
- Use free modules and free groups as objects that extend set maps uniquely.
- State the tensor product universal property for bilinear maps.
- Explain uniqueness up to unique isomorphism.
- Recognize free-forgetful and tensor-Hom adjunctions as systematic forms of
  the same factorization idea.
- State the Yoneda idea as a preview: an object is determined by its maps to
  or from all test objects.

## Prerequisites

This chapter uses categories and functors from
[[13-categories#def:category|Categories]], quotient groups from
[[04-quotient-groups#def:quotient-group|Quotient Groups]], quotient rings from
[[07-ideals-and-quotients#def:quotient-ring|Ideals and Quotients]], and modules
and tensor products from [[09-modules#def:tensor-product-intro|Modules]].
Rings are unital. Tensor products are over a commutative ring unless stated
otherwise.

## Objections

One objection says that a universal property hides the actual construction:
instead of seeing the elements of $G/N$ or $M\otimes_R N$, the learner sees a
diagram. Another says that uniqueness is too weak, since it identifies an
object only up to isomorphism rather than by a chosen formula.

## On The Contrary

A universal property is a stronger specification than a display of elements.
It says exactly which maps into or out of the object are allowed, and it
forces every other object with the same mapping behavior to be uniquely
isomorphic to it [cite: dummit-foote-abstract-algebra Appendix II].

## Main Answer

> [!def] Universal property {#def:universal-property}
> A **universal property** specifies an object $U$, structure maps attached to
> $U$, and a factorization rule: for every competing datum of the same type,
> there exists a unique morphism through $U$ making the required equations or
> diagram commute. The existence part says a factor map can be built. The
> uniqueness part says no second factor map can satisfy the same equations.

Universal properties come in two directions. A product receives a unique map
from any object carrying compatible maps to the factors. A coproduct sends a
unique map to any object receiving compatible maps from the summands. Quotients
force maps to kill a specified normal subgroup or ideal. Free objects extend
plain set maps into structure-preserving maps. Tensor products turn bilinear
maps into linear maps.

The common template is:

1. name the category and morphisms;
2. name the structure maps;
3. state the condition on a competing object or map;
4. write the unique factor map;
5. verify the defining equations.

> [!thm] Uniqueness up to unique isomorphism {#thm:unique-isomorphism-principle}
> If two objects satisfy the same universal property with the same external
> data, then there is a unique isomorphism between them compatible with the
> structure maps.
> [!proof]
> Let $U$ and $U'$ both satisfy the property. Apply the property of $U$ to
> the structure data on $U'$; this gives a unique compatible map
> $a:U'\to U$. Apply the property of $U'$ to the structure data on $U$; this
> gives a unique compatible map $b:U\to U'$. The composite $a\circ b:U\to U$
> has the same compatibility as $\operatorname{id}_U$, so uniqueness forces
> $a\circ b=\operatorname{id}_U$. Similarly
> $b\circ a=\operatorname{id}_{U'}$. Thus $a$ and $b$ are inverse
> isomorphisms. The same uniqueness clause also shows that no other compatible
> isomorphism can exist.

This is why universal properties identify objects "up to unique isomorphism."
One may still use a concrete construction, but the construction is not the
meaning of the object. The mapping property is.

### Products

> [!def] Product {#def:product}
> Let $A$ and $B$ be objects of a category $\mathcal C$. A **product** of
> $A$ and $B$ is an object $A\times B$ with projections
> $\pi_A:A\times B\to A$ and $\pi_B:A\times B\to B$ such that for every
> object $X$ and every pair of morphisms $f:X\to A$, $g:X\to B$, there
> exists a unique morphism
> $$
> \langle f,g\rangle:X\to A\times B
> $$
> satisfying $\pi_A\circ\langle f,g\rangle=f$ and
> $\pi_B\circ\langle f,g\rangle=g$.

The diagram is
$$
\begin{array}{ccccc}
&& X &&\\
& {}^{f}\swarrow && \searrow^{g} &\\
A && \xleftarrow{\ \pi_A\ } A\times B \xrightarrow{\ \pi_B\ } && B .
\end{array}
$$
The missing arrow is the unique map $\langle f,g\rangle$ from $X$ to
$A\times B$. In `Grp`, `Ring`, and `R-Mod`, the usual Cartesian product with
coordinatewise operations has this property [cite: dummit-foote-abstract-algebra
Appendix II].

> [!example] Product factor map for residue groups {#ex:product-zmod-projections}
> **Problem.** In `Grp`, factor maps from $\mathbb Z$ to $\mathbb Z/4\mathbb Z$ and $\mathbb Z/6\mathbb Z$ through their product.
> **Setup.** Let $f(n)=\overline n\pmod 4$ and $g(n)=\overline{2n}\pmod 6$.
> **Steps.**
> 1. Define $u:\mathbb Z\to \mathbb Z/4\mathbb Z\times\mathbb Z/6\mathbb Z$ by $u(n)=(\overline n,\overline{2n})$.
> 2. Check that $u$ is a group homomorphism because both coordinates are.
> 3. Check that $\pi_1u=f$ and $\pi_2u=g$.
> 4. If $v$ has the same two projection equations, then $v(n)=(f(n),g(n))=u(n)$ for every $n$.
> **Answer.** The unique factor map is $u(n)=(\overline n,\overline{2n})$.
> **Check.** Projection equations give existence, and coordinate equality gives uniqueness.

### Coproducts

> [!def] Coproduct {#def:coproduct}
> Let $A$ and $B$ be objects of a category $\mathcal C$. A **coproduct** of
> $A$ and $B$ is an object $A\amalg B$ with injections
> $\iota_A:A\to A\amalg B$ and $\iota_B:B\to A\amalg B$ such that for every
> object $X$ and every pair of morphisms $f:A\to X$, $g:B\to X$, there
> exists a unique morphism
> $$
> [f,g]:A\amalg B\to X
> $$
> satisfying $[f,g]\circ\iota_A=f$ and $[f,g]\circ\iota_B=g$.

The arrows reverse the product diagram:
$$
\begin{array}{ccccc}
A && \xrightarrow{\ \iota_A\ } A\amalg B \xleftarrow{\ \iota_B\ } && B\\
& {}_{f}\searrow && \swarrow_{g} &\\
&& X . &&
\end{array}
$$
In `R-Mod`, the coproduct is the direct sum. For finitely many modules, the
underlying set of $M\oplus N$ can be identified with $M\times N$, but the
universal property is different: coproducts control maps out, not maps in.
In `Grp`, the coproduct is the free product $G*H$
[cite: dummit-foote-abstract-algebra Part I Ch. 6].

The product/coproduct distinction is a direction test:
$$
\begin{array}{c|c}
\text{Product} & \text{Coproduct}\\ \hline
X\xrightarrow{\ \langle f,g\rangle\ }A\times B
\xrightarrow{\ \pi_A,\pi_B\ }A,B
&
A,B\xrightarrow{\ \iota_A,\iota_B\ }A\amalg B
\xrightarrow{\ [f,g]\ }X\\
\text{one map into the product} & \text{one map out of the coproduct}
\end{array}
$$
Forgetting this arrow direction is the fastest way to use the wrong universal
property.

> [!example] Direct sum as a module coproduct {#ex:module-coproduct-direct-sum}
> **Problem.** Use the coproduct property of $\mathbb Z/2\mathbb Z\oplus\mathbb Z/3\mathbb Z$ in `Z-Mod`.
> **Setup.** Let $X=\mathbb Z/6\mathbb Z$. Define $f(\overline1\pmod2)=\overline3$ and $g(\overline1\pmod3)=\overline2$.
> **Steps.**
> 1. Both maps are $\mathbb Z$-linear because the proposed images have orders dividing $2$ and $3$, respectively.
> 2. Define $h(a,b)=f(a)+g(b)$.
> 3. Check $h\iota_1=f$ and $h\iota_2=g$.
> 4. Any $\mathbb Z$-linear map from the direct sum with those restrictions must send $(a,b)$ to $f(a)+g(b)$.
> **Answer.** The unique coproduct factor is $h(a,b)=f(a)+g(b)$.
> **Check.** The injections determine the map out of the direct sum.

### Limits And Colimits

Products and coproducts are the first examples of a broader pattern. A
**limit** maps into a diagram in the most efficient compatible way. A
**colimit** maps out of a diagram in the most efficient compatible way.

> [!def] Limits and colimits {#def:limits-colimits}
> A limit of a diagram is an object with maps to the diagram objects such that
> every other compatible cone factors uniquely through it. A colimit is the
> dual notion: it has maps from the diagram objects, and every compatible
> cocone factors uniquely out of it.

> [!def] Equalizers and pullbacks {#def:equalizer-pullback}
> For parallel morphisms $f,g:A\to B$, an **equalizer** is a morphism
> $e:E\to A$ with $fe=ge$ such that every $h:X\to A$ with $fh=gh$ factors
> uniquely through $e$. A **pullback** of $A\xrightarrow f C\xleftarrow g B$
> is an object $P$ with maps $P\to A$ and $P\to B$ whose composites to $C$
> agree, universal among such compatible pairs.

In groups, the equalizer of $f,g:G\to H$ is
$$
\{x\in G:f(x)=g(x)\}.
$$
If $g$ is the zero map in an abelian category, this is the kernel-like object
of $f$.

> [!example] Equalizer as a kernel-like subgroup {#ex:equalizer-kernel-like}
> **Problem.** In `Grp`, find the equalizer of
> $f,g:\mathbb Z\to\mathbb Z/6\mathbb Z$ where
> $f(n)=\overline n$ and $g(n)=\overline{3n}$.
> **Setup.** Equalizer means all integers where the two maps agree.
> **Steps.**
> 1. Solve $\overline n=\overline{3n}$ modulo $6$.
> 2. This is $2n\equiv0\pmod6$, hence $3\mid n$.
> 3. The inclusion $3\mathbb Z\hookrightarrow\mathbb Z$ is universal among maps landing where $f$ and $g$ agree.
> **Answer.** The equalizer is $3\mathbb Z\hookrightarrow\mathbb Z$.
> **Check.** This is a subgroup of the domain, not a quotient of the codomain.

> [!def] Coequalizers and pushouts {#def:pushout-coequalizer}
> A **coequalizer** of parallel morphisms $f,g:A\to B$ is a morphism
> $q:B\to Q$ with $qf=qg$, universal among maps out of $B$ that identify
> $f(a)$ with $g(a)$. A **pushout** of $A\xleftarrow f C\xrightarrow g B$
> is the dual of a pullback: it glues $A$ and $B$ along the common data from
> $C$ and is universal among objects receiving compatible maps from $A$ and
> $B$.

In modules, a pushout can be built from a direct sum by quotienting the
relations that force the two copies of the shared module to agree.

> [!example] Pushout by quotienting a direct sum {#ex:pushout-amalgamated-modules}
> **Problem.** In `Z-Mod`, form the pushout of
> $\mathbb Z\xleftarrow{\times2}\mathbb Z\xrightarrow{\times3}\mathbb Z$.
> **Setup.** Start with $\mathbb Z\oplus\mathbb Z$ and impose
> $(2c,0)=(0,3c)$ for every $c\in\mathbb Z$.
> **Steps.**
> 1. The relation submodule is generated by $(2,-3)$.
> 2. The pushout is $(\mathbb Z\oplus\mathbb Z)/\langle(2,-3)\rangle$.
> 3. Since $\gcd(2,3)=1$, this quotient is isomorphic to $\mathbb Z$.
> **Answer.** The pushout is a copy of $\mathbb Z$, with the two incoming
> maps compatible because $2$ from the left equals $3$ from the right.
> **Check.** Pushout is a colimit: it receives maps from the two outer
> modules after forcing agreement on the shared middle module.

### Quotients

Quotient objects are universal among maps that make specified elements vanish.
The quotient map is not just a convenient projection; it is the initial map
with that killing condition.

> [!thm] Quotient group universal property {#thm:quotient-group-universal-property}
> Let $N\trianglelefteq G$ and let $q:G\to G/N$ be the quotient map. If
> $\varphi:G\to H$ is a group homomorphism with $N\subseteq\ker\varphi$, then
> there exists a unique group homomorphism
> $\overline\varphi:G/N\to H$ such that
> $\overline\varphi\circ q=\varphi$. It is given by
> $\overline\varphi(gN)=\varphi(g)$ [cite: judson-aata Ch. 10-11]
> [cite: pinter-book-of-abstract-algebra Ch. 15-16].
> [!proof]
> The formula is well defined: if $gN=g'N$, then $g'^{-1}g\in N$, hence
> $\varphi(g'^{-1}g)=e_H$, so $\varphi(g)=\varphi(g')$. The formula is a
> homomorphism because
> $\overline\varphi(gN\cdot hN)=\varphi(gh)=\varphi(g)\varphi(h)$. It
> satisfies $\overline\varphi(q(g))=\varphi(g)$. If $\psi:G/N\to H$ also
> satisfies $\psi q=\varphi$, then
> $\psi(gN)=\psi(q(g))=\varphi(g)=\overline\varphi(gN)$ for every coset.
> Thus the factor map is unique.

> [!example] Quotient group factor map {#ex:quotient-group-factor-map}
> **Problem.** Factor $\varphi:\mathbb Z\to\mathbb Z/15\mathbb Z$, $\varphi(n)=\overline{5n}$, through $\mathbb Z/6\mathbb Z$.
> **Setup.** The kernel contains $6\mathbb Z$, since $\varphi(6k)=\overline{30k}=\overline0$ modulo $15$.
> **Steps.**
> 1. Let $q:\mathbb Z\to\mathbb Z/6\mathbb Z$ be the quotient map.
> 2. Define $\overline\varphi(\overline n\pmod6)=\overline{5n}\pmod{15}$.
> 3. If $n-m$ is divisible by $6$, then $5(n-m)$ is divisible by $30$, hence by $15$; so the formula is well defined.
> 4. Check $\overline\varphi q=\varphi$.
> **Answer.** The unique factor map is $\overline\varphi(\overline n)=\overline{5n}$.
> **Check.** Uniqueness follows because every class in $\mathbb Z/6\mathbb Z$ is $q(n)$ for some $n$.

> [!thm] Quotient ring universal property {#thm:quotient-ring-universal-property}
> Let $I$ be a two-sided ideal of a unital ring $R$, and let
> $q:R\to R/I$ be the quotient homomorphism. If
> $\varphi:R\to S$ is a unital ring homomorphism with
> $I\subseteq\ker\varphi$, then there exists a unique unital ring homomorphism
> $\overline\varphi:R/I\to S$ such that
> $\overline\varphi\circ q=\varphi$. It is given by
> $\overline\varphi(r+I)=\varphi(r)$ [cite: dummit-foote-abstract-algebra
> Part II Ch. 7] [cite: pinter-book-of-abstract-algebra Ch. 18-20].
> [!proof]
> If $r+I=r'+I$, then $r-r'\in I\subseteq\ker\varphi$, so
> $\varphi(r)=\varphi(r')$. Hence the formula is well defined. Addition,
> multiplication, and $1$ are preserved because $\varphi$ preserves them in
> $R$. The equation $\overline\varphi q=\varphi$ holds by definition. Any
> other map satisfying this equation agrees on every coset $r+I=q(r)$, so it
> is the same map.

> [!example] Quotient ring factor map {#ex:quotient-ring-factor-map}
> **Problem.** Factor evaluation through a quotient of $\mathbb Z[x]$.
> **Setup.** Let $\varphi:\mathbb Z[x]\to\mathbb F_3$ send a polynomial to its value at $1$ modulo $3$. Let $I=(3,x-1)$.
> **Steps.**
> 1. The generators $3$ and $x-1$ both map to $0$, so $I\subseteq\ker\varphi$.
> 2. Let $q:\mathbb Z[x]\to\mathbb Z[x]/I$ be the quotient map.
> 3. Define $\overline\varphi(f(x)+I)=f(1)\pmod3$.
> 4. The quotient universal property gives the unique ring map with $\overline\varphi q=\varphi$.
> **Answer.** The factor map sends the coset of $f(x)$ to $f(1)$ in $\mathbb F_3$.
> **Check.** Changing $f$ by an element of $(3,x-1)$ changes $f(1)$ by a multiple of $3$, so the formula is well defined.

### Free Objects

> [!def] Free object {#def:free-object}
> Let $U:\mathcal A\to\operatorname{Set}$ be a forgetful functor from an
> algebraic category to sets. A **free object on a set $S$** is an object
> $F(S)$ of $\mathcal A$ with a function $\eta:S\to U(F(S))$ such that for
> every object $A$ of $\mathcal A$ and every function $f:S\to U(A)$, there
> exists a unique morphism $\widetilde f:F(S)\to A$ in $\mathcal A$ with
> $U(\widetilde f)\eta=f$.

The point is not that $F(S)$ has no relations at all. It has exactly the
relations forced by the algebraic category and no extra relations among the
chosen generators.

> [!thm] Free module universal property {#thm:free-module-universal-property}
> For a unital ring $R$ and a set $S$, the free $R$-module
> $R^{(S)}$ consists of finitely supported functions $S\to R$. The map
> $\eta:S\to R^{(S)}$ sending $s$ to the basis vector $e_s$ has this property:
> every function $f:S\to M$ into an $R$-module $M$ extends uniquely to an
> $R$-linear map $\widetilde f:R^{(S)}\to M$, with
> $\widetilde f(e_s)=f(s)$ [cite: dummit-foote-abstract-algebra Part III
> Ch. 10] [cite: judson-aata Ch. 20].
> [!proof]
> Existence is given by the finite formula
> $$
> \widetilde f\left(\sum_{s\in S} r_s e_s\right)
> =\sum_{s\in S} r_s f(s),
> $$
> where all but finitely many $r_s$ are zero. This formula is $R$-linear.
> If $T:R^{(S)}\to M$ is $R$-linear and $T(e_s)=f(s)$ for each $s$, then
> $T$ must have the same value on every finite linear combination of basis
> vectors. Hence $T=\widetilde f$.

> [!example] Extending a function from a basis set {#ex:free-module-extension}
> **Problem.** Extend a function from three symbols to a $\mathbb Z$-linear map.
> **Setup.** Let $S=\{a,b,c\}$ and let $f:S\to\mathbb Z/10\mathbb Z$ be given by $f(a)=\overline2$, $f(b)=\overline3$, and $f(c)=\overline5$.
> **Steps.**
> 1. Identify the free module on $S$ with $\mathbb Z^3$ using basis $e_a,e_b,e_c$.
> 2. Define $\widetilde f(x,y,z)=\overline{2x+3y+5z}$.
> 3. Check that this map sends $e_a,e_b,e_c$ to the required values.
> 4. Any $\mathbb Z$-linear map with those basis values must use the same formula on every $(x,y,z)$.
> **Answer.** The unique extension is $\widetilde f(x,y,z)=\overline{2x+3y+5z}$.
> **Check.** The uniqueness clause uses the basis representation in the free module, not a calculation special to $\mathbb Z/10\mathbb Z$.

> [!thm] Free group universal property {#thm:free-group-universal-property}
> For a set $S$, the free group $F(S)$ with inclusion
> $\eta:S\to F(S)$ satisfies this property: every function $f:S\to H$ into a
> group $H$ extends uniquely to a group homomorphism
> $\widetilde f:F(S)\to H$ with $\widetilde f(\eta(s))=f(s)$ for all
> $s\in S$ [cite: dummit-foote-abstract-algebra Part I Ch. 6].

This statement is the group analogue of the free-module property. The
difference is that a free group uses reduced words and inverses, not finite
linear combinations.

> [!example] Free group evaluation {#ex:free-group-extension}
> **Problem.** Evaluate a word using the universal property of a free group.
> **Setup.** Let $F(a,b)$ be the free group on $\{a,b\}$. Let $H=\mathbb Z/7\mathbb Z$ under addition, and choose the function $a\mapsto\overline2$, $b\mapsto\overline5$.
> **Steps.**
> 1. The free group property gives a unique homomorphism $\widetilde f:F(a,b)\to H$ extending those two choices.
> 2. Since $H$ is written additively, inverses become negatives.
> 3. Compute $\widetilde f(ab^{-1}a^3)=\overline2-\overline5+3\overline2$.
> 4. Reduce modulo $7$.
> **Answer.** $\widetilde f(ab^{-1}a^3)=\overline3$.
> **Check.** No relation such as $ab=ba$ was assumed in $F(a,b)$. The calculation occurs only after the word is mapped into the abelian target.

### Tensor Products

> [!thm] Tensor product universal property {#thm:tensor-product-universal-property}
> Let $R$ be a commutative ring and let $M,N$ be $R$-modules. A tensor product
> of $M$ and $N$ is an $R$-module $M\otimes_R N$ with an $R$-bilinear map
> $\tau:M\times N\to M\otimes_R N$, written $\tau(m,n)=m\otimes n$, such
> that for every $R$-module $P$ and every $R$-bilinear map
> $b:M\times N\to P$, there exists a unique $R$-linear map
> $\widetilde b:M\otimes_R N\to P$ satisfying
> $\widetilde b(m\otimes n)=b(m,n)$ [cite: dummit-foote-abstract-algebra
> Part III Ch. 10].

The diagram is
$$
\begin{array}{ccc}
M\times N & \xrightarrow{\tau} & M\otimes_R N\\
& {}_{b}\searrow & \downarrow{\scriptstyle \widetilde b}\\
&& P .
\end{array}
$$
The diagonal map $b$ is bilinear. The vertical factor map
$\widetilde b$ is linear. The tensor product is exactly the object that
turns every bilinear map out of $M\times N$ into one linear map out of
$M\otimes_R N$.

> [!example] Tensor factor map {#ex:tensor-factor-map}
> **Problem.** Factor a bilinear map through $(\mathbb Z/2\mathbb Z)\otimes_{\mathbb Z}(\mathbb Z/4\mathbb Z)$.
> **Setup.** Define $b(\overline a,\overline c)=\overline{ac}\in\mathbb Z/2\mathbb Z$, where $\overline a$ is modulo $2$ and $\overline c$ is modulo $4$.
> **Steps.**
> 1. The formula is biadditive and is compatible with integer scalars.
> 2. The tensor universal property gives a unique homomorphism $\widetilde b$ to $\mathbb Z/2\mathbb Z$.
> 3. It is determined by $\widetilde b(\overline1\otimes\overline1)=\overline1$.
> 4. Every simple tensor is handled by linearity from this value.
> **Answer.** The factor map sends $\overline1\otimes\overline1$ to $\overline1$.
> **Check.** The original map is bilinear on a product of modules; the factor map is linear on the tensor product.

### Adjunctions

> [!def] Adjunction {#def:adjunction}
> An **adjunction** between functors $F:\mathcal C\to\mathcal D$ and
> $U:\mathcal D\to\mathcal C$ is a natural bijection
> $$
> \operatorname{Hom}_{\mathcal D}(F(C),D)
> \cong
> \operatorname{Hom}_{\mathcal C}(C,U(D)).
> $$
> It means that maps out of $F(C)$ in $\mathcal D$ carry the same information
> as maps out of $C$ after forgetting structure.

Free objects are the first algebraic adjunction. The free-module construction
is left adjoint to the forgetful functor $U:R\text{-Mod}\to\operatorname{Set}$:
$$
\operatorname{Hom}_{R\text{-Mod}}(R^{(S)},M)
\cong
\operatorname{Set}(S,U(M)).
$$
The free-group construction gives
$$
\operatorname{Hom}_{\operatorname{Grp}}(F(S),H)
\cong
\operatorname{Set}(S,U(H)).
$$
Tensor products also lead to an adjunction:
$$
\operatorname{Hom}_R(M\otimes_R N,P)
\cong
\operatorname{Bilin}_R(M,N;P),
$$
and, in a fuller module theory, to the Hom-tensor adjunction
$\operatorname{Hom}_R(M\otimes_R N,P)\cong
\operatorname{Hom}_R(M,\operatorname{Hom}_R(N,P))$ under the usual module
hypotheses. This chapter uses the idea only as an introduction: an adjunction
packages a universal property into a natural family of bijections.

### Yoneda Preview

> [!def] Yoneda orientation {#def:yoneda-preview}
> The Yoneda idea says that an object of a category is determined, up to unique
> isomorphism, by how every test object maps into it. Dually, it is determined
> by how it maps into every test object. In symbols, the functor
> $\operatorname{Hom}_{\mathcal C}(-,A)$ remembers all incoming maps to $A$.

This is not used as a computational theorem in this book. It explains why
universal properties are powerful: they describe an object by its complete
mapping behavior. Products, quotients, free objects, and tensor products are
small concrete instances of this larger principle.

> [!def] Universal properties chapter anchor {#def:abstract-algebra-universal-properties}
> Universal-property arguments in abstract algebra define objects by their
> unique mapping behavior. Products, coproducts, limits, colimits, quotients,
> free objects, and tensor products are standard examples: each states
> existence of a factor map, uniqueness of that factor map, and the equations
> the factor map must satisfy.

> [!thm] Universal Properties Test {#thm:abstract-algebra-universal-properties-test}
> A solution using a universal property is complete only when it names the
> category, states the structure maps, states the allowed competing data,
> constructs or names the factor map, proves the required diagram equations,
> proves uniqueness, and records the relevant hypotheses.
> [!proof]
> The category fixes which objects and morphisms are legal. The structure maps
> identify the universal object. The competing data tell which maps must
> factor. The diagram equations prove existence of the claimed factorization.
> The uniqueness argument prevents two different maps from satisfying the same
> role. Hypotheses such as normality, ideal containment, freeness, bilinearity,
> diagram compatibility, and commutativity of the base ring are exactly what
> make the factor maps well defined.

## Common Failure Modes

- Giving a construction but omitting the factorization rule.
- Proving existence of a factor map but not uniqueness.
- Forgetting the category, so product and coproduct directions get reversed.
- Factoring a quotient map without checking that the normal subgroup or ideal
  lies in the kernel.
- Treating a tensor product as a Cartesian product instead of as the target of
  a universal bilinear map.
- Calling a generated object free while ignoring extra relations.
- Calling a square a pullback or pushout without checking the universal
  factorization property.
- Treating Yoneda as a new construction rather than a statement about all maps
  into or out of an object.

## Exercises

**Exercise 1 {#exr:product-factor-map}.** In `Grp`, let
$f:\mathbb Z\to\mathbb Z/8\mathbb Z$ be $f(n)=\overline{3n}$ and let
$g:\mathbb Z\to\mathbb Z/5\mathbb Z$ be $g(n)=\overline n$. Use the product
universal property to construct the unique map to
$\mathbb Z/8\mathbb Z\times\mathbb Z/5\mathbb Z$.

**Exercise 2 {#exr:coproduct-module-map}.** In `Z-Mod`, let
$f:\mathbb Z/4\mathbb Z\to\mathbb Z/12\mathbb Z$ send
$\overline1$ to $\overline3$, and let
$g:\mathbb Z/6\mathbb Z\to\mathbb Z/12\mathbb Z$ send
$\overline1$ to $\overline2$. Use the direct-sum coproduct property to
construct the unique map out of
$\mathbb Z/4\mathbb Z\oplus\mathbb Z/6\mathbb Z$.

**Exercise 3 {#exr:quotient-group-factor}.** Let
$\varphi:\mathbb Z\to\mathbb Z/14\mathbb Z$ be
$\varphi(n)=\overline{2n}$. Show that $\varphi$ factors uniquely through
$\mathbb Z/7\mathbb Z$ and write the factor map.

**Exercise 4 {#exr:quotient-ring-factor}.** Let
$\varphi:\mathbb Z[x]\to\mathbb F_5$ be evaluation at $2$ modulo $5$.
Show that $\varphi$ factors uniquely through
$\mathbb Z[x]/(5,x-2)$ and write the factor map.

**Exercise 5 {#exr:free-module-map}.** Let $S=\{p,q\}$ and let
$f:S\to\mathbb Z/9\mathbb Z$ satisfy
$f(p)=\overline4$ and $f(q)=\overline7$. Write the unique
$\mathbb Z$-linear map $\mathbb Z^{(S)}\to\mathbb Z/9\mathbb Z$ extending
$f$.

**Exercise 6 {#exr:free-group-map}.** Let $F(a,b)$ be the free group on
$a,b$. Let $H=\mathbb Z/11\mathbb Z$ under addition, and choose
$a\mapsto\overline3$, $b\mapsto\overline4$. Use the free group universal
property to compute the image of $a^2b^{-3}ab$.

**Exercise 7 {#exr:tensor-factor}.** Define
$b:\mathbb Z/3\mathbb Z\times\mathbb Z/6\mathbb Z\to
\mathbb Z/3\mathbb Z$ by
$b(\overline a,\overline c)=\overline{ac}$. State the induced map from the
tensor product and compute the image of
$\overline1\otimes\overline1$.

**Exercise 8 {#exr:unique-isomorphism-proof}.** Prove the uniqueness up to
unique isomorphism principle for products of two fixed objects in a category.

**Exercise 9 {#exr:presentation-synthesis}.** Let $F(a,b)$ be free on
$a,b$, and let $N$ be the normal subgroup generated by $a^2$ and $b^3$. Show
that for any group $H$ and elements $x,y\in H$ with $x^2=e$ and $y^3=e$,
there is a unique homomorphism $F(a,b)/N\to H$ sending $aN$ to $x$ and
$bN$ to $y$.

**Exercise 10 {#exr:tensor-product-error}.** Diagnose this claim:
"The tensor product $M\otimes_R N$ is the same thing as the Cartesian product
$M\times N$ because both are built from pairs $(m,n)$."

**Exercise 11 {#exr:equalizer-computation}.** In `Grp`, compute the equalizer
of $f,g:\mathbb Z\to\mathbb Z/8\mathbb Z$ where
$f(n)=\overline n$ and $g(n)=\overline{5n}$.

**Exercise 12 {#exr:pushout-zmod}.** In `Z-Mod`, describe the pushout of
$\mathbb Z\xleftarrow{\times4}\mathbb Z\xrightarrow{\times6}\mathbb Z$ as a
quotient of $\mathbb Z\oplus\mathbb Z$ and simplify it using Smith form.

**Exercise 13 {#exr:adjunction-yoneda-concept}.** Explain the difference
between an adjunction such as free module versus forgetful functor, and the
Yoneda preview in this chapter.

## Solutions

**Solution 1 {#sol:product-factor-map}.** The product property gives
$u:\mathbb Z\to\mathbb Z/8\mathbb Z\times\mathbb Z/5\mathbb Z$ with
$\pi_1u=f$ and $\pi_2u=g$. It must be
$u(n)=(\overline{3n},\overline n)$. This is a homomorphism because both
coordinates are homomorphisms. Any other map with the same two projections
has the same two coordinates on every $n$, hence equals $u$.

**Solution 2 {#sol:coproduct-module-map}.** The proposed maps are
well-defined because $\overline3$ in $\mathbb Z/12\mathbb Z$ is killed by
$4$, and $\overline2$ is killed by $6$. The direct-sum coproduct map is
$h(a,b)=f(a)+g(b)$. In generator form,
$h(\overline r,\overline s)=\overline{3r+2s}$ modulo $12$. It is the unique
$\mathbb Z$-linear map with $h\iota_1=f$ and $h\iota_2=g$.

**Solution 3 {#sol:quotient-group-factor}.** The kernel of $\varphi$ is
$7\mathbb Z$, since $14$ divides $2n$ exactly when $7$ divides $n$. Therefore
$7\mathbb Z\subseteq\ker\varphi$, and the quotient property gives a unique
map $\overline\varphi:\mathbb Z/7\mathbb Z\to\mathbb Z/14\mathbb Z$ with
$\overline\varphi(\overline n)=\overline{2n}$. It is well defined because
changing $n$ by a multiple of $7$ changes $2n$ by a multiple of $14$.

**Solution 4 {#sol:quotient-ring-factor}.** The elements $5$ and $x-2$ map
to $0$ under evaluation at $2$ modulo $5$, so the ideal $(5,x-2)$ lies in
the kernel. The quotient property gives a unique ring homomorphism
$\overline\varphi:\mathbb Z[x]/(5,x-2)\to\mathbb F_5$ with
$\overline\varphi(f(x)+(5,x-2))=f(2)\pmod5$. This formula is well defined
because elements of the ideal evaluate to $0$ modulo $5$.

**Solution 5 {#sol:free-module-map}.** Identify $\mathbb Z^{(S)}$ with the
free module having basis $e_p,e_q$. The unique extension is
$\widetilde f(me_p+ne_q)=\overline{4m+7n}$ in
$\mathbb Z/9\mathbb Z$. It sends $e_p$ to $\overline4$ and $e_q$ to
$\overline7$, and linearity forces this formula.

**Solution 6 {#sol:free-group-map}.** The free group property gives a unique
homomorphism extending $a\mapsto\overline3$ and $b\mapsto\overline4$. Since
the target is additive,
$a^2b^{-3}ab$ maps to
$2\overline3-3\overline4+\overline3+\overline4
=\overline{6-12+3+4}=\overline1$ modulo $11$.

**Solution 7 {#sol:tensor-factor}.** The map $b$ is bilinear, so the tensor
property gives a unique homomorphism
$\widetilde b:(\mathbb Z/3\mathbb Z)\otimes_{\mathbb Z}
(\mathbb Z/6\mathbb Z)\to\mathbb Z/3\mathbb Z$ satisfying
$\widetilde b(\overline a\otimes\overline c)=\overline{ac}$. In particular,
$\widetilde b(\overline1\otimes\overline1)=\overline1$.

**Solution 8 {#sol:unique-isomorphism-proof}.** Let
$(P,\pi_A,\pi_B)$ and $(P',\pi'_A,\pi'_B)$ be two products of $A$ and $B$.
The product property of $P'$ gives a unique map
$u:P\to P'$ with $\pi'_Au=\pi_A$ and $\pi'_Bu=\pi_B$. The product property
of $P$ gives a unique map $v:P'\to P$ with $\pi_Av=\pi'_A$ and
$\pi_Bv=\pi'_B$. Then $vu:P\to P$ has the same projections as
$\operatorname{id}_P$, so $vu=\operatorname{id}_P$ by uniqueness. Similarly
$uv=\operatorname{id}_{P'}$. Thus $u$ is the unique compatible isomorphism.

**Solution 9 {#sol:presentation-synthesis}.** The function
$a\mapsto x$, $b\mapsto y$ extends uniquely to a homomorphism
$\theta:F(a,b)\to H$. Since $x^2=e$ and $y^3=e$, the elements $a^2$ and
$b^3$ lie in $\ker\theta$, and so does their normal closure $N$. The quotient
group universal property gives a unique homomorphism
$\overline\theta:F(a,b)/N\to H$ with
$\overline\theta(wN)=\theta(w)$. It sends $aN$ to $x$ and $bN$ to $y$.
Uniqueness follows because the quotient map is surjective and the images of
$a,b$ already determine $\theta$.

**Solution 10 {#sol:tensor-product-error}.** The claim confuses two
universal properties. A product $M\times N$ is characterized by maps into
$M$ and $N$ via projections. A tensor product is characterized by bilinear
maps out of $M\times N$ becoming linear maps out of $M\otimes_R N$. The
symbol $m\otimes n$ records a bilinear generator subject to linearity
relations; it is not an ordered pair. For example,
$(m+m')\otimes n=m\otimes n+m'\otimes n$, while
$(m+m',n)$ is just one ordered pair in a Cartesian product.

**Solution 11 {#sol:equalizer-computation}.** The equalizer is the subgroup
of integers satisfying $\overline n=\overline{5n}$ modulo $8$. This is
$4n\equiv0\pmod8$, so $n$ is even. Thus the equalizer is
$2\mathbb Z\hookrightarrow\mathbb Z$. Any map into $\mathbb Z$ on which
$f$ and $g$ agree has image in $2\mathbb Z$, giving the unique factorization.

**Solution 12 {#sol:pushout-zmod}.** The pushout is
$(\mathbb Z\oplus\mathbb Z)/\langle(4,-6)\rangle$. The gcd of $4$ and $6$ is
$2$, so Smith form changes the relation vector to $(2,0)$. Therefore the
pushout is isomorphic to $\mathbb Z\oplus\mathbb Z/2\mathbb Z$.

**Solution 13 {#sol:adjunction-yoneda-concept}.** An adjunction is a natural
bijection between two specific Hom-sets, such as maps out of the free module
$R^{(S)}$ and set maps out of $S$. The Yoneda preview is broader: it says an
object is determined by the whole pattern of maps from all test objects into
it, or dually by maps out of it to all test objects. Adjunctions compare two
mapping problems; Yoneda treats all maps as the object's fingerprint.

## Replies

To the first objection: a construction still matters, but the universal
property explains why the construction is the right one. It tells which maps
must factor and what equations they must satisfy. To the second: uniqueness
up to unique isomorphism is exactly the correct strength for algebra. It
keeps the object independent of a chosen model while preserving all maps that
the construction was built to control.
