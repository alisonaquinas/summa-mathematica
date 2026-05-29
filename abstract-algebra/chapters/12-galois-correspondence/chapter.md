---
title: Galois Correspondence
status: tested
sources:
  - abstract-algebra-repo-derived
  - judson-aata
  - dummit-foote-abstract-algebra
  - pinter-book-of-abstract-algebra
kg_deps:
  def:galois-automorphism-group:
    - 11-field-extensions#def:field-extension
    - 03-homomorphisms#def:isomorphism-automorphism
  def:fixed-field:
    - def:galois-automorphism-group
  def:galois-extension:
    - 11-field-extensions#def:separable-extension
    - 11-field-extensions#def:normal-extension
  thm:galois-order-degree:
    - def:galois-extension
    - def:galois-automorphism-group
  thm:fundamental-theorem-galois-theory:
    - def:galois-extension
    - def:fixed-field
    - thm:galois-order-degree
  prop:normal-subgroups-intermediate-galois:
    - thm:fundamental-theorem-galois-theory
  def:abstract-algebra-galois-correspondence:
    - def:galois-automorphism-group
    - def:fixed-field
    - thm:fundamental-theorem-galois-theory
  thm:abstract-algebra-galois-correspondence-test:
    - def:galois-extension
    - thm:fundamental-theorem-galois-theory
    - prop:normal-subgroups-intermediate-galois
exports:
  - def:galois-automorphism-group
  - def:fixed-field
  - def:galois-extension
  - thm:galois-order-degree
  - thm:fundamental-theorem-galois-theory
  - prop:normal-subgroups-intermediate-galois
  - def:abstract-algebra-galois-correspondence
  - thm:abstract-algebra-galois-correspondence-test
  - ex:quadratic-correspondence
  - ex:biquadratic-correspondence
  - ex:non-galois-cubic-warning
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Whether the Galois correspondence is a table-making trick, or a theorem about
which symmetries fix which fields?

## Learning Targets

- Define $\operatorname{Gal}(L/K)$ as an automorphism group over a base field.
- Compute fixed fields $L^H$ for subgroups $H\leq \operatorname{Gal}(L/K)$.
- Verify the finite Galois hypotheses: finite, separable, and normal.
- State the Fundamental Theorem of Galois Theory with its hypotheses.
- Use the inclusion-reversing subgroup/intermediate-field correspondence.
- Diagnose the error of applying the theorem to a non-Galois extension.

## Prerequisites

