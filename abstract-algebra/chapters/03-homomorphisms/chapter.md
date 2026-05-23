---
title: Homomorphisms
status: tested
sources:
  - abstract-algebra-repo-derived
  - judson-aata
  - pinter-book-of-abstract-algebra
  - dummit-foote-abstract-algebra
kg_deps:
  def:abstract-algebra-homomorphisms:
    - def:abstract-algebra-groups
  def:homomorphism-kernel:
    - def:abstract-algebra-homomorphisms
  def:homomorphism-image:
    - def:abstract-algebra-homomorphisms
  def:isomorphism-automorphism:
    - def:abstract-algebra-homomorphisms
  thm:homomorphism-identities:
    - def:abstract-algebra-homomorphisms
  thm:image-subgroup:
    - def:homomorphism-image
  thm:kernel-normal:
    - def:homomorphism-kernel
  thm:trivial-kernel-injective:
    - def:homomorphism-kernel
  thm:isomorphism-transports-structure:
    - def:isomorphism-automorphism
  lemma:fibers-are-kernel-cosets:
    - def:homomorphism-kernel
  thm:first-isomorphism-preview:
    - lemma:fibers-are-kernel-cosets
    - thm:kernel-normal
  thm:abstract-algebra-homomorphisms-test:
    - thm:image-subgroup
    - thm:kernel-normal
    - thm:trivial-kernel-injective
exports:
  - def:abstract-algebra-homomorphisms
  - def:homomorphism-kernel
  - def:homomorphism-image
  - def:isomorphism-automorphism
  - thm:homomorphism-identities
  - thm:image-subgroup
  - thm:kernel-normal
  - thm:trivial-kernel-injective
  - thm:isomorphism-transports-structure
  - lemma:fibers-are-kernel-cosets
  - thm:first-isomorphism-preview
  - thm:abstract-algebra-homomorphisms-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Whether a homomorphism should be treated as a structure-preserving map, or as
an arbitrary function between two groups?

## Learning Targets

- Check the homomorphism law before using kernel or image language.
- Compute kernels and images in cyclic, symmetric, and matrix groups.
- Prove that images are subgroups and kernels are normal subgroups.
- Use the kernel to decide injectivity.
- Recognize isomorphisms and automorphisms as the lossless cases.
- Read the First Isomorphism Theorem as a precise account of what information a
  homomorphism forgets.

## Prerequisites

This chapter uses the group definition, subgroup test, generated cyclic
subgroups, cosets, and normality language from the preceding chapters. Quotient
groups are introduced in the next chapter; here they appear only in the
announced theorem that motivates why kernels matter.

## Objections

One objection says that a homomorphism is only a function with a formula, so the
kernel and image are extra bookkeeping. Another says that isomorphisms should be
studied first, since they are the maps that do not lose information.

## On The Contrary

The useful maps in group theory are exactly those that respect multiplication.
Once that condition is present, the elements sent to the identity and the
elements actually reached become mathematical structure, not bookkeeping
[cite: judson-aata Ch. 11.1] [cite: pinter-book-of-abstract-algebra Ch. 14].

## Main Answer

A homomorphism is a map that preserves the operation. It can identify different
elements of the domain, but it does so in a controlled way: all information lost
by the map is recorded by the kernel, and all information retained in the
codomain is recorded by the image.

