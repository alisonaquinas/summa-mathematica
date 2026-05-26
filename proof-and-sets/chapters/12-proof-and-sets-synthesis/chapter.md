---
title: Proof And Sets Synthesis
status: tested
sources:
  - proof-and-sets-repo-derived ch.12
kg_deps:
  def:proof-and-sets-synthesis:
    - def:proof-strategy
    - def:set
    - def:function
    - def:relation
    - def:counting-and-cardinality
  def:cumulative-proof-thread:
    - def:proof-and-sets-synthesis
  def:proof-repair:
    - def:proof-strategy
  def:dependency-map:
    - def:cumulative-proof-thread
  thm:mixed-proof-verification-test:
    - def:cumulative-proof-thread
    - def:proof-repair
  thm:proof-and-sets-synthesis-test:
    - thm:mixed-proof-verification-test
exports:
  - def:proof-and-sets-synthesis
  - def:cumulative-proof-thread
  - def:proof-repair
  - def:dependency-map
  - thm:mixed-proof-verification-test
  - thm:proof-and-sets-synthesis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner combine proof methods, set language, functions, relations, orders, counting, and cardinality in one cumulative argument?

## Learning Targets

- Name prerequisite definitions before beginning a mixed proof.
- Combine set, function, relation, order, counting, and cardinality ideas in multi-step proofs.
- Use proof strategy to choose direct proof, cases, counterexample, contradiction, or construction.
- Repair incomplete proofs by locating the missing definition, direction, witness, or verification.
- Build counterexamples that satisfy the hypothesis and fail the conclusion.
- Check each synthesis proof against the original statement.

## Prerequisites

This chapter uses all earlier chapters: mathematical statements, quantifiers, sets, functions, relations, direct proof, contrapositive and contradiction, induction, set operations, equivalence relations, orders, counting, cardinality, and proof strategy.

## Objections

One objection says that a synthesis chapter is only a review sheet, so it need not teach anything new.

Another objection says that mixed proofs are too broad to have a reliable method.

## On The Contrary

A cumulative proof is reliable when each step names its prerequisite and the final check returns to the original statement.

## Main Answer