This chapter uses automorphisms from
[[03-homomorphisms#def:isomorphism-automorphism|Homomorphisms]] and field
extensions, splitting fields, separability, and normality from
[[11-field-extensions#def:abstract-algebra-field-extensions|Field Extensions]].
All fields are commutative with identity. The theorem stated here is the finite
case.

## Objections

One objection says that the correspondence only renames the subgroup lattice of
a finite group. Another says that if an extension has degree $n$, then it
should automatically have $n$ automorphisms and the theorem should apply.

## On The Contrary

The theorem begins only after the extension is finite, separable, and normal.
Only then does the automorphism group have the same size as the extension
degree.

## Main Answer

> [!def] Automorphism group over a base field {#def:galois-automorphism-group}
> Let $L/K$ be a field extension. The group
> $\operatorname{Aut}_K(L)$ consists of all field automorphisms
> $\sigma:L\to L$ such that $\sigma(a)=a$ for every $a\in K$. In Galois
> theory this group is written $\operatorname{Gal}(L/K)$ when the extension is
> being studied through its base-fixing symmetries [cite: judson-aata Ch. 23.1]
> [cite: dummit-foote-abstract-algebra Part IV Ch. 14.1].

The base field is part of the data. An automorphism may move elements of $L$,
but it must fix $K$ pointwise. For example, an automorphism of
$\mathbb{Q}(\sqrt{5})$ over $\mathbb{Q}$ must send $\sqrt{5}$ to another root
of $x^2-5$ lying in the same field, so the two possible images are
$\sqrt{5}$ and $-\sqrt{5}$.

> [!def] Fixed field {#def:fixed-field}
> If $H$ is a subgroup of $\operatorname{Aut}_K(L)$, the **fixed field** of
> $H$ is
> $$
> L^H=\{x\in L:\sigma(x)=x\text{ for every }\sigma\in H\}.
> $$
> It is an intermediate field $K\subseteq L^H\subseteq L$
> [cite: judson-aata Ch. 23.1]
> [cite: pinter-book-of-abstract-algebra Ch. 32].

The fixed field is a field because all automorphisms in $H$ respect addition,
multiplication, and inverses. If $x,y\in L^H$, then every $\sigma\in H$ fixes
$x+y$, $xy$, $-x$, and $x^{-1}$ when $x\neq0$. Thus the fixed elements form a
subfield, not merely a set.

The fixed-field operation reverses inclusions. If $H_1\subseteq H_2$, then
more automorphisms are required to fix an element of $L^{H_2}$, so
$L^{H_2}\subseteq L^{H_1}$. Larger subgroup means smaller fixed field.

> [!def] Finite Galois extension {#def:galois-extension}
> In this chapter, a finite extension $L/K$ is **Galois** when it is both
> separable and normal over $K$ [cite: dummit-foote-abstract-algebra Part IV Ch. 14.1]
> [cite: pinter-book-of-abstract-algebra Ch. 32].

Separability says the roots being permuted are distinct. Normality says every
conjugate root forced by an irreducible polynomial over $K$ already lies in
$L$. Together they make every $K$-embedding of $L$ into an algebraic closure
land back in $L$ as a $K$-automorphism.

> [!thm] Automorphism count for finite Galois extensions {#thm:galois-order-degree}
> If $L/K$ is finite Galois, then
> $$
> |\operatorname{Gal}(L/K)|=[L:K].
> $$
> For a finite extension that is not known to be Galois, this equality must
> not be assumed [cite: judson-aata Ch. 23.1]
> [cite: dummit-foote-abstract-algebra Part IV Ch. 14.1].
> [!proof]
> A finite separable extension has as many $K$-embeddings into an algebraic
> closure as its degree. Normality says each such embedding carries $L$ onto
> itself, so those embeddings are precisely the $K$-automorphisms of $L$. If
> separability or normality fails, some embeddings are missing or leave $L$,
> and the count can be smaller.

> [!def] Galois correspondence chapter object {#def:abstract-algebra-galois-correspondence}
> The **Galois correspondence** for a finite Galois extension $L/K$ studies
> the two opposite operations
> $$
> H\longmapsto L^H,\qquad
> M\longmapsto \operatorname{Gal}(L/M),
> $$
> where $H\leq \operatorname{Gal}(L/K)$ and
> $K\subseteq M\subseteq L$.

The theorem says these two operations are inverse to each other. It is not a
correspondence between elements and roots. It is a correspondence between
subgroups of the automorphism group and intermediate fields of the extension.

> [!thm] Fundamental Theorem of Galois Theory {#thm:fundamental-theorem-galois-theory}
> Let $L/K$ be a finite Galois extension and let
> $G=\operatorname{Gal}(L/K)$. Then the maps
> $H\mapsto L^H$ and $M\mapsto \operatorname{Gal}(L/M)$ give an
> inclusion-reversing bijection between subgroups $H\leq G$ and intermediate
> fields $K\subseteq M\subseteq L$ [cite: judson-aata Ch. 23.2]
> [cite: dummit-foote-abstract-algebra Part IV Ch. 14.2]
> [cite: pinter-book-of-abstract-algebra Ch. 32].
>
> Under this correspondence,
> $$
> [L:L^H]=|H|,\qquad [L^H:K]=[G:H],
> $$
> and, for each intermediate field $M$,
> $$
> [L:M]=|\operatorname{Gal}(L/M)|,\qquad
> [M:K]=[G:\operatorname{Gal}(L/M)].
> $$
> [!proof]
> First, $L/M$ is finite Galois for every intermediate field $M$, because
> $L$ is still a splitting field over $M$ and separability is inherited. Thus
> $|\operatorname{Gal}(L/M)|=[L:M]$. Second, for a subgroup $H\leq G$, Artin's
> fixed-field theorem gives $[L:L^H]=|H|$. These degree formulas force the two
> constructions to undo each other: $M\subseteq L^{\operatorname{Gal}(L/M)}$
> and both fields have the same degree below $L$, while
> $H\subseteq\operatorname{Gal}(L/L^H)$ and both groups have the same order.
> Inclusion reversal follows from the definition of fixed elements.

> [!prop] Normal subgroups and Galois intermediate fields {#prop:normal-subgroups-intermediate-galois}
> In the setting of the theorem, let $M=L^H$. Then $M/K$ is Galois exactly
> when $H$ is a normal subgroup of $G$. In that case restriction gives
> $$
> \operatorname{Gal}(M/K)\cong G/H
> $$
> [cite: dummit-foote-abstract-algebra Part IV Ch. 14.2]
> [cite: pinter-book-of-abstract-algebra Ch. 32].
> [!proof]
> Elements of $G$ send the fixed field of $H$ to the fixed field of the
> conjugate subgroup. Thus $M$ is stable under all $K$-automorphisms of $L$
> exactly when $H$ is stable under conjugation. Stability of $M$ is the
> normality condition for $M/K$ inside the finite Galois extension. When this
> holds, restriction $G\to\operatorname{Gal}(M/K)$ is onto and has kernel
> $H$, so the first isomorphism theorem gives the quotient.

### Working Method

1. Name the extension $L/K$ and prove it is finite Galois.
2. Compute $G=\operatorname{Gal}(L/K)$ from its action on generators.
3. List subgroups of $G$.
4. For each subgroup $H$, compute the elements fixed by every element of $H$.
5. Reverse inclusions: larger subgroups correspond to smaller fields.
6. Use normal subgroups, not visual symmetry alone, to decide which
   intermediate extensions are Galois over $K$.

> [!example] Quadratic correspondence {#ex:quadratic-correspondence}
> **Problem.** Find the Galois correspondence for
> $L=\mathbb{Q}(\sqrt{5})$ over $K=\mathbb{Q}$.
> **Setup.** The polynomial $x^2-5$ is irreducible over $\mathbb{Q}$ and
> splits in $L$. Characteristic $0$ gives separability, so $L/K$ is finite
> Galois [cite: judson-aata Ch. 23.1].
> **Steps.**
> 1. The nonidentity automorphism is $\tau(\sqrt{5})=-\sqrt{5}$.
> 2. Hence $G=\{1,\tau\}$ and $|G|=2=[L:K]$ because $L/K$ is finite Galois.
> 3. The subgroup $\{1\}$ fixes all of $L$.
> 4. The subgroup $G$ fixes exactly $\mathbb{Q}$.
> **Answer.** The correspondence is
> $$
> \{1\}\longleftrightarrow L,\qquad
> G\longleftrightarrow \mathbb{Q}.
> $$
> **Check.** The larger subgroup $G$ gives the smaller field $\mathbb{Q}$,
> so the inclusion direction is reversed.

> [!example] Biquadratic correspondence {#ex:biquadratic-correspondence}
> **Problem.** Find all intermediate fields of
> $L=\mathbb{Q}(\sqrt{2},\sqrt{3})$ over $\mathbb{Q}$ by subgroup fixed
> fields.
> **Setup.** The field $L$ is the splitting field of
> $(x^2-2)(x^2-3)$ over $\mathbb{Q}$. It is finite, normal, and separable, so
> the Fundamental Theorem applies [cite: dummit-foote-abstract-algebra Part IV Ch. 14.2].
> **Steps.**
> 1. Let $\sigma_2$ flip $\sqrt{2}$ and fix $\sqrt{3}$; let $\sigma_3$ fix $\sqrt{2}$ and flip $\sqrt{3}$.
> 2. Then $G=\{1,\sigma_2,\sigma_3,\sigma_2\sigma_3\}\cong C_2\times C_2$.
> 3. The subgroup $\langle\sigma_2\rangle$ fixes $\mathbb{Q}(\sqrt{3})$.
> 4. The subgroup $\langle\sigma_3\rangle$ fixes $\mathbb{Q}(\sqrt{2})$.
> 5. The subgroup $\langle\sigma_2\sigma_3\rangle$ fixes $\mathbb{Q}(\sqrt{6})$.
> **Answer.**
> $$
> \begin{array}{c|c}
> H & L^H\\ \hline
> \{1\} & \mathbb{Q}(\sqrt{2},\sqrt{3})\\
> \langle\sigma_2\rangle & \mathbb{Q}(\sqrt{3})\\
> \langle\sigma_3\rangle & \mathbb{Q}(\sqrt{2})\\
> \langle\sigma_2\sigma_3\rangle & \mathbb{Q}(\sqrt{6})\\
> G & \mathbb{Q}
> \end{array}
> $$
> The lattice picture is useful only if the reversal is visible:
> $$
> \begin{array}{ccccc}
> && G &&\\
> & & \langle\sigma_2\rangle\quad
> \langle\sigma_3\rangle\quad
> \langle\sigma_2\sigma_3\rangle &&\\
> && \{1\} &&
> \end{array}
> \qquad\text{corresponds oppositely to}\qquad
> \begin{array}{ccccc}
> && L &&\\
> & & \mathbb{Q}(\sqrt{3})\quad
> \mathbb{Q}(\sqrt{2})\quad
> \mathbb{Q}(\sqrt{6}) &&\\
> && \mathbb{Q} &&
> \end{array}
> $$
> The top subgroup $G$ fixes the bottom field $\mathbb{Q}$, and the bottom
> subgroup $\{1\}$ fixes the top field $L$.
> **Check.** Each order-$2$ subgroup gives a degree-$2$ fixed field because
> $[L:L^H]=|H|=2$. Since $G$ is abelian, every subgroup is normal, so each
> intermediate field is Galois over $\mathbb{Q}$.

> [!example] Non-Galois cubic warning {#ex:non-galois-cubic-warning}
> **Problem.** Explain why the Fundamental Theorem cannot be applied directly
> to $M=\mathbb{Q}(\sqrt[3]{2})$ over $\mathbb{Q}$.
> **Setup.** The polynomial $x^3-2$ is irreducible over $\mathbb{Q}$, so
> $[M:\mathbb{Q}]=3$. It has two nonreal roots
> $\omega\sqrt[3]{2}$ and $\omega^2\sqrt[3]{2}$ that do not lie in the real
> field $M$.
> **Steps.**
> 1. Characteristic $0$ gives separability.
> 2. The extension is not normal because $x^3-2$ has one root in $M$ but does not split in $M$.
> 3. A $\mathbb{Q}$-automorphism of $M$ must send $\sqrt[3]{2}$ to a root of $x^3-2$ lying in $M$, so it must fix $\sqrt[3]{2}$.
> **Answer.** $\operatorname{Aut}_{\mathbb{Q}}(M)$ is trivial, so its order is
> $1$, not $[M:\mathbb{Q}]=3$. The finite Galois hypothesis fails.
> **Check.** The theorem applies instead to the splitting field
> $\mathbb{Q}(\sqrt[3]{2},\omega)$ over $\mathbb{Q}$, not to the single-root
> field $M$.

> [!thm] Galois correspondence work test {#thm:abstract-algebra-galois-correspondence-test}
> A Galois-correspondence solution is complete when it verifies that $L/K$ is
> finite Galois, computes $\operatorname{Gal}(L/K)$ as base-fixing
> automorphisms, computes fixed fields for subgroups, reverses inclusions, and
> uses the equality $|\operatorname{Gal}(L/K)|=[L:K]$ only after the finite
> Galois hypotheses have been established.
> [!proof]
> The finite Galois hypotheses justify the automorphism count and the
> Fundamental Theorem. The automorphism group supplies the subgroup side. Fixed
> fields supply the intermediate-field side. Inclusion reversal prevents the
> common error of drawing the same lattice twice. The final restriction on
> $|\operatorname{Gal}(L/K)|=[L:K]$ excludes nonnormal or inseparable finite
> extensions from being treated as Galois by degree alone.

## Common Failure Modes

The first common error is to compute automorphisms before naming the base
field. Automorphisms over $K$ must fix $K$ pointwise. The second is to use
$|\operatorname{Gal}(L/K)|=[L:K]$ merely because $L/K$ is finite. The equality
belongs to finite Galois extensions. The third is to draw subgroup and field
lattices in the same direction; the correspondence reverses inclusions.

## Practice

**Exercise 1 {#exr:quadratic-fixed-fields}.** Let
$L=\mathbb{Q}(\sqrt{11})$. Prove that $L/\mathbb{Q}$ is Galois, compute
$\operatorname{Gal}(L/\mathbb{Q})$, and list the fixed fields.

**Exercise 2 {#exr:biquadratic-fixed-fields}.** Let
$L=\mathbb{Q}(\sqrt{2},\sqrt{5})$. Let $a$ flip $\sqrt{2}$ and fix
$\sqrt{5}$, and let $b$ fix $\sqrt{2}$ and flip $\sqrt{5}$. Find the fixed
fields of $\langle a\rangle$, $\langle b\rangle$, and $\langle ab\rangle$.

**Exercise 3 {#exr:fixed-field-proof}.** Prove that $L^H$ is a field and that
$H_1\subseteq H_2$ implies $L^{H_2}\subseteq L^{H_1}$.

**Exercise 4 {#exr:non-galois-degree-error}.** A student says:
"Since $[\mathbb{Q}(\sqrt[3]{2}):\mathbb{Q}]=3$, its Galois group has order
$3$, so the Fundamental Theorem applies." Diagnose the error.

**Exercise 5 {#exr:cyclotomic-five-correspondence}.** Let
$L=\mathbb{Q}(\zeta_5)$, where $\zeta_5$ is a primitive fifth root of unity.
Use the known identification
$\operatorname{Gal}(L/\mathbb{Q})\cong(\mathbb{Z}/5\mathbb{Z})^\times$ to
find the unique quadratic intermediate field.

**Exercise 6 {#exr:biquadratic-normal-subgroups}.** In
$\mathbb{Q}(\sqrt{2},\sqrt{3})/\mathbb{Q}$, decide which intermediate fields
are Galois over $\mathbb{Q}$ and identify the corresponding quotient groups.

## Solutions

**Solution 1 {#sol:quadratic-fixed-fields}.** The polynomial $x^2-11$ is
irreducible over $\mathbb{Q}$ and splits in $L$, so $L/\mathbb{Q}$ is normal.
Characteristic $0$ gives separability. Thus the extension is finite Galois.
The automorphisms send $\sqrt{11}$ to $\pm\sqrt{11}$, so
$G=\{1,\tau\}$ with $\tau(\sqrt{11})=-\sqrt{11}$. The subgroup $\{1\}$ fixes
$L$, and $G$ fixes $\mathbb{Q}$.

**Solution 2 {#sol:biquadratic-fixed-fields}.** The automorphism $a$ changes
the sign of $\sqrt{2}$ and fixes $\sqrt{5}$, so
$L^{\langle a\rangle}=\mathbb{Q}(\sqrt{5})$. Similarly
$L^{\langle b\rangle}=\mathbb{Q}(\sqrt{2})$. The product $ab$ changes both
signs, so it fixes $\sqrt{10}=\sqrt{2}\sqrt{5}$ and no larger quadratic
generator; hence $L^{\langle ab\rangle}=\mathbb{Q}(\sqrt{10})$.

**Solution 3 {#sol:fixed-field-proof}.** If $x,y\in L^H$, every
$\sigma\in H$ fixes $x+y$, $xy$, $-x$, and $x^{-1}$ when $x\neq0$, because
$\sigma$ is a field automorphism. Thus $L^H$ is a subfield of $L$. If
$H_1\subseteq H_2$ and $x\in L^{H_2}$, then every element of $H_1$ also fixes
$x$, so $x\in L^{H_1}$. Therefore $L^{H_2}\subseteq L^{H_1}$.

**Solution 4 {#sol:non-galois-degree-error}.** The field
$\mathbb{Q}(\sqrt[3]{2})$ contains the real root of $x^3-2$ but not the two
nonreal roots, so the extension is not normal. A $\mathbb{Q}$-automorphism
must send $\sqrt[3]{2}$ to another root of $x^3-2$ inside the same field; only
$\sqrt[3]{2}$ is available. Thus the automorphism group is trivial. The
equality $|\operatorname{Gal}(L/K)|=[L:K]$ was used without the finite Galois
hypothesis.

**Solution 5 {#sol:cyclotomic-five-correspondence}.** The group
$(\mathbb{Z}/5\mathbb{Z})^\times$ is cyclic of order $4$. If
$\sigma(\zeta_5)=\zeta_5^2$, then $\sigma$ generates the Galois group and
$\sigma^2$ is complex conjugation, $\zeta_5\mapsto\zeta_5^{-1}$. The unique
subgroup of order $2$ is $H=\langle\sigma^2\rangle$. Its fixed field has
degree $[G:H]=2$ over $\mathbb{Q}$ and is
$\mathbb{Q}(\zeta_5+\zeta_5^{-1})=\mathbb{Q}(\sqrt{5})$, the real quadratic
subfield.

**Solution 6 {#sol:biquadratic-normal-subgroups}.** The Galois group is
$C_2\times C_2$, which is abelian. Hence every subgroup is normal. Therefore
all intermediate fields
$\mathbb{Q}$, $\mathbb{Q}(\sqrt{2})$, $\mathbb{Q}(\sqrt{3})$,
$\mathbb{Q}(\sqrt{6})$, and $\mathbb{Q}(\sqrt{2},\sqrt{3})$ are Galois over
$\mathbb{Q}$. For each quadratic field, the corresponding subgroup has order
$2$, and the quotient is $C_2$. For $L$ the subgroup is trivial and the
quotient is $C_2\times C_2$; for $\mathbb{Q}$ the subgroup is all of $G$ and
the quotient is trivial.

## Replies

To the first objection: the subgroup lattice alone is not enough. Each
subgroup must be translated into a fixed field, and the translation reverses
inclusions. To the second: degree alone does not count automorphisms. The
degree count becomes an automorphism count only for finite Galois extensions.
