---
title: Quotient Groups
status: tested
sources:
  - abstract-algebra-repo-derived
  - judson-aata Ch. 10
  - judson-aata Theorems 11.10 and 11.12
  - pinter-book-of-abstract-algebra Ch. 15-16
  - dummit-foote-abstract-algebra section 3.1 and section 3.3
kg_deps:
  def:normal-subgroup:
    - 02-subgroups#def:abstract-algebra-subgroups
    - 02-subgroups#def:coset-and-index
  def:quotient-group:
    - def:normal-subgroup
  def:abstract-algebra-quotient-groups:
    - def:quotient-group
  def:commutator-subgroup:
    - def:normal-subgroup
  thm:normality-tests:
    - def:normal-subgroup
  thm:quotient-group-construction:
    - def:normal-subgroup
    - def:quotient-group
  thm:first-isomorphism-theorem:
    - def:quotient-group
    - 03-homomorphisms#def:homomorphism-kernel
    - 03-homomorphisms#def:homomorphism-image
  thm:second-isomorphism-theorem:
    - thm:first-isomorphism-theorem
  thm:third-isomorphism-theorem:
    - thm:first-isomorphism-theorem
  thm:commutator-quotient-abelian:
    - def:commutator-subgroup
    - thm:quotient-group-construction
  thm:abstract-algebra-quotient-groups-test:
    - thm:quotient-group-construction
    - thm:first-isomorphism-theorem
exports:
  - def:normal-subgroup
  - def:quotient-group
  - def:abstract-algebra-quotient-groups
  - def:commutator-subgroup
  - thm:normality-tests
  - thm:quotient-group-construction
  - thm:first-isomorphism-theorem
  - thm:second-isomorphism-theorem
  - thm:third-isomorphism-theorem
  - thm:commutator-quotient-abelian
  - thm:abstract-algebra-quotient-groups-test
  - ex:z-mod-n-quotient
  - ex:s3-mod-a3
  - ex:nonnormal-coset-failure
  - ex:commutator-quotient-s3
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Whether cosets of a subgroup may always be multiplied, or only when the
subgroup is normal.

## Learning Targets

- Verify normality before writing $G/N$ as a group.
- Define the quotient operation on cosets and prove it is well-defined.
- Use $\mathbb{Z}/n\mathbb{Z}$, $S_3/A_3$, and commutator quotients as model
  examples.
- Prove the First Isomorphism Theorem, then derive the Second and Third
  Isomorphism Theorems from it.
- Diagnose the common error of forming a quotient by a nonnormal subgroup.

## Prerequisites