> [!def] Group homomorphism {#def:abstract-algebra-homomorphisms}
> Let $G$ and $H$ be groups. A function $\varphi:G\to H$ is a group
> homomorphism when
> $$
> \varphi(xy)=\varphi(x)\varphi(y)
> $$
> for every $x,y\in G$. The operation on the left is the operation of $G$; the
> operation on the right is the operation of $H$ [cite: judson-aata Ch. 11.1]
> [cite: dummit-foote-abstract-algebra section 1.6].

The condition says more than "apply the same formula." It says that multiplying
first and then mapping gives the same result as mapping first and then
multiplying. If the groups are written additively, the same definition becomes
$\varphi(x+y)=\varphi(x)+\varphi(y)$.

> [!thm] Elementary homomorphism identities {#thm:homomorphism-identities}
> If $\varphi:G\to H$ is a homomorphism, then
> $\varphi(e_G)=e_H$ and $\varphi(g^{-1})=\varphi(g)^{-1}$ for every
> $g\in G$.

> [!proof]
> Since $e_Ge_G=e_G$, applying $\varphi$ gives
> $\varphi(e_G)\varphi(e_G)=\varphi(e_G)$. Cancel $\varphi(e_G)$ in $H$ to get
> $\varphi(e_G)=e_H$. Also $gg^{-1}=e_G$, so
> $\varphi(g)\varphi(g^{-1})=\varphi(e_G)=e_H$. Thus
> $\varphi(g^{-1})$ is the inverse of $\varphi(g)$.

### Kernel And Image

> [!def] Kernel {#def:homomorphism-kernel}
> The kernel of a homomorphism $\varphi:G\to H$ is
> $$
> \ker(\varphi)=\{g\in G:\varphi(g)=e_H\}.
> $$
> It is the part of the domain that the homomorphism collapses to the identity
> [cite: judson-aata Ch. 11.1] [cite: pinter-book-of-abstract-algebra Ch. 14].

> [!def] Image {#def:homomorphism-image}
> The image of $\varphi:G\to H$ is
> $$
> \operatorname{im}(\varphi)=\varphi(G)=\{\varphi(g):g\in G\}.
> $$
> The map is surjective exactly when $\operatorname{im}(\varphi)=H$
> [cite: judson-aata Ch. 11.1] [cite: pinter-book-of-abstract-algebra Ch. 14].

> [!thm] Image subgroup theorem {#thm:image-subgroup}
> If $\varphi:G\to H$ is a group homomorphism, then
> $\operatorname{im}(\varphi)$ is a subgroup of $H$.

> [!proof]
> The identity $e_H=\varphi(e_G)$ lies in the image. If
> $a=\varphi(x)$ and $b=\varphi(y)$ lie in the image, then
> $ab^{-1}=\varphi(x)\varphi(y)^{-1}=\varphi(x)\varphi(y^{-1})
> =\varphi(xy^{-1})$, so $ab^{-1}$ lies in the image. By the subgroup test,
> the image is a subgroup of $H$.

> [!thm] Kernel normality theorem {#thm:kernel-normal}
> If $\varphi:G\to H$ is a group homomorphism, then
> $\ker(\varphi)$ is a normal subgroup of $G$ [cite: judson-aata Theorem 11.5]
> [cite: pinter-book-of-abstract-algebra Ch. 14].

> [!proof]
> First, the kernel is a subgroup: $e_G$ is in it, and if $a,b\in\ker(\varphi)$,
> then $\varphi(ab^{-1})=\varphi(a)\varphi(b)^{-1}=e_He_H^{-1}=e_H$. For
> normality, let $k\in\ker(\varphi)$ and $g\in G$. Then
> $$
> \varphi(gkg^{-1})
> =\varphi(g)\varphi(k)\varphi(g)^{-1}
> =\varphi(g)e_H\varphi(g)^{-1}
> =e_H.
> $$
> Hence $gkg^{-1}\in\ker(\varphi)$, so the kernel is normal.

> [!thm] Trivial-kernel injectivity test {#thm:trivial-kernel-injective}
> A homomorphism $\varphi:G\to H$ is injective if and only if
> $\ker(\varphi)=\{e_G\}$ [cite: pinter-book-of-abstract-algebra Ch. 14,
> exercise F2] [cite: dummit-foote-abstract-algebra section 1.6].

> [!proof]
> If $\varphi$ is injective and $g\in\ker(\varphi)$, then
> $\varphi(g)=e_H=\varphi(e_G)$, so $g=e_G$. Conversely, assume the kernel is
> $\{e_G\}$ and suppose $\varphi(a)=\varphi(b)$. Then
> $e_H=\varphi(a)\varphi(b)^{-1}=\varphi(ab^{-1})$, so
> $ab^{-1}\in\ker(\varphi)$. Thus $ab^{-1}=e_G$, and $a=b$.

### Isomorphisms And Automorphisms

> [!def] Isomorphism and automorphism {#def:isomorphism-automorphism}
> An isomorphism is a bijective homomorphism. An automorphism of $G$ is an
> isomorphism $G\to G$. Isomorphic groups have the same group structure, even if
> their elements are named differently [cite: judson-aata Ch. 9 and Ch. 11.5]
> [cite: pinter-book-of-abstract-algebra Ch. 9 and Ch. 14].

> [!thm] Isomorphisms transport structure {#thm:isomorphism-transports-structure}
> Let $\varphi:G\to H$ be an isomorphism. Then
> $\varphi(g^n)=\varphi(g)^n$ for every integer $n$, element orders are
> preserved, subgroups of $G$ correspond to subgroups of $H$, and normal
> subgroups of $G$ correspond to normal subgroups of $H$.

> [!proof]
> The power identity follows by repeated use of the homomorphism law and the
> inverse identity. If $g^n=e_G$, then
> $\varphi(g)^n=\varphi(g^n)=e_H$; applying the same argument to
> $\varphi^{-1}$ gives equality of orders. Images of subgroups are subgroups by
> the image theorem. Since an isomorphism is bijective, every subgroup of $H$ is
> the image of a unique subgroup of $G$. For normality, if $N\trianglelefteq G$,
> $h=\varphi(g)$, and $u=\varphi(n)\in\varphi(N)$, then
> $huh^{-1}=\varphi(gng^{-1})\in\varphi(N)$.

> [!lemma] Fibers are kernel cosets {#lemma:fibers-are-kernel-cosets}
> For a homomorphism $\varphi:G\to H$ with kernel $K$,
> $\varphi(a)=\varphi(b)$ if and only if $a^{-1}b\in K$.

> [!proof]
> The equality $\varphi(a)=\varphi(b)$ is equivalent to
> $e_H=\varphi(a)^{-1}\varphi(b)=\varphi(a^{-1}b)$. This is exactly the
> condition $a^{-1}b\in K$.

> [!thm] First Isomorphism Theorem preview {#thm:first-isomorphism-preview}
> If $\varphi:G\to H$ is a homomorphism with kernel $K$, then the quotient group
> $G/K$ will be defined in the next chapter, and the First Isomorphism Theorem
> says that $G/K$ is isomorphic to $\operatorname{im}(\varphi)$
> [cite: judson-aata Theorem 11.10]
> [cite: pinter-book-of-abstract-algebra Ch. 16]
> [cite: dummit-foote-abstract-algebra section 3.3].

> [!proof]
> This chapter proves the two facts the theorem needs before quotient groups
> can be used: $K$ is normal, and two elements have the same image exactly when
> they differ by an element of $K$. Thus the future quotient will identify
> precisely the elements that the homomorphism already identifies, and no
> others.

> [!thm] Homomorphism analysis test {#thm:abstract-algebra-homomorphisms-test}
> A homomorphism analysis is complete when it verifies well-definedness if
> quotient notation is present, verifies the operation law, computes kernel and
> image, decides injectivity by the kernel, decides surjectivity by the image,
> and records whether the map is an isomorphism or automorphism.

### Examples

> [!example] Cyclic kernel and image {#ex:cyclic-z18-to-z6}
> **Problem.** Compute the kernel and image of
> $\varphi:\mathbb{Z}_{18}\to\mathbb{Z}_6$ given by
> $\varphi([x]_{18})=[2x]_6$.
> **Setup.** The groups are additive. The formula is well-defined because
> replacing $x$ by $x+18t$ changes $2x$ by $36t$, which is $0$ modulo $6$.
> **Steps.**
> 1. Check the operation law $\varphi([x]+[y])=[2x+2y]=\varphi([x])+\varphi([y])$.
> 2. Solve $[2x]_6=[0]_6$, so $6\mid 2x$, hence $3\mid x$.
> 3. List the image values $[2x]_6$.
> **Answer.** The kernel is
> $\{[0],[3],[6],[9],[12],[15]\}$ in $\mathbb{Z}_{18}$. The image is
> $\{[0],[2],[4]\}$ in $\mathbb{Z}_6$.
> **Check.** The image has three elements and the kernel has six; this matches
> the later First Isomorphism Theorem preview because $18/6=3$.

> [!example] Symmetric-group sign map {#ex:s3-sign-kernel}
> **Problem.** For $\operatorname{sgn}:S_3\to\{1,-1\}$, compute kernel and
> image.
> **Setup.** The codomain is a multiplicative group. Even permutations map to
> $1$, odd permutations map to $-1$.
> **Steps.**
> 1. Use $\operatorname{sgn}(\sigma\tau)=\operatorname{sgn}(\sigma)\operatorname{sgn}(\tau)$.
> 2. The kernel consists of permutations with sign $1$.
> 3. Since transpositions have sign $-1$, both codomain values occur.
> **Answer.** The kernel is $A_3=\{(),(123),(132)\}$, and the image is
> $\{1,-1\}$.
> **Check.** The kernel is normal by the kernel normality theorem; here it is
> also the familiar index-two subgroup of $S_3$.

> [!example] Determinant homomorphism {#ex:determinant-gl2}
> **Problem.** Compute kernel and image for
> $\det:GL_2(\mathbb{R})\to\mathbb{R}^{\times}$.
> **Setup.** Both groups are multiplicative: matrix multiplication in the
> domain and nonzero real multiplication in the codomain.
> **Steps.**
> 1. Use $\det(AB)=\det(A)\det(B)$.
> 2. The kernel is the set of invertible matrices with determinant $1$.
> 3. For any $r\in\mathbb{R}^{\times}$, the matrix $\begin{pmatrix}r&0\\0&1\end{pmatrix}$ has determinant $r$.
> **Answer.** The kernel is $SL_2(\mathbb{R})$, and the image is all of
> $\mathbb{R}^{\times}$.
> **Check.** The determinant map is surjective but not injective, since many
> different matrices have determinant $1$ [cite: judson-aata Example 11.6 and
> Ch. 12.1].

> [!example] Inner automorphism {#ex:inner-automorphism}
> **Problem.** Let $P\in GL_2(\mathbb{R})$. Show that
> $c_P(A)=PAP^{-1}$ defines an automorphism of $GL_2(\mathbb{R})$.
> **Setup.** The domain and codomain are the same group, so an automorphism must
> be a bijective homomorphism.
> **Steps.**
> 1. Compute $c_P(AB)=PABP^{-1}=(PAP^{-1})(PBP^{-1})$.
> 2. The inverse map is $c_{P^{-1}}$.
> 3. Therefore $c_P$ is bijective and operation-preserving.
> **Answer.** The map $A\mapsto PAP^{-1}$ is an automorphism of
> $GL_2(\mathbb{R})$.
> **Check.** Conjugation changes coordinates inside the same group and
> preserves multiplication.

### Working Method

1. Name both groups and their operations.
2. Check well-definedness when residue classes or cosets appear.
3. Verify $\varphi(xy)=\varphi(x)\varphi(y)$.
4. Compute $\ker(\varphi)$ by solving $\varphi(g)=e_H$.
5. Compute $\operatorname{im}(\varphi)$ by describing all values reached.
6. Use $\ker(\varphi)=\{e_G\}$ for injectivity and
   $\operatorname{im}(\varphi)=H$ for surjectivity.
7. If both tests pass, record an isomorphism; if domain equals codomain, record
   an automorphism.

## Exercises

**Exercise 1 {#exr:cyclic-kernel-image}.** Let
$\psi:\mathbb{Z}_{20}\to\mathbb{Z}_{10}$ be
$\psi([x]_{20})=[4x]_{10}$. Prove that $\psi$ is a homomorphism and compute its
kernel and image.

**Exercise 2 {#exr:s3-sign-map}.** In $S_3$, compute the kernel and image of
the sign map. Then decide whether the map is injective, surjective, or an
isomorphism.

**Exercise 3 {#exr:determinant-kernel-image}.** For
$\det:GL_3(\mathbb{R})\to\mathbb{R}^{\times}$, compute kernel and image.

**Exercise 4 {#exr:trivial-kernel-proof}.** Prove directly that a homomorphism
with trivial kernel is injective.

**Exercise 5 {#exr:z10-automorphism}.** Let
$\alpha:\mathbb{Z}_{10}\to\mathbb{Z}_{10}$ be
$\alpha([x])=[3x]$. Prove that $\alpha$ is an automorphism and find its inverse.

**Exercise 6 {#exr:fiber-fit-preview}.** Let
$\varphi:G\to H$ be a homomorphism with kernel $K$. Prove that
$\varphi(a)=\varphi(b)$ exactly when $aK=bK$. Explain how this previews the
First Isomorphism Theorem.

**Exercise 7 {#exr:error-not-well-defined}.** A student defines
$f:\mathbb{Z}_6\to\mathbb{Z}_4$ by $f([x]_6)=[x]_4$ and then says the kernel is
$\{[0]\}$. Find the error and give the correct diagnosis.

## Complete Solutions

**Solution 1 {#sol:cyclic-kernel-image}.** The formula is well-defined because
changing $x$ by $20t$ changes $4x$ by $80t$, a multiple of $10$. It preserves
addition:
$\psi([x]+[y])=[4x+4y]=\psi([x])+\psi([y])$. The kernel solves
$4x\equiv0\pmod{10}$, so $10\mid4x$, equivalently $5\mid2x$, hence $5\mid x$.
Thus
$\ker(\psi)=\{[0],[5],[10],[15]\}$. The image is generated by $[4]$ in
$\mathbb{Z}_{10}$, so it is $\{[0],[2],[4],[6],[8]\}$.

**Solution 2 {#sol:s3-sign-map}.** The kernel is the even permutations:
$A_3=\{(),(123),(132)\}$. The image is $\{1,-1\}$ because the identity is even
and any transposition is odd. The map is surjective. It is not injective since
its kernel is not trivial. Therefore it is not an isomorphism.

**Solution 3 {#sol:determinant-kernel-image}.** The determinant law gives a
homomorphism. The kernel is
$SL_3(\mathbb{R})=\{A\in GL_3(\mathbb{R}):\det(A)=1\}$. The image is all of
$\mathbb{R}^{\times}$ because
$\operatorname{diag}(r,1,1)$ has determinant $r$ for every nonzero real $r$.

**Solution 4 {#sol:trivial-kernel-proof}.** Suppose
$\varphi(a)=\varphi(b)$. Then
$e_H=\varphi(a)^{-1}\varphi(b)=\varphi(a^{-1}b)$. Hence
$a^{-1}b\in\ker(\varphi)=\{e_G\}$, so $a^{-1}b=e_G$ and $a=b$.

**Solution 5 {#sol:z10-automorphism}.** The map is well-defined and additive.
Since $\gcd(3,10)=1$, multiplication by $3$ permutes the residue classes modulo
$10$. The inverse multiplier is $7$, because $3\cdot7\equiv1\pmod{10}$. Thus
$\alpha^{-1}([y])=[7y]$, and $\alpha$ is an automorphism.

**Solution 6 {#sol:fiber-fit-preview}.** The equality $aK=bK$ is equivalent to
$a^{-1}b\in K$. Since $K=\ker(\varphi)$, this is equivalent to
$\varphi(a^{-1}b)=e_H$, which is equivalent to $\varphi(a)=\varphi(b)$. Thus
cosets of the kernel are exactly fibers of the map. The First Isomorphism
Theorem turns those fibers into the elements of $G/K$ and identifies that
quotient with the image.

**Solution 7 {#sol:error-not-well-defined}.** The proposed formula is not
well-defined: in $\mathbb{Z}_6$, $[0]_6=[6]_6$, but the formula gives
$[0]_4$ from representative $0$ and $[6]_4=[2]_4$ from representative $6$.
Since equal inputs would receive different outputs, there is no function
$\mathbb{Z}_6\to\mathbb{Z}_4$ with this rule. Kernel language does not apply.

## Replies

To the first objection: the formula is only the start. Kernel and image are the
subgroup data forced by the homomorphism law. To the second: isomorphisms are
important because they are the bijective homomorphisms, but the general case
must come first; otherwise there is no way to describe exactly how a map loses
information.
