---
title: Modules
status: tested
sources:
  - abstract-algebra-repo-derived section 9
  - dummit-foote-abstract-algebra Part III Ch. 10-12
  - judson-aata Ch. 20
  - pinter-book-of-abstract-algebra Ch. 28
kg_deps:
  def:left-module:
    - 06-rings#def:ring-with-identity
  def:module-examples:
    - def:left-module
  def:submodule:
    - def:left-module
  thm:submodule-criterion:
    - def:submodule
  def:quotient-module:
    - thm:submodule-criterion
  def:module-homomorphism:
    - def:left-module
  thm:kernel-image-submodules:
    - def:module-homomorphism
    - thm:submodule-criterion
  thm:first-isomorphism-theorem-modules:
    - def:quotient-module
    - thm:kernel-image-submodules
  def:free-module-basis:
    - def:left-module
  def:projective-module:
    - def:free-module-basis
    - def:module-homomorphism
  def:exact-sequence:
    - def:module-homomorphism
  def:tensor-product-intro:
    - def:left-module
  thm:pid-structure-theorem-hypothesis:
    - def:free-module-basis
  thm:pid-structure-theorem:
    - thm:pid-structure-theorem-hypothesis
  thm:smith-normal-form-modules:
    - thm:pid-structure-theorem
  thm:projective-lifting-splitting-test:
    - def:projective-module
    - def:exact-sequence
  thm:smith-row-column-workflow:
    - thm:smith-normal-form-modules
  def:fx-module-linear-operator:
    - thm:pid-structure-theorem
    - 08-polynomial-rings#thm:fx-euclidean-pid
  def:rational-canonical-form-bridge:
    - def:fx-module-linear-operator
  def:abstract-algebra-modules:
    - def:left-module
    - def:submodule
    - def:module-homomorphism
  thm:abstract-algebra-modules-test:
    - thm:submodule-criterion
    - thm:first-isomorphism-theorem-modules
    - def:exact-sequence
    - def:tensor-product-intro
exports:
  - def:left-module
  - def:module-examples
  - def:submodule
  - thm:submodule-criterion
  - def:quotient-module
  - def:module-homomorphism
  - thm:kernel-image-submodules
  - thm:first-isomorphism-theorem-modules
  - def:free-module-basis
  - def:projective-module
  - def:exact-sequence
  - def:tensor-product-intro
  - thm:pid-structure-theorem-hypothesis
  - thm:pid-structure-theorem
  - thm:smith-normal-form-modules
  - thm:projective-lifting-splitting-test
  - thm:smith-row-column-workflow
  - def:fx-module-linear-operator
  - def:rational-canonical-form-bridge
  - def:abstract-algebra-modules
  - thm:abstract-algebra-modules-test
  - ex:z-module-abelian-group
  - ex:vector-space-as-module
  - ex:ideal-as-module
  - ex:quotient-z-module
  - ex:module-hom-z-to-z6
  - ex:short-exact-z-four
  - ex:tensor-z-two-z-three
  - ex:smith-z-presentation
  - ex:projective-lifting-z
  - ex:smith-row-column-workflow
  - ex:fx-module-jordan-bridge
  - ex:rational-canonical-invariant-factors
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Whether modules are merely vector spaces with weaker scalars, or whether they
are the right language for abelian groups, ideals, quotients, homomorphisms,
exactness, and tensor products over an explicitly named base ring.

## Learning Targets

- State the axioms for a left module over a unital ring.
- Compare modules with vector spaces without assuming a basis exists.
- Recognize abelian groups as $\mathbb{Z}$-modules, vector spaces as modules
  over fields, and ideals as modules over their rings.
- Prove and use the submodule criterion.
- Build quotient modules and check that the operations are well defined.
- Compute kernels and images of module homomorphisms.
- Check exactness by comparing an image with the next kernel.
- Use free modules and tensor products with their hypotheses visible.
- State the PID structure theorem in invariant-factor and elementary-divisor
  forms.
- Use Smith normal form to classify finitely generated abelian groups from
  presentations.
- Connect finitely generated $F[x]$-modules to rational and Jordan canonical
  forms.

## Prerequisites

