---
title: Functions and Relations
status: tested
sources:
  - proof-and-sets-repo-derived ch.3
kg_deps:
  def:function:
    - def:set
  def:domain:
    - def:function
  def:codomain:
    - def:function
  def:image:
    - def:function
  def:preimage:
    - def:function
  def:relation:
    - def:set
  def:composition:
    - def:function
  def:inverse-function:
    - def:function
  def:injective:
    - def:function
  def:surjective:
    - def:function
  thm:function-relation-test:
    - def:function
    - def:relation
exports:
  - def:function
  - def:domain
  - def:codomain
  - def:image
  - def:preimage
  - def:relation
  - def:composition
  - def:inverse-function
  - def:injective
  - def:surjective
  - thm:function-relation-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When does a rule between two sets deserve to be called a function?

## Objections

One objection says that any formula is automatically a function. Another says
that the codomain is irrelevant once the formula is known. A third says that
relations are unnecessary once functions are available.

## On The Contrary

A formula without declared inputs and outputs is incomplete, and many useful
comparisons allow one input to be related to several outputs.

## Main Answer

> [!def] Function {#def:function}
> A function from a set `A` to a set `B` assigns each element of `A` exactly
> one element of `B`.

The phrase "from `A` to `B`" is part of the data. The same formula may define
different functions when the allowed inputs or declared outputs change. The
word "exactly" has two parts: every input must have an output, and no input may
have two different outputs.

> [!def] Domain {#def:domain}
> The domain of a function is the set of inputs on which the function is
> required to be defined.

> [!def] Codomain {#def:codomain}
> The codomain of a function is the declared set in which every output must
> live.

The codomain is not always the same as the set of outputs that actually occur.
For example, a function `f : {1,2,3} -> {0,1,2,3,4}` given by `f(n)=n+1` has
codomain `{0,1,2,3,4}`, but its actual outputs are `{2,3,4}`.

> [!def] Image {#def:image}
> The image of a subset `S` of the domain is the set of all outputs `f(s)` with
> `s in S`.

> [!def] Preimage {#def:preimage}
> The preimage of a subset `T` of the codomain is the set of all inputs whose
> outputs lie in `T`.

Images move from inputs to outputs. Preimages move from output conditions back
to input conditions. Both are sets and should be proved with membership tests.

> [!def] Relation {#def:relation}
> A relation from `A` to `B` is a set of ordered pairs whose first entries lie
> in `A` and whose second entries lie in `B`.

Every function is a relation, but not every relation is a function. A relation
may connect one input to several outputs, or to no output at all.

Because a relation from `A` to `B` is a subset of `A x B`, the Cartesian product
sets the allowed type of each ordered pair. A pair with first coordinate outside
`A` or second coordinate outside `B` is not part of a relation from `A` to `B`.

> [!def] Composition {#def:composition}
> If `f : A -> B` and `g : B -> C`, the composite `g o f : A -> C` sends
> `a` to `g(f(a))`.

Composition is typed. The output of `f` must be a legal input for `g`. The order
`g o f` means "do `f` first, then `g`."

> [!def] Inverse function {#def:inverse-function}
> An inverse function to `f : A -> B` is a function `f^{-1} : B -> A` that
> sends each output back to the unique input that produced it.

An inverse function exists only when every target element is hit and no target
element is hit twice. Those two checks are surjectivity and injectivity.

> [!def] Injective {#def:injective}
> A function is injective when different inputs always have different outputs.

Equivalently, to prove injective, assume `f(a)=f(b)` and prove `a=b`.

> [!def] Surjective {#def:surjective}
> A function `f : A -> B` is surjective when every element of the codomain `B`
> is actually an output of `f`.

To prove surjective, start with an arbitrary `b in B` and find an `a in A` with
`f(a)=b`.

> [!thm] Function relation test {#thm:function-relation-test}
> A relation `R` from `A` to `B` is a function from `A` to `B` exactly when
> each `a in A` appears as the first coordinate of one and only one ordered
> pair in `R`.
> [!proof]
> If `R` is a function, then the definition of function assigns each input
> exactly one output, so each `a in A` appears with one second coordinate.
> Conversely, if each `a in A` appears in exactly one pair `(a,b)` of `R`, then
> the rule "send `a` to that unique `b`" assigns every input exactly one output
> in `B`. Hence `R` is a function.

> [!example] Checking function data {#ex:function-check}
> **Problem.** Let `A = {red, blue, green}` and `B = {1,2,3}`. The relation
> `R = {(red,2),(blue,2),(green,3)}` is given from `A` to `B`. Is `R` a
> function?
> **Setup.** Check every input in `A` for exactly one output in `B`.
> **Steps.**
> 1. `red` appears once, with output `2`.
> 2. `blue` appears once, with output `2`.
> 3. `green` appears once, with output `3`.
> **Answer.** Yes, `R` is a function from `A` to `B`.
> **Check.** Repeated outputs are allowed; repeated outputs for one input are
> not.

> [!example] Image and preimage {#ex:image-preimage}
> **Problem.** Let `f : {1,2,3,4} -> {0,1,2,3,4,5}` be defined by `f(n)=n+1`.
> Find the image of `{1,3}` and the preimage of `{3,5}`.
> **Setup.** For the image, evaluate selected inputs. For the preimage, solve
> the output condition inside the domain.
> **Steps.**
> 1. `f(1)=2` and `f(3)=4`, so the image of `{1,3}` is `{2,4}`.
> 2. `f(n) in {3,5}` means `n+1` is `3` or `5`.
> 3. The domain solutions are `n=2` and `n=4`.
> **Answer.** The image is `{2,4}` and the preimage is `{2,4}`.
> **Check.** The two sets happen to match here, but they answer different
> questions.

> [!example] A relation that is not a function {#ex:not-function-repeated-input}
> **Problem.** Let `A={1,2}` and `B={a,b}`. Is
> `R={(1,a),(1,b),(2,b)}` a function from `A` to `B`?
> **Setup.** Check whether every input has exactly one output.
> **Steps.**
> 1. Input `1` appears in two pairs: `(1,a)` and `(1,b)`.
> 2. A function may repeat an output, but it may not give one input two
> outputs.
> 3. Input `2` is fine, but one failed input is enough.
> **Answer.** `R` is not a function from `A` to `B`.
> **Check.** The failure is repeated input with two outputs, not repeated
> output.

> [!example] Composition and inverse check {#ex:composition-inverse-check}
> **Problem.** Let `f : {1,2,3} -> {2,4,6}` be `f(n)=2n`, and let
> `g : {2,4,6} -> {0,1}` send `2` to `0`, `4` to `1`, and `6` to `1`. Find
> `g o f`, and decide whether `f` has an inverse function.
> **Setup.** Compose by applying `f` first. Check inverse behavior by injective
> and surjective tests.
> **Steps.**
> 1. `(g o f)(1)=g(2)=0`.
> 2. `(g o f)(2)=g(4)=1` and `(g o f)(3)=g(6)=1`.
> 3. The function `f` hits every element of `{2,4,6}` and has no repeated
> outputs.
> **Answer.** `g o f` sends `1` to `0`, `2` to `1`, and `3` to `1`; `f` has an
> inverse from `{2,4,6}` to `{1,2,3}`.
> **Check.** The codomain of `f` matches the domain of `g`, and `f` is both
> injective and surjective.

## Practice

1. Decide whether a listed relation is a function.
2. Give the domain, codomain, image of a subset, and preimage of a subset.
3. Prove that a relation is not a function by identifying either a missing
   input or an input with two outputs.
4. Explain why changing the codomain can change the function statement.
5. Compute a composite function and state why the types match.
6. Prove a small finite function is injective, surjective, both, or neither.
7. Decide whether a candidate inverse is well-defined.

## Replies

To the first objection: a formula still needs a domain and codomain before its
function claim is complete. To the second: the codomain controls what outputs
are allowed and what claims such as surjectivity will later mean. To the third:
relations are broader; they describe connections that need not choose a single
output.
