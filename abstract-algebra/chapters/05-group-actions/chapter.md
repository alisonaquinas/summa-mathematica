---
title: Group Actions
status: tested
sources:
  - abstract-algebra-repo-derived
  - dummit-foote-abstract-algebra section 4.1
  - dummit-foote-abstract-algebra section 4.3
  - dummit-foote-abstract-algebra section 4.5
  - judson-aata Ch. 14
  - judson-aata Ch. 15
kg_deps:
  def:group-action:
    - 01-groups#def:abstract-algebra-groups
  def:orbit:
    - def:group-action
  def:stabilizer:
    - def:group-action
    - 02-subgroups#def:abstract-algebra-subgroups
  def:fixed-point-set:
    - def:group-action
  def:centralizer-conjugacy-class:
    - def:group-action
  def:abstract-algebra-group-actions:
    - def:group-action
    - def:orbit
    - def:stabilizer
  thm:orbits-partition:
    - def:orbit
  thm:orbit-stabilizer-theorem:
    - def:orbit
    - def:stabilizer
    - 02-subgroups#thm:lagrange-theorem
  thm:conjugation-centralizer-class:
    - def:centralizer-conjugacy-class
    - thm:orbit-stabilizer-theorem
  thm:class-equation:
    - thm:conjugation-centralizer-class
  thm:burnside-lemma:
    - def:fixed-point-set
    - thm:orbit-stabilizer-theorem
  def:sylow-subgroup:
    - thm:conjugation-centralizer-class
  thm:p-group-fixed-point-congruence:
    - thm:orbits-partition
  thm:sylow-existence-by-subset-action:
    - def:sylow-subgroup
    - thm:p-group-fixed-point-congruence
  thm:sylow-theorems:
    - thm:conjugation-centralizer-class
    - thm:p-group-fixed-point-congruence
    - thm:sylow-existence-by-subset-action
  thm:abstract-algebra-group-actions-test:
    - thm:orbit-stabilizer-theorem
    - thm:conjugation-centralizer-class
    - thm:burnside-lemma
exports:
  - def:abstract-algebra-group-actions
  - def:group-action
  - def:orbit
  - def:stabilizer
  - def:fixed-point-set
  - def:centralizer-conjugacy-class
  - thm:orbits-partition
  - thm:orbit-stabilizer-theorem
  - thm:conjugation-centralizer-class
  - thm:class-equation
  - thm:burnside-lemma
  - def:sylow-subgroup
  - thm:p-group-fixed-point-congruence
  - thm:sylow-existence-by-subset-action
  - thm:sylow-theorems
  - thm:abstract-algebra-group-actions-test
  - ex:d4-vertex-action
  - ex:s3-conjugation-centralizer
  - ex:burnside-square-colorings
  - ex:sylow-conjugacy-coset-action
  - ex:sylow-order-twenty-one
  - ex:sylow-proof-route-order-forty-five
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Whether a group action is only a vocabulary for symmetry, or a method for
counting, comparing, and constraining finite groups.

## Learning Targets

- Define a left group action and translate it into a homomorphism
  $G\to \operatorname{Sym}(X)$.
- Compute orbits and stabilizers in actions on sets, vertices, and conjugacy
  classes.
- Prove orbit-stabilizer and use it to compute class sizes.
- Use conjugation to connect centralizers, conjugacy classes, normal subgroups,
  and the class equation.
- Apply Burnside's lemma to a finite coloring problem.
- Use the Sylow theorems through their action proof route: existence,
  conjugacy, counting congruence, and the normality test.

## Prerequisites