> [!def] Proof And Sets Synthesis {#def:proof-and-sets-synthesis}
> Proof and sets synthesis is the practice of coordinating definitions, proof strategies, and prerequisite results from the whole course to prove or disprove mixed statements.

> [!def] Cumulative Proof Thread {#def:cumulative-proof-thread}
> A cumulative proof thread is a sequence of proof obligations in which each obligation explicitly names the earlier concept it uses, such as subset, function, equivalence relation, partial order, finite counting, or cardinality.

> [!def] Dependency Map {#def:dependency-map}
> A dependency map lists the concepts needed before a proof begins and records where each concept enters the argument.

| Mixed task | Prerequisites to name | Typical route |
|---|---|---|
| Set identity with functions | membership, image/preimage, set equality | double containment |
| Relation from a function | relation definition, reflexive/symmetric/transitive | check clauses |
| Order on subsets | subset, antisymmetry, transitivity | direct proof from definitions |
| Counting equivalence classes | equivalence relation, partition, finite counting | classify classes then count |
| Cardinality comparison | injection, surjection, bijection, subset | construct map or counterexample |
| Disproof | hypothesis and conclusion | counterexample with both checks |

### Mixed Proof Threads

> [!example] Sets functions relations cardinality thread {#ex:sets-functions-relations-cardinality-thread}
> **Problem.** Let \(f:X\to Y\). Define a relation on \(X\) by \(a\sim b\) when \(f(a)=f(b)\). Prove this is an equivalence relation, explain why the equivalence classes correspond to fibers of \(f\), and in the finite case connect the number of classes to \(\operatorname{im}(f)\).
> **Setup.** Prerequisites: function value, relation, equivalence relation, fiber, set equality, image, and finite cardinality.
> **Steps.**
> 1. Reflexive: for any \(a\in X\), \(f(a)=f(a)\), so \(a\sim a\).
> 2. Symmetric: if \(a\sim b\), then \(f(a)=f(b)\), so \(f(b)=f(a)\), hence \(b\sim a\).
> 3. Transitive: if \(a\sim b\) and \(b\sim c\), then \(f(a)=f(b)=f(c)\), so \(a\sim c\).
> 4. The class of \(a\) is \(\{x\in X:f(x)=f(a)\}\), which is the fiber over \(f(a)\).
> 5. If \(X\) is finite, sending each class to its common value \(f(a)\) gives a bijection from classes to \(\operatorname{im}(f)\).
> **Answer.** The relation is an equivalence relation, its classes are the nonempty fibers of \(f\), and in the finite case the number of classes is \(|\operatorname{im}(f)|\).
> **Check.** The proof uses all three equivalence clauses, identifies classes by a set-builder equality, and adds an explicit class-counting bijection.

> [!example] Order and set proof thread {#ex:order-set-proof-thread}
> **Problem.** Prove that \((\mathcal P(S),\subseteq)\) is a partial order.
> **Setup.** Prerequisites: power set, subset, relation, partial order.
> **Steps.**
> 1. Reflexive: every \(A\subseteq S\) satisfies \(A\subseteq A\).
> 2. Antisymmetric: if \(A\subseteq B\) and \(B\subseteq A\), then \(A=B\) by set equality.
> 3. Transitive: if \(A\subseteq B\) and \(B\subseteq C\), then every element of \(A\) is in \(C\), so \(A\subseteq C\).
> **Answer.** Subset is a partial order on \(\mathcal P(S)\).
> **Check.** Each partial-order clause is proved for arbitrary subsets of \(S\).

> [!example] Counting and cardinality thread {#ex:counting-cardinality-thread}
> **Problem.** Let \(A=\{1,2,3,4,5,6\}\). Count the equivalence classes of congruence mod \(3\) on \(A\).
> **Setup.** Prerequisites: equivalence relation, equivalence class, finite counting.
> **Steps.**
> 1. The elements congruent to \(1\) mod \(3\) are \(\{1,4\}\).
> 2. The elements congruent to \(2\) mod \(3\) are \(\{2,5\}\).
> 3. The elements congruent to \(0\) mod \(3\) are \(\{3,6\}\).
> 4. These classes are disjoint and cover \(A\).
> **Answer.** There are \(3\) equivalence classes.
> **Check.** The classes form a partition, so no element is counted twice or omitted.

### Proof Repair And Disproof

> [!def] Proof Repair {#def:proof-repair}
> Proof repair is the process of locating the first unsupported move in a proof, naming the missing obligation, and replacing it with a valid definition-based argument or counterexample.

> [!example] Repair a broken function proof {#ex:repair-function-proof}
> **Problem.** A student claims \(f:A\to B\) is surjective because \(f(a)\in B\) for every \(a\in A\). Repair the proof.
> **Setup.** Surjectivity is about every target element, not every input element.
> **Steps.**
> 1. The student's sentence proves only that \(f\) is a function with outputs in \(B\).
> 2. The missing obligation is: for every \(b\in B\), find \(a\in A\) such that \(f(a)=b\).
> 3. A repaired proof must start with an arbitrary \(b\in B\), not an arbitrary \(a\in A\).
> **Answer.** The proof is incomplete; repair it by proving the target-to-input existence statement.
> **Check.** The repaired first move matches the definition of surjective.

> [!example] Counterexample with hypothesis check {#ex:counterexample-hypothesis-check}
> **Problem.** Disprove: if \(R\) is symmetric and transitive on a set \(S\), then \(R\) is reflexive.
> **Setup.** A counterexample must satisfy symmetric and transitive but fail reflexive.
> **Steps.**
> 1. Let \(S=\{1\}\) and let \(R=\varnothing\).
> 2. Symmetric holds vacuously because there is no pair \((a,b)\in R\).
> 3. Transitive holds vacuously for the same reason.
> 4. Reflexive fails because \((1,1)\notin R\).
> **Answer.** \(S=\{1\}\), \(R=\varnothing\) is a counterexample.
> **Check.** The hypothesis is true and the conclusion is false.

### Cumulative Method

1. Translate the statement into proof obligations.
2. Build a dependency map.
3. Choose the proof strategy for each obligation.
4. Execute definitions before invoking shortcuts.
5. Check the final result against the original statement.

> [!thm] Mixed Proof Verification Test {#thm:mixed-proof-verification-test}
> A mixed proof is complete when every prerequisite concept used in the proof is named, every proof obligation is discharged, and the final statement proved is the original statement.
> [!proof]
> Mixed proofs fail most often by silently switching objects: a relation property becomes a function property, a set containment becomes equality, or a counting argument ignores equivalence classes. Naming prerequisites fixes the objects. Discharging each obligation covers the logical form. Returning to the original statement confirms that the proof has not drifted.

> [!thm] Proof And Sets Synthesis Test {#thm:proof-and-sets-synthesis-test}
> Work in proof and sets synthesis is complete when it gives a dependency map, selects strategies for each obligation, proves or disproves with definition-based steps, repairs or rejects unsupported moves, and verifies the original claim.
> [!proof]
> The dependency map prevents hidden prerequisites. Strategy selection controls the first legal move. Definition-based steps make the proof checkable. Repair and rejection handle false starts. Original-claim verification ensures replacement readiness for cumulative proof practice.

## Common Failure Modes

- Naming a theorem without checking its hypotheses.
- Proving only one containment in a set equality.
- Checking only one clause of an equivalence relation or partial order.
- Counting representatives rather than equivalence classes.
- Giving a counterexample that fails the hypothesis as well as the conclusion.
- Treating surjectivity as a statement about inputs instead of targets.

## Practice Directions

- Start every mixed proof by listing prerequisites.
- Mark each proof obligation as direct, cases, construction, contradiction, counterexample, or repair.
- In a disproof, write "hypothesis true" and "conclusion false" as separate checks.
- In a repair problem, identify the first unsupported line before rewriting the proof.

## Replies

To the first objection: synthesis is not a list of old topics. It teaches how dependencies from old topics combine in one proof.

To the second objection: mixed proofs become manageable when the learner maps prerequisites, splits obligations, and checks each obligation against the original statement.