This chapter uses rings with identity from [[06-rings#def:ring-with-identity|Rings]],
ideals from [[07-ideals-and-quotients#def:ideal|Ideals and Quotients]], and
the fact that $F[x]$ is a PID when $F$ is a field from
[[08-polynomial-rings#thm:fx-euclidean-pid|Polynomial Rings]]. Unless stated
otherwise, $R$ is a unital ring and modules are left $R$-modules. When tensor
products of two left modules are discussed, $R$ is assumed commutative.

## Objections

One objection says that modules are just vector spaces with a different letter
for the scalars, so separate module language is unnecessary. Another says that
the structure theorem for modules should classify every finitely generated
module once generators are known.

## On The Contrary

The base ring controls the theory. Over a field, scalar division gives the
linear-algebra basis theory. Over $\mathbb{Z}$, the same axioms describe
abelian groups with torsion. Over a general ring, ideals and quotients become
module examples, but bases and classification can fail without stronger
hypotheses [cite: dummit-foote-abstract-algebra Part III Ch. 10-12]
[cite: judson-aata Ch. 20] [cite: pinter-book-of-abstract-algebra Ch. 28].

## Main Answer

> [!def] Left module over a unital ring {#def:left-module}
> Let $R$ be a unital ring. A left $R$-module is an abelian group $(M,+)$
> together with a scalar action $R\times M\to M$, written $(r,m)\mapsto rm$,
> such that for all $r,s\in R$ and $m,n\in M$,
> $r(m+n)=rm+rn$, $(r+s)m=rm+sm$, $(rs)m=r(sm)$, and $1_Rm=m$
> [cite: dummit-foote-abstract-algebra Part III Ch. 10].

The additive group gives addition and negatives. The ring action says how
scalars act on elements. A vector space is the special case in which the base
ring is a field. The field hypothesis matters because every nonzero scalar is
invertible; ordinary dimension arguments often divide by a nonzero scalar, but
module arguments over $\mathbb{Z}$ or over $\mathbb{Z}[x]$ usually cannot.

> [!def] Standard module examples {#def:module-examples}
> Three examples should be kept separate.
>
> 1. Every abelian group $A$ is a $\mathbb{Z}$-module by
>    $na=a+\cdots+a$ for $n>0$, $0a=0$, and negative $n$ using additive
>    inverses.
> 2. Every vector space $V$ over a field $F$ is an $F$-module.
> 3. If $R$ is commutative and $I\subseteq R$ is an ideal, then $I$ is an
>    $R$-module under the inherited addition and multiplication by elements
>    of $R$.

> [!example] Abelian group as a Z-module {#ex:z-module-abelian-group}
> **Problem.** View $\mathbb{Z}/8\mathbb{Z}$ as a module.
> **Setup.** Base ring: $\mathbb{Z}$. Module: the abelian group
> $\mathbb{Z}/8\mathbb{Z}$ under addition.
> **Steps.**
> 1. Define $n\cdot \overline{a}=\overline{na}$.
> 2. Check distributivity: $n(\overline{a}+\overline{b})=\overline{na+nb}$.
> 3. Check scalar compatibility: $(mn)\overline{a}=\overline{mna}=m(n\overline{a})$.
> **Answer.** $\mathbb{Z}/8\mathbb{Z}$ is a $\mathbb{Z}$-module.
> **Check.** The class $\overline{1}$ is torsion because
> $8\overline{1}=\overline{0}$, so this module is not a vector space over
> $\mathbb{Z}$; $\mathbb{Z}$ is not a field.

> [!example] Vector space as module {#ex:vector-space-as-module}
> **Problem.** Interpret $\mathbb{Q}^3$ as a module.
> **Setup.** Base ring: $\mathbb{Q}$. Module: the vector space
> $\mathbb{Q}^3$ with ordinary vector addition and scalar multiplication.
> **Steps.**
> 1. Vector addition makes $\mathbb{Q}^3$ an abelian group.
> 2. Rational scalar multiplication satisfies the module axioms.
> 3. The standard vectors $e_1,e_2,e_3$ express every vector uniquely.
> **Answer.** $\mathbb{Q}^3$ is a free $\mathbb{Q}$-module of rank $3$.
> **Check.** The conclusion uses that the base ring is the field
> $\mathbb{Q}$.

> [!example] Ideal as module {#ex:ideal-as-module}
> **Problem.** View $(6,10)\subseteq\mathbb{Z}$ as a module.
> **Setup.** Base ring: $\mathbb{Z}$. Module: the ideal
> $(6,10)=\{6a+10b:a,b\in\mathbb{Z}\}$.
> **Steps.**
> 1. Since $6$ and $10$ have gcd $2$, the ideal is $(2)$.
> 2. It is closed under addition: $2a+2b=2(a+b)$.
> 3. It is closed under scalar multiplication: $n(2a)=2(na)$ for $n\in\mathbb{Z}$.
> **Answer.** $(6,10)=(2)$ is a $\mathbb{Z}$-submodule of the regular
> $\mathbb{Z}$-module $\mathbb{Z}$.
> **Check.** The base ring is named, and closure is checked using
> $\mathbb{Z}$-scalars.

### Submodules

> [!def] Submodule {#def:submodule}
> If $M$ is an $R$-module, a submodule $N\subseteq M$ is a subgroup of the
> additive group of $M$ such that $rn\in N$ for every $r\in R$ and $n\in N$
> [cite: dummit-foote-abstract-algebra Part III Ch. 10].

Submodules are the module analogue of subgroups and ideals. They are the
subobjects that make quotient modules possible.

> [!thm] Submodule criterion {#thm:submodule-criterion}
> Let $M$ be an $R$-module and let $N\subseteq M$ be nonempty. Then $N$ is a
> submodule of $M$ if and only if $n+n'\in N$ and $rn\in N$ for all
> $n,n'\in N$ and $r\in R$.
> [!proof]
> If $N$ is a submodule, the two closure conditions are part of the
> definition. Conversely assume $N$ is nonempty and has both closures. Choose
> $n\in N$. Since $0_Rn=0_M$, the zero element of $M$ lies in $N$. Since
> $(-1_R)n\in N$, every $n\in N$ has its additive inverse in $N$. Closure
> under addition then makes $N$ an additive subgroup of $M$, and scalar
> closure is already assumed. Hence $N$ is a submodule.

The criterion is often shorter than rechecking all group axioms. Nonempty is
not cosmetic: the empty set is closed under neither the required zero test nor
module structure.

### Quotient Modules

> [!def] Quotient module {#def:quotient-module}
> If $N$ is a submodule of an $R$-module $M$, the quotient module $M/N$ is
> the set of additive cosets $m+N$, with
> $(m+N)+(m'+N)=(m+m')+N$ and $r(m+N)=rm+N$.

The operations are well defined because changing $m$ by an element of $N$
changes $m+m'$ and $rm$ by elements of $N$. Thus quotient modules are not new
formal symbols; they are ordinary quotient abelian groups with scalar
compatibility retained.

> [!example] Quotient of a Z-module {#ex:quotient-z-module}
> **Problem.** Compute a quotient of $\mathbb{Z}$-modules.
> **Setup.** Base ring: $\mathbb{Z}$. Module: $M=\mathbb{Z}$. Submodule:
> $N=5\mathbb{Z}$.
> **Steps.**
> 1. The cosets are $0+5\mathbb{Z},1+5\mathbb{Z},\ldots,4+5\mathbb{Z}$.
> 2. Addition is $(a+5\mathbb{Z})+(b+5\mathbb{Z})=(a+b)+5\mathbb{Z}$.
> 3. Scalar multiplication is $n(a+5\mathbb{Z})=na+5\mathbb{Z}$.
> **Answer.** The quotient module $M/N$ is isomorphic to
> $\mathbb{Z}/5\mathbb{Z}$ as a $\mathbb{Z}$-module.
> **Check.** If $a-a'\in5\mathbb{Z}$, then
> $n(a-a')\in5\mathbb{Z}$, so scalar multiplication is well defined.

### Homomorphisms

> [!def] Module homomorphism {#def:module-homomorphism}
> Let $M$ and $N$ be $R$-modules. A map $f:M\to N$ is an $R$-module
> homomorphism, or $R$-linear map, when
> $f(m+m')=f(m)+f(m')$ and $f(rm)=rf(m)$ for all $m,m'\in M$ and $r\in R$
> [cite: dummit-foote-abstract-algebra Part III Ch. 10].

The base ring is part of the data. A map can be additive but fail to be
$R$-linear if it does not commute with the chosen scalar action.

> [!thm] Kernels and images are submodules {#thm:kernel-image-submodules}
> If $f:M\to N$ is an $R$-module homomorphism, then
> $\ker f=\{m\in M:f(m)=0\}$ is a submodule of $M$, and
> $\operatorname{im}f=\{f(m):m\in M\}$ is a submodule of $N$.
> [!proof]
> For the kernel, if $a,b\in\ker f$, then
> $f(a+b)=f(a)+f(b)=0$, and $f(ra)=rf(a)=0$. The submodule criterion applies.
> For the image, if $f(a)$ and $f(b)$ are image elements, then
> $f(a)+f(b)=f(a+b)$, and $r f(a)=f(ra)$. Thus the image is also closed under
> addition and scalar multiplication.

> [!thm] First isomorphism theorem for modules {#thm:first-isomorphism-theorem-modules}
> If $f:M\to N$ is an $R$-module homomorphism, then
> $M/\ker f\cong \operatorname{im}f$ as $R$-modules
> [cite: dummit-foote-abstract-algebra Part III Ch. 10].
> [!proof]
> Define $\phi:M/\ker f\to\operatorname{im}f$ by
> $\phi(m+\ker f)=f(m)$. This is well defined because
> $m-m'\in\ker f$ exactly when $f(m)=f(m')$. It is $R$-linear by the
> homomorphism laws, surjective by definition of image, and injective because
> its kernel is the zero coset.

> [!example] Homomorphism from Z to Z/6Z {#ex:module-hom-z-to-z6}
> **Problem.** Find the kernel and image of $f:\mathbb{Z}\to
> \mathbb{Z}/6\mathbb{Z}$ given by $f(n)=\overline{2n}$.
> **Setup.** Base ring: $\mathbb{Z}$. Domain and codomain are
> $\mathbb{Z}$-modules.
> **Steps.**
> 1. The map is additive and $f(kn)=\overline{2kn}=k\overline{2n}=k f(n)$, so it is $\mathbb{Z}$-linear.
> 2. The kernel consists of $n$ such that $6\mid 2n$, hence $3\mid n$.
> 3. The image is $\{\overline{0},\overline{2},\overline{4}\}$.
> **Answer.** $\ker f=3\mathbb{Z}$ and
> $\operatorname{im} f=\langle\overline{2}\rangle\cong
> \mathbb{Z}/3\mathbb{Z}$.
> **Check.** The first isomorphism theorem gives
> $\mathbb{Z}/3\mathbb{Z}\cong \operatorname{im}f$, matching the three image
> elements.

### Free Modules

> [!def] Free module and basis {#def:free-module-basis}
> An $R$-module $F$ is free on a set $S$ when every element of $F$ can be
> written uniquely as a finite sum
> $r_1s_1+\cdots+r_ns_n$ with $r_i\in R$ and distinct $s_i\in S$. The set
> $S$ is a basis, and $F\cong R^{(S)}$. For finite $S$ of size $n$, this is
> $R^n$ [cite: dummit-foote-abstract-algebra Part III Ch. 10].

Every vector space has a basis, but an arbitrary module need not be free. The
$\mathbb{Z}$-module $\mathbb{Z}/6\mathbb{Z}$ is generated by one element, yet
it is not free: a nonzero free $\mathbb{Z}$-module has no nonzero element
killed by $6$.

> [!def] Projective module {#def:projective-module}
> An $R$-module $P$ is **projective** when maps out of $P$ lift across every
> surjection. That is, for every surjective homomorphism
> $\pi:M\to N$ and every homomorphism $f:P\to N$, there is a homomorphism
> $\widetilde f:P\to M$ such that $\pi\circ\widetilde f=f$.
>
> Equivalently, every short exact sequence
> $0\to A\to B\to P\to0$ splits: there is a map $P\to B$ whose composite
> with $B\to P$ is the identity on $P$ [cite: dummit-foote-abstract-algebra
> Part III Ch. 10].

Every free module is projective. If $F$ is free on basis $S$ and
$\pi:M\to N$ is surjective, then a map $F\to N$ is determined by the images
of the basis elements. Choose one preimage in $M$ for each basis image, and
extend $R$-linearly. This constructs a lift. A projective module behaves like
a direct summand of a free module; it need not itself be free over an arbitrary
ring.

> [!thm] Projective lifting and splitting test {#thm:projective-lifting-splitting-test}
> For an $R$-module $P$, the following are equivalent in the usual module
> category:
>
> 1. $P$ is projective.
> 2. Every surjection $M\to P$ has a right inverse.
> 3. Every short exact sequence ending in $P$ splits.
>
> [!proof]
> If $P$ is projective and $\pi:M\to P$ is surjective, lift the identity map
> $\operatorname{id}_P:P\to P$ across $\pi$. The lift
> $s:P\to M$ satisfies $\pi s=\operatorname{id}_P$, so it is a right inverse.
> A right inverse to the final map in
> $0\to A\to B\xrightarrow{\pi}P\to0$ is exactly a splitting of that short
> exact sequence. Conversely, if every surjection to $P$ splits, then for any
> surjection $M\to N$ and map $P\to N$, pull back along the map $P\to N$.
> The resulting surjection to $P$ splits, and composing the splitting with the
> projection to $M$ gives the required lift.

> [!example] A free module lift {#ex:projective-lifting-z}
> **Problem.** Lift the map $f:\mathbb Z\to\mathbb Z/2\mathbb Z$,
> $f(n)=\overline n$, across the surjection
> $\pi:\mathbb Z^2\to\mathbb Z/2\mathbb Z$ given by
> $\pi(a,b)=\overline a$.
> **Setup.** The domain $\mathbb Z$ is a free $\mathbb Z$-module on the basis
> element $1$.
> **Steps.**
> 1. The target value is $f(1)=\overline1$.
> 2. Choose a preimage of $\overline1$ under $\pi$, for example $(1,0)$.
> 3. Extend linearly by setting $\widetilde f(n)=(n,0)$.
> **Answer.** $\pi(\widetilde f(n))=\pi(n,0)=\overline n=f(n)$, so
> $\widetilde f$ is a lift.
> **Check.** This is the concrete lifting property that free, hence
> projective, modules satisfy.

### Exact Sequences

> [!def] Exact sequence {#def:exact-sequence}
> A sequence of $R$-module homomorphisms
> $\cdots\to M_{i-1}\xrightarrow{f_{i-1}}M_i
> \xrightarrow{f_i}M_{i+1}\to\cdots$ is exact at $M_i$ when
> $\operatorname{im} f_{i-1}=\ker f_i$. A short exact sequence is an exact
> sequence $0\to A\xrightarrow{u}B\xrightarrow{v}C\to0$
> [cite: dummit-foote-abstract-algebra Part III Ch. 10].

Exactness is a local test. It is not enough that the displayed maps compose to
zero; the image must be exactly the next kernel.

> [!example] Short exact sequence of Z-modules {#ex:short-exact-z-four}
> **Problem.** Check exactness of
> $0\to\mathbb{Z}\xrightarrow{\times 4}\mathbb{Z}
> \xrightarrow{q}\mathbb{Z}/4\mathbb{Z}\to0$.
> **Setup.** Base ring: $\mathbb{Z}$. The map $\times4$ sends $n$ to $4n$,
> and $q$ is reduction modulo $4$.
> **Steps.**
> 1. At the first $\mathbb{Z}$, multiplication by $4$ is injective, so the kernel is $0$.
> 2. At the second $\mathbb{Z}$, $\operatorname{im}(\times4)=4\mathbb{Z}$.
> 3. The kernel of $q$ is also $4\mathbb{Z}$.
> 4. The map $q$ is surjective because every residue class has an integer representative.
> **Answer.** The sequence is exact.
> **Check.** The middle check is the key equality
> $\operatorname{im}(\times4)=\ker q=4\mathbb{Z}$.

### Tensor Product Introduction

> [!def] Tensor product introduction {#def:tensor-product-intro}
> Let $R$ be commutative and let $M,N$ be $R$-modules. The tensor product
> $M\otimes_R N$ is an $R$-module equipped with a bilinear map
> $(m,n)\mapsto m\otimes n$ such that every $R$-bilinear map
> $M\times N\to P$ factors uniquely through an $R$-linear map
> $M\otimes_R N\to P$ [cite: dummit-foote-abstract-algebra Part III Ch. 10].

One can construct $M\otimes_R N$ by starting with formal symbols $m\otimes n$
and imposing the bilinearity relations:
$(m+m')\otimes n=m\otimes n+m'\otimes n$,
$m\otimes(n+n')=m\otimes n+m\otimes n'$, and
$(rm)\otimes n=m\otimes(rn)=r(m\otimes n)$.

> [!example] Tensor product over Z {#ex:tensor-z-two-z-three}
> **Problem.** Show that
> $(\mathbb{Z}/2\mathbb{Z})\otimes_{\mathbb{Z}}
> (\mathbb{Z}/3\mathbb{Z})=0$.
> **Setup.** Base ring: $\mathbb{Z}$. Let $a=\overline{1}$ in
> $\mathbb{Z}/2\mathbb{Z}$ and $b=\overline{1}$ in
> $\mathbb{Z}/3\mathbb{Z}$.
> **Steps.**
> 1. Every simple tensor is generated by $a\otimes b$.
> 2. Since $2a=0$, $2(a\otimes b)=0$.
> 3. Since $3b=0$, $3(a\otimes b)=0$.
> 4. Since $1=3-2$, the tensor $a\otimes b$ is killed by $1$.
> **Answer.** The tensor product is the zero $\mathbb{Z}$-module.
> **Check.** The conclusion uses the named base ring $\mathbb{Z}$ and the
> coprime torsion orders $2$ and $3$.

### PID Structure Theorem

> [!thm] PID structure theorem requires a PID {#thm:pid-structure-theorem-hypothesis}
> The structure theorem for finitely generated modules applies when the base
> ring is a principal ideal domain: if $R$ is a PID and $M$ is a finitely
> generated $R$-module, then $M$ decomposes into a free part and cyclic
> torsion factors. Without the PID hypothesis, the theorem must not be used
> [cite: dummit-foote-abstract-algebra Part III Ch. 12].

Thus the theorem applies to finitely generated $\mathbb{Z}$-modules and to
finitely generated $F[x]$-modules when $F$ is a field. It does not apply to
$\mathbb{Z}[x]$-modules merely because they are finitely generated, since
$\mathbb{Z}[x]$ is not a PID.

> [!thm] PID structure theorem {#thm:pid-structure-theorem}
> Let $R$ be a PID and let $M$ be a finitely generated $R$-module. Then
> $$
> M\cong R^r\oplus R/(a_1)\oplus\cdots\oplus R/(a_t),
> $$
> where $r\ge0$, each $a_i$ is a nonzero nonunit, and
> $a_1\mid a_2\mid\cdots\mid a_t$. These are the **invariant factors**.
> They are unique up to multiplication by units.
>
> Equivalently, after factoring the $a_i$ into prime powers, $M$ decomposes
> as a direct sum of a free part and cyclic modules $R/(p^k)$. These are the
> **elementary divisors** [cite: dummit-foote-abstract-algebra Part III
> Ch. 12].

For $R=\mathbb Z$, this classifies finitely generated abelian groups. For
example,
$$
\mathbb Z/12\mathbb Z\oplus\mathbb Z/18\mathbb Z
\cong
\mathbb Z/6\mathbb Z\oplus\mathbb Z/36\mathbb Z
$$
in invariant-factor form, because the elementary divisors combine into a chain
with $6\mid36$.

> [!thm] Smith normal form for presentations {#thm:smith-normal-form-modules}
> Let $R$ be a PID. If a finitely generated module has presentation
> $R^m\xrightarrow{A}R^n\to M\to0$, then invertible row and column operations
> over $R$ transform $A$ to a diagonal matrix
> $\operatorname{diag}(d_1,\ldots,d_s,0,\ldots,0)$ with
> $d_1\mid d_2\mid\cdots\mid d_s$. Then
> $$
> M\cong R^{n-s}\oplus R/(d_1)\oplus\cdots\oplus R/(d_s),
> $$
> omitting factors where $d_i$ is a unit.

> [!example] Smith form of a Z-module presentation {#ex:smith-z-presentation}
> **Problem.** Classify
> $M=\mathbb Z^2/\langle(6,0),(0,10)\rangle$.
> **Setup.** The relation matrix is $\operatorname{diag}(6,10)$ over the PID
> $\mathbb Z$.
> **Steps.**
> 1. The first Smith invariant is the gcd of all entries: $\gcd(6,10)=2$.
> 2. The product of both Smith invariants is the gcd of all $2\times2$ minors, here $60$.
> 3. Hence the second invariant is $60/2=30$.
> **Answer.** $M\cong\mathbb Z/2\mathbb Z\oplus\mathbb Z/30\mathbb Z$.
> **Check.** The invariant factors satisfy $2\mid30$ and have product $60$,
> the order of the finite quotient.

> [!thm] Smith row-column workflow {#thm:smith-row-column-workflow}
> Over a PID, Smith normal form is reached by invertible row and column
> operations: swap rows or columns, multiply a row or column by a unit, and
> add a multiple of one row or column to another. These operations change the
> chosen generators and relations but not the isomorphism class of the
> presented module.

> [!example] Smith form by operations {#ex:smith-row-column-workflow}
> **Problem.** Classify the $\mathbb Z$-module presented by the relation
> matrix
> $$
> A=\begin{pmatrix}2&4\\6&10\end{pmatrix}.
> $$
> **Setup.** The module is $\mathbb Z^2/\operatorname{im}(A)$, with columns
> giving relations in the two generators.
> **Steps.**
> 1. Replace row $2$ by row $2-3$ row $1$:
>    $\begin{pmatrix}2&4\\0&-2\end{pmatrix}$.
> 2. Replace column $2$ by column $2-2$ column $1$:
>    $\begin{pmatrix}2&0\\0&-2\end{pmatrix}$.
> 3. Multiply row $2$ by $-1$:
>    $\begin{pmatrix}2&0\\0&2\end{pmatrix}$.
> **Answer.** The Smith form is $\operatorname{diag}(2,2)$, so the module is
> $\mathbb Z/2\mathbb Z\oplus\mathbb Z/2\mathbb Z$.
> **Check.** The allowed operations are invertible over $\mathbb Z$, and
> $2\mid2$, so the diagonal is already in invariant-factor order.

> [!def] $F[x]$-modules from linear operators {#def:fx-module-linear-operator}
> Let $V$ be a vector space over a field $F$ and let $T:V\to V$ be linear.
> Make $V$ an $F[x]$-module by declaring
> $$
> f(x)\cdot v=f(T)(v).
> $$
> Since $F[x]$ is a PID, the PID structure theorem applies to finite-dimensional
> $V$. The invariant factors give rational canonical form. If the invariant
> factors split into powers of linear factors, the elementary divisors give
> the Jordan-block data.

> [!def] Rational canonical form bridge {#def:rational-canonical-form-bridge}
> For a finite-dimensional operator $T$ on $V$, the $F[x]$-module structure
> decomposes as
> $$
> V\cong F[x]/(f_1)\oplus\cdots\oplus F[x]/(f_t),
> \qquad f_1\mid f_2\mid\cdots\mid f_t.
> $$
> The polynomials $f_i$ are the invariant factors of $T$. Each $f_i$ gives a
> companion block, and the block diagonal matrix of those companions is the
> rational canonical form. The largest invariant factor is the minimal
> polynomial, and the product of all invariant factors is the characteristic
> polynomial.

> [!example] Operator module bridge {#ex:fx-module-jordan-bridge}
> **Problem.** Interpret a nilpotent operator $T$ with $T^2=0$ on a
> two-dimensional vector space $V$ and $T\ne0$.
> **Setup.** View $V$ as an $F[x]$-module by $x\cdot v=T(v)$.
> **Steps.**
> 1. The relation $T^2=0$ says $x^2$ kills every vector.
> 2. Since $T\ne0$, not every vector is killed by $x$.
> 3. A two-dimensional cyclic $F[x]$-module with annihilator $(x^2)$ is $F[x]/(x^2)$.
> **Answer.** The module is $F[x]/(x^2)$, corresponding to one Jordan block
> of size $2$ with eigenvalue $0$.
> **Check.** The conclusion uses that $F[x]$ is a PID; it is not a generic
> statement about modules over arbitrary rings.

> [!example] Rational canonical form from invariant factors {#ex:rational-canonical-invariant-factors}
> **Problem.** Over $\mathbb Q$, suppose the $F[x]$-module attached to
> $T$ has invariant factors
> $$
> f_1=x-1,\qquad f_2=(x-1)(x^2+1).
> $$
> What canonical-form data follows?
> **Setup.** The divisibility condition $f_1\mid f_2$ holds, so these are a
> valid invariant-factor chain.
> **Steps.**
> 1. The rational canonical form has one companion block for $x-1$ and one companion block for $(x-1)(x^2+1)$.
> 2. The minimal polynomial is the largest invariant factor, $(x-1)(x^2+1)$.
> 3. The characteristic polynomial is the product, $(x-1)^2(x^2+1)$.
> **Answer.** The rational canonical form is the block diagonal matrix
> $C(x-1)\oplus C((x-1)(x^2+1))$.
> **Check.** Over $\mathbb C$, this data splits into elementary divisors
> $(x-1),(x-1),(x-i),(x+i)$; over $\mathbb Q$, the irreducible quadratic
> remains inside a rational companion block.

> [!def] Modules chapter anchor {#def:abstract-algebra-modules}
> Module theory studies abelian groups with compatible scalar action by a
> named base ring. Its basic constructions are submodules, quotient modules,
> homomorphisms, free modules, exact sequences, tensor products, PID
> structure, Smith normal form, and the $F[x]$-module bridge to canonical
> forms.

> [!thm] Modules work test {#thm:abstract-algebra-modules-test}
> A solution in this chapter is complete only when it names the base ring,
> states the module and submodule or homomorphism involved, checks the
> relevant closure or exactness equality, and uses theorems only under their
> stated ring hypotheses.
> [!proof]
> The base ring determines scalar action. Submodules require closure under
> addition and scalar multiplication. Quotients require a submodule so that
> coset operations are well defined. Homomorphism arguments require
> $R$-linearity, and exactness requires the equality of an image with the next
> kernel. The structure theorem adds a PID hypothesis, and Smith normal form
> also requires row and column operations over a PID. Omitting any one of these
> checks changes the mathematical claim.

## Common Failure Modes

- Calling an abelian group a vector space without a field of scalars.
- Checking additive closure for a submodule but forgetting scalar closure.
- Treating a quotient abelian group as a quotient module without proving scalar
  multiplication is well defined.
- Showing two consecutive maps compose to zero and calling the sequence exact
  without proving image equals kernel.
- Applying the PID structure theorem to a finitely generated module over a
  ring that has not been proved to be a PID.
- Giving cyclic torsion factors but not arranging invariant factors in a
  divisibility chain.
- Using Jordan form without first identifying the $F[x]$-module and checking
  that the relevant polynomials split.

## Exercises

**Exercise 1 {#exr:module-examples-base-rings}.** For each object, name the
base ring and say whether it is a module in the stated way:
$\mathbb{Z}/12\mathbb{Z}$ as a $\mathbb{Z}$-module,
$\mathbb{R}^2$ as a $\mathbb{Q}$-module, and $(x^2)\subseteq\mathbb{Q}[x]$ as
a $\mathbb{Q}[x]$-module.

**Exercise 2 {#exr:submodule-criterion-z2}.** Let
$N=\{(a,b)\in\mathbb{Z}^2:a+b\text{ is even}\}$. Prove that $N$ is a
$\mathbb{Z}$-submodule of $\mathbb{Z}^2$.

**Exercise 3 {#exr:quotient-z12-submodule}.** In the $\mathbb{Z}$-module
$\mathbb{Z}/12\mathbb{Z}$, let $N=\langle\overline{4}\rangle$. List the
elements of $N$ and identify the quotient module.

**Exercise 4 {#exr:hom-kernel-image-z}.** For the $\mathbb{Z}$-linear map
$f:\mathbb{Z}\to\mathbb{Z}/10\mathbb{Z}$ given by
$f(n)=\overline{4n}$, compute $\ker f$, $\operatorname{im} f$, and the
quotient predicted by the first isomorphism theorem.

**Exercise 5 {#exr:free-vs-generated}.** Explain why the $\mathbb{Z}$-module
$\mathbb{Z}^2$ is free, while the generated $\mathbb{Z}$-module
$\mathbb{Z}/6\mathbb{Z}$ is not free.

**Exercise 6 {#exr:exactness-z-six}.** Check exactness of
$0\to\mathbb{Z}\xrightarrow{\times6}\mathbb{Z}\to
\mathbb{Z}/6\mathbb{Z}\to0$ as a sequence of $\mathbb{Z}$-modules.

**Exercise 7 {#exr:tensor-coprime}.** Prove that
$(\mathbb{Z}/4\mathbb{Z})\otimes_{\mathbb{Z}}
(\mathbb{Z}/9\mathbb{Z})=0$.

**Exercise 8 {#exr:submodule-criterion-proof}.** Prove the submodule
criterion from the axioms of a left module over a unital ring.

**Exercise 9 {#exr:ideal-quotient-exact-synthesis}.** Let
$R=\mathbb{Q}[x]$ and let $I=(x^2)$. Build the short exact sequence of
$R$-modules involving $I$, $R$, and $R/I$, and check exactness.

**Exercise 10 {#exr:smith-diagonal-presentation}.** Classify
$\mathbb Z^2/\langle(4,0),(0,18)\rangle$ using Smith invariants.

**Exercise 11 {#exr:fx-module-operator}.** Let $T$ be a linear operator on a
three-dimensional $F$-vector space with one cyclic $F[x]$-module summand
$F[x]/((x-2)^3)$. What Jordan data does this give when $F$ contains $2$?

**Exercise 12 {#exr:pid-hypothesis-error}.** A student says:
"The ideal $(2,x)$ is generated by two elements as a $\mathbb{Z}[x]$-module,
so the PID structure theorem classifies it." Diagnose the error.

**Exercise 13 {#exr:projective-lifting}.** Let
$\pi:R\oplus N\to R$ be projection onto the first factor. Show that the
identity map on the free module $R$ lifts across $\pi$, and identify the
resulting splitting.

**Exercise 14 {#exr:smith-row-column-operations}.** Put
$\begin{pmatrix}3&6\\0&12\end{pmatrix}$ into Smith normal form over
$\mathbb Z$ using row and column operations, then classify the presented
module.

**Exercise 15 {#exr:rational-canonical-data}.** Over $\mathbb Q$, an operator
has invariant factors $x^2+1$ and $(x^2+1)^2$. State its minimal polynomial,
characteristic polynomial, and rational canonical block structure.

## Solutions

**Solution 1 {#sol:module-examples-base-rings}.** The first object is a
$\mathbb{Z}$-module because every abelian group is a $\mathbb{Z}$-module.
The second is a $\mathbb{Q}$-module by restricting ordinary real scalar
multiplication to rational scalars. The third is a $\mathbb{Q}[x]$-module
because $(x^2)$ is an ideal, hence a submodule of the regular
$\mathbb{Q}[x]$-module $\mathbb{Q}[x]$.

**Solution 2 {#sol:submodule-criterion-z2}.** The set is nonempty because
$(0,0)\in N$. If $(a,b),(c,d)\in N$, then $a+b$ and $c+d$ are even, so
$(a+c)+(b+d)$ is even; hence $N$ is closed under addition. If
$n\in\mathbb{Z}$, then $n(a+b)$ is even, so $n(a,b)=(na,nb)$ lies in $N$.
The submodule criterion gives a $\mathbb{Z}$-submodule.

**Solution 3 {#sol:quotient-z12-submodule}.** The submodule generated by
$\overline{4}$ is
$N=\{\overline{0},\overline{4},\overline{8}\}$. It has order $3$ inside
$\mathbb{Z}/12\mathbb{Z}$, so the quotient has order $4$. The quotient is
generated by $\overline{1}+N$, and $4(\overline{1}+N)=\overline{4}+N=N$,
so it is isomorphic as a $\mathbb{Z}$-module to
$\mathbb{Z}/4\mathbb{Z}$.

**Solution 4 {#sol:hom-kernel-image-z}.** The kernel consists of $n$ with
$10\mid4n$. Since $\gcd(10,4)=2$, this means $5\mid n$, so
$\ker f=5\mathbb{Z}$. The image is
$\{\overline{0},\overline{4},\overline{8},\overline{2},\overline{6}\}$,
the subgroup generated by $\overline{4}$, so it has order $5$. The first
isomorphism theorem gives
$\mathbb{Z}/5\mathbb{Z}\cong\operatorname{im} f$.

**Solution 5 {#sol:free-vs-generated}.** The $\mathbb{Z}$-module
$\mathbb{Z}^2$ is free with basis $(1,0),(0,1)$ because every pair
$(a,b)$ has the unique expression $a(1,0)+b(0,1)$. The module
$\mathbb{Z}/6\mathbb{Z}$ is generated by $\overline{1}$ but is not free:
$6\overline{1}=\overline{0}$ gives torsion, while a nonzero free
$\mathbb{Z}$-module has no nonzero torsion.

**Solution 6 {#sol:exactness-z-six}.** Multiplication by $6$ is injective,
so exactness holds at the first nonzero term. The image of multiplication by
$6$ is $6\mathbb{Z}$. The reduction map
$\mathbb{Z}\to\mathbb{Z}/6\mathbb{Z}$ has kernel $6\mathbb{Z}$ and is
surjective. Therefore the image equals the next kernel, and the sequence is
short exact.

**Solution 7 {#sol:tensor-coprime}.** Let $a=\overline{1}$ in
$\mathbb{Z}/4\mathbb{Z}$ and $b=\overline{1}$ in
$\mathbb{Z}/9\mathbb{Z}$. Every simple tensor is generated by
$a\otimes b$. Since $4a=0$, $4(a\otimes b)=0$. Since $9b=0$,
$9(a\otimes b)=0$. Because $1=9-2\cdot4$, the tensor $a\otimes b$ is
killed by $1$, hence is zero. Thus the whole tensor product is zero.

**Solution 8 {#sol:submodule-criterion-proof}.** If $N$ is a submodule, it
is closed under addition and scalar multiplication. Conversely suppose $N$ is
nonempty and has those two closures. Choose $n\in N$. Then
$0_M=0_Rn\in N$. For every $a\in N$, the inverse $-a=(-1_R)a$ lies in $N$.
Thus $N$ is an additive subgroup of $M$. Since scalar closure is assumed,
$N$ is a submodule.

**Solution 9 {#sol:ideal-quotient-exact-synthesis}.** The sequence is
$0\to I\xrightarrow{i}R\xrightarrow{q}R/I\to0$, where $i$ is inclusion and
$q$ is the quotient map. All modules are over the base ring
$R=\mathbb{Q}[x]$. The inclusion is injective. The image of $i$ is $I$,
and the kernel of $q$ is exactly $I$. The quotient map is surjective by
definition. Therefore the sequence is exact.

**Solution 10 {#sol:smith-diagonal-presentation}.** The relation matrix is
$\operatorname{diag}(4,18)$. The first Smith invariant is
$\gcd(4,18)=2$. The product of the two invariants is the absolute value of
the determinant, $72$, so the second invariant is $72/2=36$. Thus the module
is $\mathbb Z/2\mathbb Z\oplus\mathbb Z/36\mathbb Z$.

**Solution 11 {#sol:fx-module-operator}.** The summand
$F[x]/((x-2)^3)$ is a primary cyclic module for the linear factor $x-2$.
It corresponds to one Jordan block of size $3$ with eigenvalue $2$. The
$F[x]$-module language records the operator by letting $x$ act as $T$.

**Solution 12 {#sol:pid-hypothesis-error}.** The missing hypothesis is that
the base ring must be a PID. The base ring here is $\mathbb{Z}[x]$, which is
not a PID. Finite generation of a module is not enough. One may discuss
$(2,x)$ as a $\mathbb{Z}[x]$-submodule of the regular module
$\mathbb{Z}[x]$, but the PID structure theorem does not apply.

**Solution 13 {#sol:projective-lifting}.** Define
$s:R\to R\oplus N$ by $s(r)=(r,0)$. Then $\pi s(r)=r$, so
$\pi s=\operatorname{id}_R$. This lifts the identity map across the
surjection and splits the short exact sequence
$0\to N\to R\oplus N\to R\to0$.

**Solution 14 {#sol:smith-row-column-operations}.** For
$A=\begin{pmatrix}3&6\\0&12\end{pmatrix}$, replace column $2$ by
column $2-2$ column $1$ to get
$\begin{pmatrix}3&0\\0&12\end{pmatrix}$. Since $3\mid12$, this is Smith
normal form. The module is
$\mathbb Z/3\mathbb Z\oplus\mathbb Z/12\mathbb Z$.

**Solution 15 {#sol:rational-canonical-data}.** The invariant factors already
form a divisibility chain. The minimal polynomial is the largest invariant
factor, $(x^2+1)^2$. The characteristic polynomial is the product
$(x^2+1)^3$. The rational canonical form has one companion block for
$x^2+1$ and one companion block for $(x^2+1)^2$.

## Replies

To the first objection: every vector space is a module, but modules also
include abelian groups and ideals where scalar division may fail. The base ring
must be named before vector-space habits are imported. To the second: finite
generation is not the structure theorem's only hypothesis. The PID condition
is load-bearing, and omitting it changes a theorem into a false rule.