This chapter uses groups from [[01-groups#def:abstract-algebra-groups|Groups]],
subgroups and Lagrange theorem from
[[02-subgroups#thm:lagrange-theorem|Subgroups]], and normality from
[[04-quotient-groups#def:normal-subgroup|Quotient Groups]]. Groups are written
multiplicatively unless an example says otherwise.

## Objections

One objection says that actions add notation but not substance: if a group is
already known, the action seems to be decoration. Another objection says that
Burnside's lemma and Sylow constraints are advanced counting tricks and should
not appear in the first group-actions chapter.

## On The Contrary

The same symmetry can be studied by watching what it moves. Orbits measure the
places an element may be sent, stabilizers measure the symmetries that leave it
fixed, and orbit-stabilizer turns this into a divisibility statement
[cite: dummit-foote-abstract-algebra section 4.1] [cite: judson-aata Ch. 14].

## I Answer That

A group action is a representation of group elements as permutations of a set.
It converts internal algebra into visible motion. The essential questions are:
what is being moved, what remains fixed, and how many ways can the same result
be reached?

> [!def] Group action {#def:group-action}
> Let $G$ be a group and $X$ a set. A **left action** of $G$ on $X$ is a map
> $G\times X\to X$, written $(g,x)\mapsto g\cdot x$, such that
> $$
> e\cdot x=x,\qquad (gh)\cdot x=g\cdot(h\cdot x)
> $$
> for all $g,h\in G$ and $x\in X$. Equivalently, an action is a homomorphism
> $G\to \operatorname{Sym}(X)$, where $g$ is sent to the permutation
> $x\mapsto g\cdot x$ [cite: dummit-foote-abstract-algebra section 4.1]
> [cite: judson-aata Ch. 14].

The two axioms prevent false motion. The identity element must do nothing, and
the product $gh$ must act in the same way as first applying $h$ and then
applying $g$. When either rule fails, there may be functions $X\to X$, but
there is no group action.

> [!def] Orbits {#def:orbit}
> For an action of $G$ on $X$ and $x\in X$, the **orbit** of $x$ is
> $$
> G\cdot x=\{g\cdot x:g\in G\}.
> $$
> It is the set of all positions reachable from $x$ by elements of $G$
> [cite: judson-aata Ch. 14.1].

> [!def] Stabilizers {#def:stabilizer}
> For an action of $G$ on $X$ and $x\in X$, the **stabilizer** of $x$ is
> $$
> G_x=\operatorname{Stab}_G(x)=\{g\in G:g\cdot x=x\}.
> $$
> It is a subgroup of $G$: the identity fixes $x$, products of elements fixing
> $x$ still fix $x$, and inverses of elements fixing $x$ also fix $x$
> [cite: dummit-foote-abstract-algebra section 4.1]
> [cite: judson-aata Ch. 14.2].

> [!def] Fixed point set {#def:fixed-point-set}
> For $g\in G$, the **fixed point set** of $g$ is
> $$
> \operatorname{Fix}(g)=\{x\in X:g\cdot x=x\}.
> $$
> Stabilizers fix one point and vary the group element; fixed point sets fix
> one group element and vary the point. Burnside's lemma counts with the
> second viewpoint [cite: judson-aata Ch. 14.4].

> [!def] Group actions chapter anchor {#def:abstract-algebra-group-actions}
> In this chapter, **group actions** means the finite-group toolkit built from
> actions, orbits, stabilizers, conjugation, class equations, Burnside counting,
> and the Sylow-counting entry point.

## Orbits And Stabilizers

> [!thm] Orbits partition the acted-on set {#thm:orbits-partition}
> If $G$ acts on $X$, then the orbits form a partition of $X$.
>
> [!proof]
> Define $x\sim y$ when $y=g\cdot x$ for some $g\in G$. Reflexivity follows
> from $x=e\cdot x$. Symmetry follows because if $y=g\cdot x$, then
> $x=g^{-1}\cdot y$. Transitivity follows because if $y=g\cdot x$ and
> $z=h\cdot y$, then $z=(hg)\cdot x$. Thus $\sim$ is an equivalence relation,
> and its equivalence classes are exactly the orbits.

> [!thm] Orbit-stabilizer theorem {#thm:orbit-stabilizer-theorem}
> Let a finite group $G$ act on $X$. For every $x\in X$,
> $$
> |G|=|G\cdot x|\,|\operatorname{Stab}_G(x)|.
> $$
> Equivalently, the orbit of $x$ is in bijection with the left cosets
> $G/\operatorname{Stab}_G(x)$.
>
> [!proof]
> Let $H=\operatorname{Stab}_G(x)$. Define
> $\Phi:G/H\to G\cdot x$ by $\Phi(gH)=g\cdot x$.
>
> This is well-defined. If $gH=hH$, then $h^{-1}g\in H$, so
> $(h^{-1}g)\cdot x=x$. Applying $h$ gives $g\cdot x=h\cdot x$.
>
> The map is surjective by the definition of the orbit. It is injective because
> if $g\cdot x=h\cdot x$, then $h^{-1}g\cdot x=x$, so $h^{-1}g\in H$, hence
> $gH=hH$.
>
> Therefore $G/H$ and $G\cdot x$ have the same size. Since
> $|G/H|=|G|/|H|$ by Lagrange theorem, the formula follows.

> [!example] Vertices of a square {#ex:d4-vertex-action}
> **Problem.** Let $D_4$ act on the four vertices of a square. Find the orbit
> and stabilizer of vertex $1$.
> **Setup.** Label the vertices $1,2,3,4$ around the square. The dihedral group
> $D_4$ has $8$ elements: four rotations and four reflections.
> **Steps.**
> 1. Rotations send vertex $1$ to each of the four vertices.
> 2. Hence the orbit of $1$ is $\{1,2,3,4\}$.
> 3. The elements fixing vertex $1$ are the identity and the reflection across the diagonal through vertices $1$ and $3$.
> **Answer.** $|D_4\cdot 1|=4$ and
> $|\operatorname{Stab}_{D_4}(1)|=2$.
> **Check.** Orbit-stabilizer gives $4\cdot 2=8=|D_4|$.

## Conjugation And The Class Equation

Groups act on themselves in several ways. The most important internal action
is conjugation:
$$
g\cdot x=gxg^{-1}.
$$
It records which elements are the same after a change of coordinates inside the
group.

> [!def] Centralizers and conjugacy classes {#def:centralizer-conjugacy-class}
> For $x\in G$, the **centralizer** of $x$ is
> $$
> C_G(x)=\{g\in G:gx=xg\}.
> $$
> The **conjugacy class** of $x$ is
> $$
> \operatorname{Cl}_G(x)=\{gxg^{-1}:g\in G\}.
> $$
> A subset closed under conjugation is a union of conjugacy classes. In
> particular, a normal subgroup is a union of conjugacy classes
> [cite: dummit-foote-abstract-algebra section 4.1].

> [!thm] Conjugation turns stabilizers into centralizers {#thm:conjugation-centralizer-class}
> Under the conjugation action of $G$ on itself, the orbit of $x$ is
> $\operatorname{Cl}_G(x)$ and the stabilizer of $x$ is $C_G(x)$. Therefore,
> for finite $G$,
> $$
> |\operatorname{Cl}_G(x)|=[G:C_G(x)].
> $$
>
> [!proof]
> The orbit of $x$ under conjugation is exactly
> $\{gxg^{-1}:g\in G\}$, which is the conjugacy class. The stabilizer consists
> of all $g$ such that $gxg^{-1}=x$. This condition is equivalent to
> $gx=xg$, so the stabilizer is $C_G(x)$. Orbit-stabilizer now gives
> $|\operatorname{Cl}_G(x)|=|G|/|C_G(x)|=[G:C_G(x)]$.

> [!example] A transposition in $S_3$ {#ex:s3-conjugation-centralizer}
> **Problem.** Compute the conjugacy class and centralizer of $(12)$ in $S_3$.
> **Setup.** Conjugating a permutation relabels the symbols it moves.
> **Steps.**
> 1. The conjugates of $(12)$ are the three transpositions $(12),(13),(23)$.
> 2. The elements commuting with $(12)$ are $e$ and $(12)$.
> 3. Thus $|\operatorname{Cl}_{S_3}((12))|=3$ and $|C_{S_3}((12))|=2$.
> **Answer.** $\operatorname{Cl}_{S_3}((12))=\{(12),(13),(23)\}$ and
> $C_{S_3}((12))=\{e,(12)\}$.
> **Check.** $3\cdot 2=6=|S_3|$, matching orbit-stabilizer.

> [!thm] Class equation {#thm:class-equation}
> Let $G$ be finite and let $Z(G)$ be its center. If
> $x_1,\ldots,x_r$ are representatives for the noncentral conjugacy classes,
> then
> $$
> |G|=|Z(G)|+\sum_{i=1}^r [G:C_G(x_i)].
> $$
>
> [!proof]
> The conjugacy classes partition $G$. An element has a one-element conjugacy
> class exactly when it commutes with every element of $G$, that is, when it
> lies in $Z(G)$. Every other conjugacy class has size
> $[G:C_G(x_i)]$ by the conjugation-centralizer theorem. Adding the sizes of
> all classes gives the formula.

For $S_3$, the class equation is
$$
6=1+3+2,
$$
coming from $\{e\}$, the three transpositions, and the two $3$-cycles. This
small example explains why class equations are structural, not merely
enumerative: centralizers control class sizes.

## Burnside Counting

Orbit-stabilizer counts the size of one orbit. Burnside's lemma counts how
many orbits an action has. It is useful when the objects are colorings,
arrangements, or configurations considered the same up to symmetry.

> [!thm] Burnside's lemma {#thm:burnside-lemma}
> Let a finite group $G$ act on a finite set $X$. The number of orbits is
> $$
> \frac{1}{|G|}\sum_{g\in G}|\operatorname{Fix}(g)|.
> $$
> This result is also called the Cauchy-Frobenius lemma
> [cite: dummit-foote-abstract-algebra section 4.3]
> [cite: judson-aata Ch. 14.4].
>
> [!proof]
> Count the pairs $(g,x)\in G\times X$ such that $g\cdot x=x$. Counting first
> by $g$ gives $\sum_{g\in G}|\operatorname{Fix}(g)|$. Counting first by $x$
> gives $\sum_{x\in X}|\operatorname{Stab}_G(x)|$.
>
> Now split $X$ into orbits. If $O=G\cdot x$, then every point of $O$ has a
> stabilizer of size $|G|/|O|$ by orbit-stabilizer. Therefore the total
> stabilizer contribution from that orbit is
> $|O|\cdot |G|/|O|=|G|$. Each orbit contributes exactly $|G|$ to the pair
> count, so dividing by $|G|$ gives the number of orbits.

> [!example] Two-colorings of a square {#ex:burnside-square-colorings}
> **Problem.** Count the colorings of the four vertices of a square with two
> colors, up to all symmetries of the square.
> **Setup.** Let $D_4$ act on the $2^4=16$ vertex colorings.
> **Steps.**
> 1. The identity fixes all $16$ colorings.
> 2. Rotations by $90^\circ$ and $270^\circ$ each fix $2$ colorings; rotation by $180^\circ$ fixes $4$.
> 3. The two diagonal reflections fix $8$ colorings each; the two midline reflections fix $4$ colorings each.
> **Answer.** Burnside's average is
> $$
> \frac{16+2+2+4+8+8+4+4}{8}=6.
> $$
> There are $6$ colorings up to dihedral symmetry.
> **Check.** The answer is an integer because it counts orbits, not fixed
> colorings of a single symmetry.

## Sylow Theorems From Actions

Sylow theory belongs here because every part of it is an action statement. The
existence theorem uses a $p$-group action on a finite set whose size is not
divisible by $p$. The conjugacy theorem uses one Sylow subgroup acting on
cosets of another. The congruence theorem uses conjugation on the set of Sylow
subgroups.

> [!def] Sylow subgroup {#def:sylow-subgroup}
> Let $|G|=p^a m$ with $p$ prime and $\gcd(p,m)=1$. A **Sylow
> $p$-subgroup** of $G$ is a subgroup of order $p^a$.

The phrase "largest $p$-subgroup" means largest possible order, not largest by
inclusion alone. If $|G|=72=2^3\cdot3^2$, then Sylow $2$-subgroups have order
$8$ and Sylow $3$-subgroups have order $9$.

> [!thm] Fixed-point congruence for p-group actions {#thm:p-group-fixed-point-congruence}
> Let $P$ be a finite $p$-group acting on a finite set $X$. If
> $X^P=\{x\in X:g\cdot x=x\text{ for every }g\in P\}$ is the set of points
> fixed by all of $P$, then
> $$
> |X|\equiv |X^P|\pmod p.
> $$
>
> [!proof]
> Split $X$ into $P$-orbits. An orbit has size
> $[P:\operatorname{Stab}_P(x)]$, so its size is a power of $p$. The orbits
> of size $1$ are exactly the points fixed by all of $P$. Every other orbit
> has size divisible by $p$. Adding orbit sizes gives
> $|X|=|X^P|+p(\text{integer})$, which is the congruence.

This small lemma is the engine behind Sylow. It says a $p$-group cannot act on
a set of size prime to $p$ without fixing something.

> [!thm] Sylow existence by subset action {#thm:sylow-existence-by-subset-action}
> If $|G|=p^a m$ with $\gcd(p,m)=1$, then $G$ contains a subgroup of order
> $p^a$.
>
> [!proof]
> Let $X$ be the set of all subsets of $G$ having $p^a$ elements. The group
> $G$ acts on $X$ by left multiplication: $g\cdot S=gS=\{gs:s\in S\}$.
>
> The number of such subsets is $\binom{p^a m}{p^a}$, which is not divisible
> by $p$. Equivalently, in the base-$p$ expansion, choosing $p^a$ objects from
> $p^a m$ creates no carry in the lowest $a$ digits, so Kummer's divisibility
> criterion gives $p\nmid\binom{p^a m}{p^a}$. This is the only counting fact
> imported into the proof.
>
> Since $|X|$ is not divisible by $p$, not every $G$-orbit on $X$ can have
> size divisible by $p$. Choose an orbit whose size is prime to $p$, and let
> $S\in X$ lie in that orbit. By orbit-stabilizer,
> $$
> |G\cdot S|=[G:\operatorname{Stab}_G(S)].
> $$
> The index is prime to $p$, so the stabilizer contains the full $p^a$ part
> of $|G|$; hence $p^a\mid |\operatorname{Stab}_G(S)|$.
>
> On the other hand, if $h\in\operatorname{Stab}_G(S)$, then $hS=S$. Fix
> $s_0\in S$. The map $h\mapsto hs_0$ injects
> $\operatorname{Stab}_G(S)$ into $S$, because $h_1s_0=h_2s_0$ implies
> $h_1=h_2$. Therefore $|\operatorname{Stab}_G(S)|\le |S|=p^a$.
>
> Combining the divisibility lower bound with the size upper bound gives
> $|\operatorname{Stab}_G(S)|=p^a$. This stabilizer is the required Sylow
> $p$-subgroup.

> [!thm] Sylow theorems {#thm:sylow-theorems}
> Let $|G|=p^a m$ with $p$ prime and $\gcd(p,m)=1$. Then:
>
> 1. at least one Sylow $p$-subgroup exists;
> 2. all Sylow $p$-subgroups are conjugate;
> 3. the number $n_p$ of Sylow $p$-subgroups satisfies
> $n_p\mid m$ and $n_p\equiv 1\pmod p$.
>
> In particular, if $n_p=1$, then the unique Sylow $p$-subgroup is normal
> [cite: dummit-foote-abstract-algebra section 4.5]
> [cite: judson-aata Ch. 15].
>
> [!proof]
> Existence is the subset-action theorem just proved. For conjugacy, let
> $P$ be Sylow and let $Q$ be any $p$-subgroup of $G$. Make $Q$ act on the
> left cosets $G/P$ by left multiplication. Since $|G/P|=m$ is not divisible
> by $p$, the fixed-point congruence gives at least one fixed coset $gP$.
> Fixed means $qgP=gP$ for every $q\in Q$. Multiplying by $g^{-1}$ on the
> left gives $g^{-1}qg\in P$ for every $q\in Q$, so
> $g^{-1}Qg\subseteq P$. If $Q$ is also Sylow, then $Q$ and $P$ have the
> same order $p^a$, so containment becomes equality: $g^{-1}Qg=P$.
>
> For counting, $G$ acts by conjugation on the set $\mathcal S_p$ of Sylow
> $p$-subgroups. Conjugacy makes this action transitive, so
> $n_p=|\mathcal S_p|=[G:N_G(P)]$, which divides $[G:P]=m$. Restrict the same
> action to $P$. The fixed-point congruence gives
> $n_p\equiv |\mathcal S_p^P|\pmod p$, and the normalizer argument gives
> $\mathcal S_p^P=\{P\}$. Hence $n_p\equiv1\pmod p$.

> [!example] Order $21$ constraint {#ex:sylow-order-twenty-one}
> **Problem.** Let $|G|=21$. What does Sylow theory force about subgroups of
> order $7$?
> **Setup.** Here $21=3\cdot 7$, so for $p=7$ we have $a=1$ and $m=3$.
> **Steps.**
> 1. Sylow gives $n_7\mid 3$.
> 2. Sylow also gives $n_7\equiv 1\pmod 7$.
> 3. The only divisor of $3$ congruent to $1$ modulo $7$ is $1$.
> **Answer.** $G$ has a unique subgroup of order $7$, and it is normal.
> **Check.** The conclusion uses both constraints. Divisibility alone would
> allow $n_7=3$, but the congruence excludes it.

> [!example] Order $45$ with two normal Sylow subgroups {#ex:sylow-proof-route-order-forty-five}
> **Problem.** Let $|G|=45$. What do the Sylow theorems force?
> **Setup.** Since $45=3^2\cdot5$, Sylow $3$-subgroups have order $9$ and
> Sylow $5$-subgroups have order $5$.
> **Steps.**
> 1. For $p=5$, $n_5\mid9$ and $n_5\equiv1\pmod5$; among $1,3,9$, only $1$ works.
> 2. For $p=3$, $n_3\mid5$ and $n_3\equiv1\pmod3$; among $1,5$, only $1$ works.
> 3. A unique Sylow subgroup is normal because conjugation sends Sylow subgroups to Sylow subgroups.
> **Answer.** $G$ has a normal subgroup of order $9$ and a normal subgroup of
> order $5$.
> **Check.** The normality conclusion comes from uniqueness plus conjugation,
> not from the subgroup orders alone.

> [!example] Sylow conjugacy through a coset action {#ex:sylow-conjugacy-coset-action}
> **Problem.** Let $P$ be a Sylow $p$-subgroup of $G$, and let $Q$ be a
> $p$-subgroup. Show how the action of $Q$ on $G/P$ produces a conjugate of
> $Q$ inside $P$.
> **Setup.** Write $|G|=p^a m$ with $\gcd(p,m)=1$ and $|P|=p^a$. The coset
> set $G/P$ has $m$ elements.
> **Steps.**
> 1. Let $Q$ act on $G/P$ by $q\cdot(gP)=qgP$.
> 2. Because $Q$ is a $p$-group and $m$ is not divisible by $p$, the fixed-point congruence forces a fixed coset $gP$.
> 3. Fixed means $qgP=gP$ for all $q\in Q$, hence $g^{-1}qg\in P$ for all $q\in Q$.
> **Answer.** $g^{-1}Qg\subseteq P$. If $Q$ is also Sylow, then
> $g^{-1}Qg=P$, so $Q$ is conjugate to $P$.
> **Check.** The proof uses the action of the smaller $p$-subgroup $Q$, not
> an unsupported assumption that all large $p$-subgroups already look alike.

### Simple Groups And Jordan-Holder Endpoint

Sylow theory is also the first practical test for simplicity. A finite group is
**simple** when its only normal subgroups are $\{e\}$ and itself. If a Sylow
count forces $n_p=1$ for a proper Sylow subgroup, the group is not simple.
This is why Sylow appears before composition series and the Jordan-Holder
theorem: composition factors are simple groups, and Sylow counting is often the
quickest way to find unavoidable normal subgroups in small finite groups.

> [!thm] Group action test {#thm:abstract-algebra-group-actions-test}
> A group-action solution is complete when it names the acting group and acted
> set, verifies the action rule if the action is new, computes the orbit and
> stabilizer appropriate to the question, invokes orbit-stabilizer only for a
> finite orbit/counting step, and uses Burnside or Sylow constraints only after
> their finiteness and divisibility hypotheses are stated.

### Working Method

1. Name $G$, $X$, and the formula for $g\cdot x$.
2. Check $e\cdot x=x$ and $(gh)\cdot x=g\cdot(h\cdot x)$ if the action is not
   standard.
3. Compute orbits by asking where a point can move.
4. Compute stabilizers by asking which group elements fix the point.
5. For conjugation, translate stabilizers into centralizers and orbits into
   conjugacy classes.
6. For Burnside, list group elements by fixed-point behavior, then average.
7. For Sylow questions, factor $|G|=p^a m$ and use existence, conjugacy,
   $n_p\mid m$, and $n_p\equiv 1\pmod p$.

## Common Failure Mode

The most common failure is swapping orbit and stabilizer. An orbit lives in the
acted-on set $X$; a stabilizer lives inside the group $G$. Their sizes multiply
to $|G|$ in the finite case, but they are not the same kind of object.

## Exercises

**Exercise 1 {#exr:d4-vertex-orbit-stabilizer}.** Let $D_4$ act on the vertices
$\{1,2,3,4\}$ of a square. Compute the orbit and stabilizer of vertex $2$ and
verify orbit-stabilizer.

**Exercise 2 {#exr:action-kernel-concept}.** For an action of $G$ on $X$, define
the kernel
$$
K=\{g\in G:g\cdot x=x\text{ for every }x\in X\}.
$$
Explain why $K$ is a normal subgroup of $G$, and explain what it means for the
action to be faithful.

**Exercise 3 {#exr:orbit-stabilizer-proof}.** Prove orbit-stabilizer by
constructing a bijection from cosets of $\operatorname{Stab}_G(x)$ to the orbit
$G\cdot x$.

**Exercise 4 {#exr:s3-three-cycle-conjugation}.** In the conjugation action of
$S_3$ on itself, compute the conjugacy class and centralizer of $(123)$.

**Exercise 5 {#exr:s3-class-equation}.** Use the conjugacy classes of $S_3$ to
write its class equation and identify its center.

**Exercise 6 {#exr:burnside-square-edge-colorings}.** Count the colorings of
the four edges of a square with two colors, up to the full dihedral group
$D_4$.

**Exercise 7 {#exr:sylow-order-twenty-one}.** Let $|G|=21$. State all possible
values of $n_7$ and $n_3$ permitted by the Sylow divisibility and congruence
conditions.

**Exercise 8 {#exr:sylow-order-forty-five}.** Let $|G|=45$. Determine
$n_3$ and $n_5$, and state the normality consequences.

**Exercise 9 {#exr:simple-order-thirty}.** Prove that no group of order $30$
is simple by using Sylow counts and element counting.

**Exercise 10 {#exr:orbit-stabilizer-error}.** A student says: "In the action of
$D_4$ on square vertices, the orbit of a vertex has $4$ elements, so the
stabilizer also has $4$ elements." Diagnose the error.

**Exercise 11 {#exr:p-group-fixed-point-congruence}.** Prove the fixed-point
congruence for a $p$-group action by decomposing the acted-on set into
orbits.

**Exercise 12 {#exr:sylow-existence-subset-action}.** In the subset-action
proof of Sylow existence, explain why
$|\operatorname{Stab}_G(S)|\le |S|$ for a subset $S\subseteq G$.

**Exercise 13 {#exr:sylow-conjugacy-coset-action}.** Let $P$ be Sylow and
$Q$ a $p$-subgroup. Reproduce the coset-action proof that some conjugate of
$Q$ lies in $P$.

## Complete Solutions

**Solution 1 {#sol:d4-vertex-orbit-stabilizer}.** The orbit of vertex $2$ is
all four vertices, since rotations move $2$ to every vertex. The stabilizer has
two elements: the identity and the reflection across the diagonal through
vertices $2$ and $4$. Thus
$|D_4\cdot 2|=4$, $|\operatorname{Stab}_{D_4}(2)|=2$, and
$4\cdot 2=8=|D_4|$.

**Solution 2 {#sol:action-kernel-concept}.** The kernel is the kernel of the
homomorphism $G\to\operatorname{Sym}(X)$ induced by the action, so it is normal.
Directly, if $k$ fixes every $x$ and $g\in G$, then
$(gkg^{-1})\cdot x=g\cdot(k\cdot(g^{-1}\cdot x))=g\cdot(g^{-1}\cdot x)=x$.
Thus $gkg^{-1}\in K$. The action is faithful when $K=\{e\}$, meaning no
nonidentity element acts as the identity permutation on $X$.

**Solution 3 {#sol:orbit-stabilizer-proof}.** Let
$H=\operatorname{Stab}_G(x)$. Define $\Phi:G/H\to G\cdot x$ by
$\Phi(gH)=g\cdot x$. If $gH=hH$, then $h^{-1}g\in H$, so
$g\cdot x=h\cdot x$; hence the map is well-defined. It is surjective by the
definition of orbit. If $g\cdot x=h\cdot x$, then $h^{-1}g\in H$, so $gH=hH$;
hence it is injective. Therefore $|G\cdot x|=[G:H]$, giving
$|G|=|G\cdot x||H|$ when $G$ is finite.

**Solution 4 {#sol:s3-three-cycle-conjugation}.** The conjugates of $(123)$ are
the two $3$-cycles $(123)$ and $(132)$. Its centralizer is
$\langle(123)\rangle=\{e,(123),(132)\}$, since the powers of $(123)$ commute
with it and the centralizer size must be $6/2=3$. Thus the class has size $2$
and the centralizer has size $3$.

**Solution 5 {#sol:s3-class-equation}.** The conjugacy classes are
$\{e\}$, $\{(12),(13),(23)\}$, and $\{(123),(132)\}$. Thus
$$
|S_3|=1+3+2.
$$
Only $e$ has a one-element conjugacy class, so $Z(S_3)=\{e\}$.

**Solution 6 {#sol:burnside-square-edge-colorings}.** The action on four edges
has the same cycle types as the action on four vertices. The fixed-coloring
counts are $16$ for the identity, $2$ for each $90^\circ$ rotation, $4$ for
the $180^\circ$ rotation, $8$ for each reflection across midpoints of opposite
edges, and $4$ for each reflection across opposite vertices. The average is
$$
\frac{16+2+2+4+8+8+4+4}{8}=6.
$$
So there are $6$ edge colorings up to dihedral symmetry.

**Solution 7 {#sol:sylow-order-twenty-one}.** For $p=7$, $n_7\mid 3$ and
$n_7\equiv 1\pmod 7$, so $n_7=1$. For $p=3$, $n_3\mid 7$ and
$n_3\equiv 1\pmod 3$, so $n_3\in\{1,7\}$. Thus the subgroup of order $7$ is
forced to be normal, while the Sylow $3$-subgroups are not forced to be unique
by these constraints alone.

**Solution 8 {#sol:sylow-order-forty-five}.** For $p=5$, $n_5\mid9$ and
$n_5\equiv1\pmod5$, so $n_5=1$. For $p=3$, $n_3\mid5$ and
$n_3\equiv1\pmod3$, so $n_3=1$. Therefore both the Sylow $5$-subgroup and
the Sylow $3$-subgroup are normal.

**Solution 9 {#sol:simple-order-thirty}.** Let $|G|=30=2\cdot3\cdot5$. For
$p=5$, $n_5\mid6$ and $n_5\equiv1\pmod5$, so $n_5=1$ or $6$. If $n_5=1$,
there is a proper nontrivial normal subgroup. If $n_5=6$, then the six Sylow
$5$-subgroups are distinct and contribute $6\cdot4=24$ nonidentity elements
of order $5$. For $p=3$, $n_3\mid10$ and $n_3\equiv1\pmod3$, so
$n_3=1$ or $10$. If $n_3=10$, the ten Sylow $3$-subgroups contribute
$10\cdot2=20$ nonidentity elements of order $3$, disjoint from the order-$5$
elements, impossible because $24+20>29$. Thus $n_3=1$, giving a proper
normal Sylow $3$-subgroup. In every case $G$ is not simple.

**Solution 10 {#sol:orbit-stabilizer-error}.** The student confused the orbit
with the stabilizer. The orbit is a subset of the vertex set and has size $4$.
The stabilizer is a subgroup of $D_4$. Orbit-stabilizer gives
$4\cdot |\operatorname{Stab}_{D_4}(v)|=8$, so the stabilizer has size $2$, not
$4$.

**Solution 11 {#sol:p-group-fixed-point-congruence}.** Every orbit under a
$p$-group has size $[P:\operatorname{Stab}_P(x)]$, a power of $p$. The
one-point orbits are exactly the points fixed by all of $P$. All other orbits
have size divisible by $p$. Summing orbit sizes gives
$|X|\equiv |X^P|\pmod p$.

**Solution 12 {#sol:sylow-existence-subset-action}.** If $h$ stabilizes $S$,
then $hS=S$. Choose $s_0\in S$. The map
$h\mapsto hs_0$ from $\operatorname{Stab}_G(S)$ to $S$ is injective, because
$h_1s_0=h_2s_0$ implies $h_1=h_2$ after right-multiplying by $s_0^{-1}$.
Thus the stabilizer has at most $|S|$ elements.

**Solution 13 {#sol:sylow-conjugacy-coset-action}.** Let $Q$ act on $G/P$ by
left multiplication. Since $|G/P|$ is prime to $p$, the fixed-point
congruence gives a coset $gP$ fixed by all of $Q$. Then $qgP=gP$ for every
$q\in Q$, so $g^{-1}qg\in P$ for every $q$. Hence $g^{-1}Qg\subseteq P$.
If $Q$ has the same order as $P$, the containment is equality.

## Replies

To the first objection: actions are not decoration. They expose the way a group
permutes a set, and orbit-stabilizer turns that motion into exact divisibility
and counting information.

To the second objection: Burnside's lemma and Sylow counting are introduced
only at their natural entry point. Burnside uses fixed points of a finite
action; Sylow counting uses conjugation on subgroups and requires the precise
constraints $n_p\mid m$ and $n_p\equiv 1\pmod p$.