This chapter uses groups, subgroups, cosets, and Lagrange theorem from
[[02-subgroups#def:coset-and-index|Subgroups]], plus kernels and images from
[[03-homomorphisms#def:homomorphism-kernel|Homomorphisms]]. Products are
written multiplicatively unless an example explicitly uses additive notation.

## Objections

One objection says that $G/H$ should be available for every subgroup $H\leq G$,
because cosets already partition $G$. Another says that the isomorphism
theorems are only naming conventions for homomorphisms and need not be proved
after kernels have been introduced.

## On The Contrary

Cosets can partition a group without carrying a group operation. The missing
condition is exactly normality: it is what makes the product of cosets
independent of representative choice [cite: judson-aata Ch. 10]
[cite: pinter-book-of-abstract-algebra Ch. 15].

## I Answer That

A quotient group is not obtained by dividing a group by a smaller group. It is
obtained by identifying elements that differ by a normal subgroup. The cosets
become the new elements, and normality is the hypothesis that lets those new
elements inherit a well-defined operation.

> [!def] Normal subgroup {#def:normal-subgroup}
> Let $N\leq G$. The subgroup $N$ is **normal** in $G$, written
> $N\trianglelefteq G$, when
> $$
> gNg^{-1}=N
> $$
> for every $g\in G$. Equivalently, every left coset equals the corresponding
> right coset: $gN=Ng$ for all $g\in G$ [cite: judson-aata Ch. 10]
> [cite: dummit-foote-abstract-algebra section 3.1].

Normality is stronger than being a subgroup. It says that conjugating by any
element of the ambient group does not move $N$ to a different subgroup. In an
abelian group every subgroup is normal, because $gng^{-1}=n$ for all
$g,n\in G$. In a nonabelian group this check is real work.

> [!thm] Normality tests {#thm:normality-tests}
> For $N\leq G$, the following conditions are equivalent:
>
> 1. $N\trianglelefteq G$.
> 2. $gNg^{-1}\subseteq N$ for every $g\in G$.
> 3. $gN=Ng$ for every $g\in G$.
>
> [!proof]
> The first condition immediately implies the second. If the second holds for
> every $g$, then applying it to $g^{-1}$ gives $g^{-1}Ng\subseteq N$; after
> conjugating by $g$, this gives $N\subseteq gNg^{-1}$. Hence
> $gNg^{-1}=N$.
>
> Finally, $gNg^{-1}=N$ is equivalent to $gN=Ng$: multiplying
> $gNg^{-1}=N$ on the right by $g$ gives $gN=Ng$, and multiplying $gN=Ng$ on
> the right by $g^{-1}$ gives $gNg^{-1}=N$.

> [!def] Quotient group {#def:quotient-group}
> If $N\trianglelefteq G$, the **quotient group** $G/N$ is the set of left
> cosets
> $$
> G/N=\{gN:g\in G\}
> $$
> with operation
> $$
> (aN)(bN)=(ab)N.
> $$
> This construction is also called a factor group
> [cite: pinter-book-of-abstract-algebra Ch. 15].

> [!def] Quotient groups chapter anchor {#def:abstract-algebra-quotient-groups}
> In this chapter, **quotient groups** means the normal-subgroup construction
> above: cosets of $N\trianglelefteq G$ become the elements of $G/N$, with
> multiplication inherited from $G$ by $(aN)(bN)=(ab)N$.

The definition is not legal until $N$ is known to be normal. The formula uses
representatives $a$ and $b$, but a coset has many representatives. A quotient
group exists only if choosing different representatives gives the same product
coset.

> [!thm] Quotient group construction {#thm:quotient-group-construction}
> If $N\trianglelefteq G$, then the rule
> $(aN)(bN)=(ab)N$ is well-defined and makes $G/N$ a group.
>
> [!proof]
> Suppose $aN=a'N$ and $bN=b'N$. Then $a'=an$ and $b'=bm$ for some
> $n,m\in N$. Therefore
> $$
> a'b'=anbm=ab(b^{-1}nb)m.
> $$
> Since $N$ is normal, $b^{-1}nb\in N$, and since $N$ is a subgroup,
> $(b^{-1}nb)m\in N$. Thus $a'b'\in abN$, so $a'b'N=abN$. The product coset
> is independent of representatives.
>
> Associativity follows from associativity in $G$:
> $((aN)(bN))(cN)=((ab)c)N=(a(bc))N=(aN)((bN)(cN))$. The identity is
> $N=eN$, and the inverse of $aN$ is $a^{-1}N$. Hence $G/N$ is a group.

### Examples

> [!example] Integers modulo $n$ {#ex:z-mod-n-quotient}
> **Problem.** Realize $\mathbb{Z}/n\mathbb{Z}$ as a quotient group.
> **Setup.** Work in the additive group $\mathbb{Z}$. The subgroup
> $n\mathbb{Z}$ is normal because $\mathbb{Z}$ is abelian.
> **Steps.**
> 1. The coset of $a$ is $a+n\mathbb{Z}$, usually written $[a]_n$.
> 2. Coset addition is $[a]_n+[b]_n=[a+b]_n$.
> 3. The identity is $[0]_n$ and the inverse of $[a]_n$ is $[-a]_n$.
> **Answer.** The familiar residue-class group $\mathbb{Z}/n\mathbb{Z}$ is
> the quotient of $\mathbb{Z}$ by the normal subgroup $n\mathbb{Z}$.
> **Check.** Changing $a$ by a multiple of $n$ and $b$ by a multiple of $n$
> changes $a+b$ by a multiple of $n$, so the operation is well-defined.

> [!example] The quotient $S_3/A_3$ {#ex:s3-mod-a3}
> **Problem.** Form the quotient of $S_3$ by
> $A_3=\{e,(123),(132)\}$.
> **Setup.** The sign map
> $\operatorname{sgn}:S_3\to\{1,-1\}$ has kernel $A_3$, so $A_3$ is normal by
> the kernel normality theorem.
> **Steps.**
> 1. The cosets are $A_3$ and $(12)A_3$.
> 2. The nonidentity coset squared is $A_3$, because $(12)^2=e$.
> 3. Thus the quotient has two elements.
> **Answer.** $S_3/A_3$ is isomorphic to the cyclic group of order $2$.
> **Check.** The quotient has order $[S_3:A_3]=2$, and the First Isomorphism
> Theorem later identifies it with the image of the sign map
> [cite: judson-aata Ch. 10 and Theorem 11.10].

> [!example] What fails without normality {#ex:nonnormal-coset-failure}
> **Problem.** Explain why $S_3/\langle(12)\rangle$ is not a quotient group.
> **Setup.** Let $H=\langle(12)\rangle=\{e,(12)\}$.
> **Steps.**
> 1. Conjugating $(12)$ by $(123)$ gives $(23)$, which is not in $H$.
> 2. Thus $H$ is not normal.
> 3. The proposed product of cosets depends on representative choice: since $eH=(12)H$, multiplying by $(123)H$ gives either $(123)H$ or $(23)H$, which are different cosets.
> **Answer.** The notation $S_3/H$ is only a set of cosets, not a quotient
> group.
> **Check.** The failure is not size. The cosets still partition $S_3$; the
> group operation is what fails.

## The Isomorphism Theorems

The isomorphism theorems explain why quotients are natural rather than
artificial. A homomorphism already identifies elements in the same kernel
coset. The quotient by that kernel turns this identification into an honest
isomorphism.

> [!thm] First Isomorphism Theorem {#thm:first-isomorphism-theorem}
> Let $\varphi:G\to H$ be a group homomorphism with kernel $K$. Then
> $K\trianglelefteq G$, and
> $$
> G/K\cong \operatorname{im}(\varphi).
> $$
> The isomorphism is
> $$
> \overline{\varphi}(gK)=\varphi(g).
> $$
> [cite: judson-aata Theorem 11.10]
> [cite: pinter-book-of-abstract-algebra Ch. 16]
> [cite: dummit-foote-abstract-algebra section 3.3]
>
> [!proof]
> Kernel normality was proved in the homomorphism chapter: if $k\in K$, then
> $\varphi(gkg^{-1})=\varphi(g)e_H\varphi(g)^{-1}=e_H$, so
> $gkg^{-1}\in K$.
>
> Define $\overline{\varphi}:G/K\to\operatorname{im}(\varphi)$ by
> $\overline{\varphi}(gK)=\varphi(g)$. To prove this is well-defined, suppose
> $gK=g'K$. Then $g'^{-1}g\in K$, so
> $e_H=\varphi(g'^{-1}g)=\varphi(g')^{-1}\varphi(g)$. Hence
> $\varphi(g)=\varphi(g')$.
>
> The map is a homomorphism because
> $$
> \overline{\varphi}((gK)(hK))
> =\overline{\varphi}(ghK)
> =\varphi(gh)
> =\varphi(g)\varphi(h)
> =\overline{\varphi}(gK)\overline{\varphi}(hK).
> $$
> It is surjective onto $\operatorname{im}(\varphi)$ by definition of the
> image. Its kernel consists of the cosets $gK$ with $\varphi(g)=e_H$, exactly
> the coset $K$. Therefore the kernel is trivial, so
> $\overline{\varphi}$ is injective. It is a bijective homomorphism, hence an
> isomorphism.

> [!thm] Second Isomorphism Theorem {#thm:second-isomorphism-theorem}
> Let $A\leq G$ and let $N\trianglelefteq G$. Then $AN$ is a subgroup of $G$,
> $N\trianglelefteq AN$, $A\cap N\trianglelefteq A$, and
> $$
> A/(A\cap N)\cong AN/N.
> $$
> [cite: judson-aata Theorem 11.12]
> [cite: dummit-foote-abstract-algebra section 3.3]
>
> [!proof]
> Since $N$ is normal, the product of elements $a_1n_1$ and $a_2n_2$ can be
> rewritten as
> $a_1a_2(a_2^{-1}n_1a_2)n_2$, which lies in $AN$; inverses are handled the
> same way. Thus $AN\leq G$, and $N$ is normal in $AN$.
>
> Define $\psi:A\to AN/N$ by $\psi(a)=aN$. This is a homomorphism. Its image is
> all of $AN/N$, because every coset $(an)N$ equals $aN$. Its kernel is
> $A\cap N$. By the First Isomorphism Theorem,
> $A/(A\cap N)\cong AN/N$.

> [!thm] Third Isomorphism Theorem {#thm:third-isomorphism-theorem}
> Let $K\trianglelefteq G$, let $N\trianglelefteq G$, and suppose $K\leq N$.
> Then $N/K\trianglelefteq G/K$, and
> $$
> (G/K)/(N/K)\cong G/N.
> $$
> [cite: dummit-foote-abstract-algebra section 3.3]
>
> [!proof]
> Define $\theta:G/K\to G/N$ by $\theta(gK)=gN$. This is well-defined because
> $K\leq N$: if $gK=g'K$, then $g'^{-1}g\in K\subseteq N$, so $gN=g'N$.
> It is a homomorphism and is clearly surjective. Its kernel is the set of
> cosets $gK$ with $gN=N$, namely $g\in N$, so the kernel is $N/K$.
> By the First Isomorphism Theorem,
> $(G/K)/(N/K)\cong G/N$. Since $N/K$ is a kernel, it is normal in $G/K$.

## Commutator Quotients

> [!def] Commutator subgroup {#def:commutator-subgroup}
> For a group $G$, a commutator is an element
> $$
> [x,y]=xyx^{-1}y^{-1}.
> $$
> The **commutator subgroup** $[G,G]$ is the subgroup generated by all
> commutators. It is also called the derived subgroup
> [cite: pinter-book-of-abstract-algebra Ch. 15].

> [!thm] Commutator quotient is abelian {#thm:commutator-quotient-abelian}
> The subgroup $[G,G]$ is normal in $G$, and $G/[G,G]$ is abelian.
>
> [!proof]
> Conjugating a commutator by $g$ gives
> $$
> g[x,y]g^{-1}=[gxg^{-1},gyg^{-1}],
> $$
> another commutator. Therefore conjugation carries the generating set of
> $[G,G]$ into itself, so $[G,G]$ is normal.
>
> In $G/[G,G]$,
> $$
> (x[G,G])(y[G,G])=xy[G,G].
> $$
> Since $xyx^{-1}y^{-1}\in [G,G]$, we have $xy[G,G]=yx[G,G]$. Thus the cosets
> of $x$ and $y$ commute in the quotient.

> [!example] Commutator quotient of $S_3$ {#ex:commutator-quotient-s3}
> **Problem.** Identify $S_3/[S_3,S_3]$.
> **Setup.** Every commutator has sign $1$, so $[S_3,S_3]\leq A_3$.
> **Steps.**
> 1. Compute $[(12),(23)]=(132)$.
> 2. The element $(132)$ generates $A_3$.
> 3. Hence $A_3\leq [S_3,S_3]$.
> **Answer.** $[S_3,S_3]=A_3$, so
> $S_3/[S_3,S_3]\cong S_3/A_3\cong C_2$.
> **Check.** The quotient is abelian, as the commutator-quotient theorem
> predicts.

> [!thm] Quotient group test {#thm:abstract-algebra-quotient-groups-test}
> A quotient-group solution is complete when it identifies the subgroup,
> verifies normality before forming $G/N$, proves or invokes well-defined
> coset multiplication, computes with cosets rather than representatives alone,
> and uses the isomorphism theorems only after their hypotheses are checked.

### Working Method

1. Name the ambient group $G$ and candidate subgroup $N$.
2. Verify $N\leq G$.
3. Verify normality: use conjugation, left-right cosets, index $2$, or kernel
   normality.
4. Define cosets and the operation $(aN)(bN)=(ab)N$.
5. Check representative independence if the construction is new.
6. For homomorphisms, compute kernel and image, then use the First Isomorphism
   Theorem.
7. For subgroup/quotient towers, check inclusions and normality before using
   the Second or Third Isomorphism Theorem.

## Exercises

**Exercise 1 {#exr:zn-quotient}.** In the additive group $\mathbb{Z}$, verify
that $8\mathbb{Z}$ is normal, form $\mathbb{Z}/8\mathbb{Z}$, compute
$[3]+[7]$, and find the inverse of $[5]$.

**Exercise 2 {#exr:abelian-normal-concept}.** Explain why every subgroup of an
abelian group is normal, and explain why this does not prove that
$\langle(12)\rangle$ is normal in $S_3$.

**Exercise 3 {#exr:quotient-well-defined-proof}.** Prove directly that if
$N\trianglelefteq G$, then $(aN)(bN)=abN$ is independent of representatives.

**Exercise 4 {#exr:s3-a3-quotient}.** Verify that $A_3\trianglelefteq S_3$ and
identify $S_3/A_3$ up to isomorphism.

**Exercise 5 {#exr:second-iso-integers}.** In the additive group
$\mathbb{Z}$, let $A=4\mathbb{Z}$ and $N=6\mathbb{Z}$. Use the Second
Isomorphism Theorem to identify $A/(A\cap N)$ with $(A+N)/N$.

**Exercise 6 {#exr:s3-commutator-quotient}.** Prove that
$[S_3,S_3]=A_3$ and identify the quotient $S_3/[S_3,S_3]$.

**Exercise 7 {#exr:third-iso-integers}.** Let $K=12\mathbb{Z}$ and
$N=4\mathbb{Z}$ inside $\mathbb{Z}$. Use the Third Isomorphism Theorem to
identify $(\mathbb{Z}/K)/(N/K)$.

**Exercise 8 {#exr:nonnormal-error}.** A student says:
"Since $H=\langle(12)\rangle$ has order $2$ in $S_3$, the quotient
$S_3/H$ has three elements." Diagnose the error.

## Complete Solutions

**Solution 1 {#sol:zn-quotient}.** The group $\mathbb{Z}$ is abelian, so every
subgroup is normal; in particular $8\mathbb{Z}\trianglelefteq\mathbb{Z}$.
The quotient has cosets $[a]=a+8\mathbb{Z}$ and operation
$[a]+[b]=[a+b]$. Thus $[3]+[7]=[10]=[2]$. The inverse of $[5]$ is
$[-5]=[3]$.

**Solution 2 {#sol:abelian-normal-concept}.** If $G$ is abelian and $H\leq G$,
then $ghg^{-1}=gg^{-1}h=h$ for every $g\in G$ and $h\in H$, so
$gHg^{-1}=H$. This argument uses commutativity in the ambient group. It cannot
be applied to $S_3$, which is nonabelian. Indeed,
$(123)(12)(123)^{-1}=(23)$, not an element of $\langle(12)\rangle$.

**Solution 3 {#sol:quotient-well-defined-proof}.** Suppose $aN=a'N$ and
$bN=b'N$. Then $a'=an$ and $b'=bm$ for some $n,m\in N$. Hence
$a'b'=anbm=ab(b^{-1}nb)m$. Since $N$ is normal, $b^{-1}nb\in N$, and then
$(b^{-1}nb)m\in N$. Thus $a'b'N=abN$, so the product does not depend on the
chosen representatives.

**Solution 4 {#sol:s3-a3-quotient}.** The subgroup $A_3$ is the kernel of the
sign homomorphism $\operatorname{sgn}:S_3\to\{1,-1\}$, so it is normal. The
quotient has two cosets, $A_3$ and $(12)A_3$. The nonidentity coset has square
$A_3$, so the quotient is cyclic of order $2$.

**Solution 5 {#sol:second-iso-integers}.** Since $\mathbb{Z}$ is abelian, all
subgroups are normal. We have $A+N=4\mathbb{Z}+6\mathbb{Z}=2\mathbb{Z}$ and
$A\cap N=12\mathbb{Z}$. The Second Isomorphism Theorem gives
$$
4\mathbb{Z}/12\mathbb{Z}\cong 2\mathbb{Z}/6\mathbb{Z}.
$$
Both quotients have three elements; under the theorem, $4+12\mathbb{Z}$ maps
to $4+6\mathbb{Z}$.

**Solution 6 {#sol:s3-commutator-quotient}.** The sign of any commutator is
$1$, so $[S_3,S_3]\leq A_3$. But
$[(12),(23)]=(132)$, and $(132)$ generates $A_3$. Therefore
$A_3\leq [S_3,S_3]$, so equality holds. Hence
$S_3/[S_3,S_3]\cong S_3/A_3\cong C_2$.

**Solution 7 {#sol:third-iso-integers}.** We have
$12\mathbb{Z}\leq4\mathbb{Z}$ and all subgroups are normal. The Third
Isomorphism Theorem gives
$$
(\mathbb{Z}/12\mathbb{Z})/(4\mathbb{Z}/12\mathbb{Z})
\cong \mathbb{Z}/4\mathbb{Z}.
$$
The subgroup $4\mathbb{Z}/12\mathbb{Z}$ has three elements inside
$\mathbb{Z}/12\mathbb{Z}$, so the quotient has four elements, matching
$\mathbb{Z}/4\mathbb{Z}$.

**Solution 8 {#sol:nonnormal-error}.** The order computation is not the first
test. To form a quotient group, $H$ must be normal. Here
$H=\{e,(12)\}$ is not normal because conjugating $(12)$ by $(123)$ gives
$(23)\notin H$. The cosets of $H$ exist as a partition of $S_3$, but their
products are not well-defined. Thus $S_3/H$ is not a quotient group.

## Replies

To the first objection: cosets of any subgroup partition $G$, but quotient
groups require more than a partition. Normality is the compatibility condition
that lets the operation descend to the set of cosets.

To the second objection: kernels motivate quotients, but the First Isomorphism
Theorem still needs a proof. Its well-definedness step is exactly where
quotient groups earn their role.
