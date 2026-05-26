---
title: Counting And Cardinality
status: tested
sources:
  - proof-and-sets-repo-derived ch.10
kg_deps:
  def:counting-and-cardinality:
    - def:function
  def:bijection:
    - def:counting-and-cardinality
  def:injection:
    - def:function
  def:surjection:
    - def:function
  def:countable-set:
    - def:bijection
  def:addition-principle:
    - def:counting-and-cardinality
  def:multiplication-principle:
    - def:counting-and-cardinality
  def:pigeonhole-principle:
    - def:counting-and-cardinality
  def:cantor-theorem:
    - def:counting-and-cardinality
  thm:counting-and-cardinality-test:
    - def:bijection
    - def:injection
    - def:surjection
    - def:countable-set
exports:
  - def:counting-and-cardinality
  - def:bijection
  - def:injection
  - def:surjection
  - def:countable-set
  - def:addition-principle
  - def:multiplication-principle
  - def:pigeonhole-principle
  - def:cantor-theorem
  - thm:counting-and-cardinality-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can two sets be the same size when their elements look different?

## Objections

One objection says that cardinality is just counting one by one. Another says
that an infinite proper subset must always be smaller than the whole set. A
third says that a diagonal argument is only a clever example, not a proof
against every possible list.

## On The Contrary

Cardinality comparisons are proved by maps: bijections show equal size,
injections show no larger than, and diagonal arguments show that no list can
capture a set.

## Main Answer

> [!def] Counting and cardinality {#def:counting-and-cardinality}
> Cardinality is the size of a set as measured by the existence of maps between
> sets, especially bijections, injections, and surjections.

Finite counting often assigns one number to a set. Cardinality keeps the same
idea but makes the comparison method explicit enough to handle infinite sets.

> [!def] Addition principle {#def:addition-principle}
> If a finite choice is split into disjoint cases, the total number of choices
> is the sum of the numbers of choices in the cases.

Use addition when the task says "one of these cases." The disjointness check
prevents double-counting.

> [!def] Multiplication principle {#def:multiplication-principle}
> If a finite task is performed in stages, and each first-stage choice leaves
> the same number of second-stage choices, the total number is the product.

Use multiplication when the task says "choose this and then choose that." If
the number of later choices depends on earlier choices, count by cases.

Permutations count ordered selections without repetition. Combinations count
unordered selections without repetition. Before using either formula, decide
whether order matters and whether repetition is allowed.

For `n` distinct objects, the number of ordered selections of length `r`
without repetition is `n(n-1)...(n-r+1)`. The number of unordered selections
of size `r` is that ordered count divided by `r!`, because each chosen group
can be ordered in `r!` ways.

> [!def] Pigeonhole principle {#def:pigeonhole-principle}
> If more than `n` objects are placed into `n` boxes, at least one box contains
> two or more objects.

The proof is by contradiction: if every box had at most one object, then there
would be at most `n` objects total.

> [!def] Bijection {#def:bijection}
> A bijection from `A` to `B` is a function that pairs every element of `A`
> with exactly one element of `B` and every element of `B` with exactly one
> element of `A`.

To prove two sets have the same cardinality, define a candidate function, prove
it is well-defined, prove it is one-to-one, and prove it is onto.

> [!def] Injection {#def:injection}
> An injection from `A` to `B` is a function that never sends two different
> elements of `A` to the same element of `B`.

An injection is evidence that `A` is no larger than `B`.

> [!def] Surjection {#def:surjection}
> A surjection from `A` to `B` is a function whose image is all of `B`.

Surjections are useful when each target object can be named by at least one
input object.

> [!def] Countable set {#def:countable-set}
> A set is countable when its elements can be listed by the natural numbers,
> possibly with a finite list or an infinite sequence.

The positive even integers are countable because `n -> 2n` is a bijection from
positive integers to positive even integers. An infinite set can therefore have
the same cardinality as a proper subset.

> [!def] Cantor theorem {#def:cantor-theorem}
> Cantor's theorem says that no set has the same cardinality as its power set:
> for every set `A`, there is no surjection from `A` onto `P(A)`.

The key idea is diagonal. Given any function `f : A -> P(A)`, form
`D={a in A : a notin f(a)}`. If `D=f(d)` for some `d`, then asking whether
`d in D` gives a contradiction. Thus `D` is missed by `f`.

Schroeder-Bernstein is a theorem boundary: injections both ways are enough to
prove equal cardinality only after that theorem is available. Choice-sensitive
cardinality comparisons need extra care in advanced set theory; this chapter
uses explicit maps, listings, and diagonal arguments.

> [!thm] Cardinality proof test {#thm:counting-and-cardinality-test}
> A cardinality proof is complete when it states the comparison goal, chooses
> the correct map or listing strategy, proves the needed function properties,
> and checks that no element is missed or counted twice.
> [!proof]
> A bijection gives exact pairing, so it proves equal cardinality. An injection
> prevents collisions, so it proves the domain has no more elements than the
> codomain. A surjection covers every target element, so it proves the codomain
> is no larger than the domain. For uncountability, a diagonal proof assumes an
> arbitrary list and constructs an element different from every listed entry.

> [!example] Even integers are countable {#ex:even-integers-countable}
> **Problem.** Prove that the positive even integers are countable.
> **Setup.** Build a bijection from positive integers to positive even
> integers.
> **Steps.**
> 1. Define `f(n)=2n`.
> 2. If `f(a)=f(b)`, then `2a=2b`, so `a=b`; the function is injective.
> 3. If `m` is a positive even integer, then `m=2n` for some positive integer
> `n`, so `m=f(n)`; the function is surjective.
> **Answer.** The positive even integers are countable.
> **Check.** The proof supplies the map and both function properties.

> [!example] Diagonal proof template {#ex:diagonal-template}
> **Problem.** Explain why all infinite binary sequences cannot be listed in a
> sequence `s1, s2, s3, ...`.
> **Setup.** Assume a list exists and build a sequence that escapes it.
> **Steps.**
> 1. Look at the nth digit of the nth listed sequence.
> 2. Define a new sequence whose nth digit is the opposite of that digit.
> 3. The new sequence differs from the nth listed sequence in position `n`.
> **Answer.** The new sequence is not anywhere on the list, contradicting that
> the list was complete.
> **Check.** The construction defeats every row, not just the first few rows.

> [!example] Finite counting by cases and stages {#ex:finite-counting-principles}
> **Problem.** A code has one letter from `{A,B}` followed by two digits from
> `{0,1,2}`, with repetition allowed. How many codes are there?
> **Setup.** This is a staged choice: letter, first digit, second digit.
> **Steps.**
> 1. There are `2` choices for the letter.
> 2. There are `3` choices for the first digit.
> 3. There are `3` choices for the second digit.
> **Answer.** There are `2*3*3=18` codes.
> **Check.** Order matters because `A01` and `A10` are different codes.

> [!example] Permutations versus combinations {#ex:permutation-combination-formula}
> **Problem.** From five students, how many ways are there to choose a
> president and secretary? How many ways are there to choose a two-person
> committee?
> **Setup.** The offices are ordered roles; the committee is unordered.
> **Steps.**
> 1. President-secretary choices: choose the president in `5` ways, then the
> secretary in `4` ways, for `5*4=20`.
> 2. Two-person committee choices: the ordered count `5*4` counts each pair
> twice, once in each order.
> 3. Divide by `2!`, giving `(5*4)/2=10`.
> **Answer.** There are `20` president-secretary assignments and `10`
> two-person committees.
> **Check.** The difference is whether swapping the two chosen students makes
> a new outcome.

> [!example] Pigeonhole proof {#ex:pigeonhole-residue}
> **Problem.** Prove that among five integers, two have the same remainder
> after division by `4`.
> **Setup.** The boxes are the four possible remainders.
> **Steps.**
> 1. Every integer has remainder `0`, `1`, `2`, or `3` modulo `4`.
> 2. Five integers are placed into four remainder boxes.
> 3. By the pigeonhole principle, one box contains at least two integers.
> **Answer.** Two of the integers have the same remainder modulo `4`.
> **Check.** The argument counts boxes, not the actual integer sizes.

> [!example] Listing integer pairs {#ex:countable-pairs-listing}
> **Problem.** Explain why positive integer pairs `(a,b)` are countable.
> **Setup.** List pairs by increasing sum `a+b`.
> **Steps.**
> 1. First list `(1,1)`.
> 2. Then list pairs with sum `3`: `(1,2),(2,1)`.
> 3. Then list pairs with sum `4`: `(1,3),(2,2),(3,1)`, and continue.
> **Answer.** Every positive pair appears when its sum is reached, so the pairs
> are countable.
> **Check.** The listing has a finite block for each sum and no pair is skipped.

> [!example] Cantor power-set diagonal {#ex:cantor-power-set}
> **Problem.** Show that no function `f : A -> P(A)` can hit every subset of
> `A`.
> **Setup.** Build the diagonal subset `D={a in A : a notin f(a)}`.
> **Steps.**
> 1. Suppose `f` were surjective.
> 2. Then `D=f(d)` for some `d in A`.
> 3. If `d in D`, then by definition of `D`, `d notin f(d)=D`.
> 4. If `d notin D`, then by definition of `D`, `d in f(d)=D`.
> **Answer.** Both cases contradict themselves, so `f` is not surjective.
> **Check.** The missed subset depends on the whole attempted function.

## Practice

1. Classify a counting problem by whether order matters and whether repetition
   is allowed.
2. Prove two finite sets have the same size by building a bijection.
3. Prove a countably infinite set is countable by giving a listing or explicit
   bijection.
4. Outline a diagonal argument and identify why the constructed object escapes
   every listed entry.
5. Use addition and multiplication principles in finite counting.
6. Apply the pigeonhole principle with explicitly named boxes.
7. Prove a set is countable by giving a listing.
8. Prove a power set is larger by Cantor's diagonal subset.

## Replies

To the first objection: finite counting is one part of cardinality, but maps
are the proof mechanism. To the second: infinite sets can be equinumerous with
proper subsets. To the third: diagonalization is universal because it builds an
object that differs from the nth listed object at the nth test position.
