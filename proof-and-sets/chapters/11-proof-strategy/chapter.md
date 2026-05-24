---
title: Proof Strategy
status: tested
sources:
  - proof-and-sets-repo-derived ch.11
kg_deps:
  def:proof-strategy:
    - def:statement
    - def:set
    - def:function
    - def:relation
    - def:counting-and-cardinality
  def:proof-obligation:
    - def:proof-strategy
  def:strategy-decision-tree:
    - def:proof-obligation
  def:fallback-proof-strategy:
    - def:strategy-decision-tree
  thm:statement-form-strategy-principle:
    - def:strategy-decision-tree
  thm:first-legal-move-test:
    - def:proof-obligation
  thm:proof-strategy-test:
    - thm:statement-form-strategy-principle
    - thm:first-legal-move-test
exports:
  - def:proof-strategy
  - def:proof-obligation
  - def:strategy-decision-tree
  - def:fallback-proof-strategy
  - thm:statement-form-strategy-principle
  - thm:first-legal-move-test
  - thm:proof-strategy-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner choose a proof method before beginning the proof?

## Learning Targets

- Classify a statement by its proof obligation before proving it.
- Choose among direct proof, contrapositive, contradiction, cases, induction, counterexample, equivalence, existence, uniqueness, set proof, function proof, relation proof, and cardinality proof.
- Name the first legal move for the chosen strategy.
- Use fallback strategies when the first route stalls.
- Explain why a method fits the statement form rather than a surface keyword.
- Diagnose poor method choices and repair them.

## Prerequisites

This chapter uses statements, quantifiers, implications, set membership, functions, relations, induction, set operations, orders, and cardinality. It does not introduce new proof forms; it teaches how to select among the forms already available.

## Objections

One objection says that proof strategy cannot be taught because every proof is different.

Another objection says that the safest method is contradiction, since it can begin by assuming the conclusion is false.

## On The Contrary

Most proofs begin from the shape of the statement: universal, conditional, existential, biconditional, equality, containment, finite pattern, or disproof. The shape does not finish the proof, but it gives the first legal move.

## Main Answer

> [!def] Proof Strategy {#def:proof-strategy}
> A proof strategy is a justified plan for turning the statement form into legal first moves, intermediate obligations, and a final verification that the original statement has been proved or disproved.

> [!def] Proof Obligation {#def:proof-obligation}
> A proof obligation is the next statement that must be established. For example, to prove \(A\subseteq B\), the obligation is to show that an arbitrary element of \(A\) is also in \(B\).

> [!def] Strategy Decision Tree {#def:strategy-decision-tree}
> A strategy decision tree is a sequence of questions about statement form: Is the claim universal, conditional, existential, biconditional, equality, containment, recursive, finite-case, or a proposed disproof?

| Statement form | Natural first move | Common strategy |
|---|---|---|
| For all \(x\), if \(P(x)\) then \(Q(x)\) | Let \(x\) be arbitrary and assume \(P(x)\). | Direct proof. |
| If \(P\) then \(Q\), where \(Q\) is hard | Assume not \(Q\); prove not \(P\). | Contrapositive. |
| Claim impossible under negation | Assume the negation and derive a contradiction. | Contradiction. |
| Claim splits by alternatives | State exhaustive, disjoint or overlapping cases. | Proof by cases. |
| Claim indexed by \(n\in\mathbb N\) | Prove base case and induction step. | Induction. |
| Universal claim suspected false | Produce one allowed object where conclusion fails. | Counterexample. |
| \(P\iff Q\) | Prove \(P\Rightarrow Q\) and \(Q\Rightarrow P\). | Equivalence proof. |
| There exists \(x\) | Construct or identify a witness. | Existence proof. |
| There exists exactly one \(x\) | Prove existence, then prove any two witnesses agree. | Existence and uniqueness. |
| \(A=B\) | Prove both containments. | Set equality proof. |
| Function property | Start with arbitrary inputs or output element. | Function proof. |
| Relation property | Check reflexive, symmetric, transitive, antisymmetric, or total clauses. | Relation proof. |
| Same cardinality | Build a bijection or two injections. | Cardinality proof. |

### Choosing And Falling Back

> [!def] Fallback Proof Strategy {#def:fallback-proof-strategy}
> A fallback proof strategy is a planned switch made after the current strategy exposes a hard sub-obligation. Common fallbacks include contrapositive for difficult implications, cases for hidden alternatives, contradiction for impossibility, and counterexample search for doubtful universal claims.

> [!thm] Statement Form Strategy Principle {#thm:statement-form-strategy-principle}
> The first proof method should be chosen from the statement form and the requested conclusion, not from the topic label alone.
> [!proof]
> The same topic can ask for different obligations. A set problem may ask for containment, equality, existence of an element, or a counterexample. A function problem may ask for injectivity, surjectivity, image containment, or inverse behavior. Since each request has a different first legal move, the statement form is the reliable guide.

> [!example] Direct or contrapositive {#ex:direct-or-contrapositive}
> **Problem.** Choose a strategy for proving: if \(n^2\) is even, then \(n\) is even.
> **Setup.** The statement is conditional, but the conclusion \(n\) is even is hard to get directly from \(n^2\) even.
> **Steps.**
> 1. Identify the statement form: if \(P\) then \(Q\).
> 2. Try the contrapositive because not \(Q\) has usable algebraic form: assume \(n\) is odd.
> 3. Write \(n=2k+1\).
> 4. Then \(n^2=4k^2+4k+1=2(2k^2+2k)+1\), so \(n^2\) is odd.
> **Answer.** Use contrapositive: if \(n\) is odd, then \(n^2\) is odd.
> **Check.** The contrapositive is logically equivalent to the original implication.

> [!example] Set equality routing {#ex:set-equality-routing}
> **Problem.** Choose a strategy to prove \(A\cap(B\cup C)=(A\cap B)\cup(A\cap C)\).
> **Setup.** The statement is set equality.
> **Steps.**
> 1. Use two containments.
> 2. For the forward containment, let \(x\in A\cap(B\cup C)\).
> 3. Then \(x\in A\) and \(x\in B\cup C\), so \(x\in B\) or \(x\in C\).
> 4. Split cases and conclude \(x\in(A\cap B)\cup(A\cap C)\).
> 5. Repeat the membership reasoning in reverse for the other containment.
> **Answer.** Use set equality by double containment, with cases inside the forward containment.
> **Check.** The first legal move names an arbitrary element of one side, not a random element of the universe.

> [!example] Existence uniqueness routing {#ex:existence-uniqueness-routing}
> **Problem.** Choose a strategy to prove that the equation \(x+3=7\) has exactly one real solution.
> **Setup.** The phrase exactly one asks for existence and uniqueness.
> **Steps.**
> 1. Existence: exhibit \(x=4\) and check \(4+3=7\).
> 2. Uniqueness: suppose \(a+3=7\) and \(b+3=7\).
> 3. Then \(a=4\) and \(b=4\), so \(a=b\).
> **Answer.** Use existence plus uniqueness, not only equation solving.
> **Check.** The proof supplies both a witness and an argument that no other witness differs from it.

> [!example] Counterexample routing {#ex:counterexample-routing}
> **Problem.** Disprove: for all sets \(A,B,C\), if \(A\subseteq B\cup C\), then \(A\subseteq B\) or \(A\subseteq C\).
> **Setup.** The universal claim is false if one allowed triple of sets makes the hypothesis true and conclusion false.
> **Steps.**
> 1. Choose \(A=\{1,2\}\), \(B=\{1\}\), and \(C=\{2\}\).
> 2. Then \(A\subseteq B\cup C\) because \(B\cup C=\{1,2\}\).
> 3. But \(A\not\subseteq B\) and \(A\not\subseteq C\).
> **Answer.** This triple is a counterexample.
> **Check.** The example satisfies the hypothesis and fails the conclusion, so it disproves the universal implication.

### Specialized Proof Contexts

Function, relation, order, and cardinality proofs have their own first moves.

- To prove injective: assume \(f(a)=f(b)\), prove \(a=b\).
- To prove surjective: let \(y\) be an arbitrary target element, construct \(x\) with \(f(x)=y\).
- To prove equivalence relation: prove reflexive, symmetric, and transitive.
- To prove partial order: prove reflexive, antisymmetric, and transitive.
- To prove finite cardinality: define a counting rule or bijection with a standard finite set.
- To prove equal cardinality: build a bijection, or use injections in both directions when that theorem is available.

> [!example] Function proof routing {#ex:function-proof-routing}
> **Problem.** Choose a strategy to prove that \(f:\mathbb Z\to\mathbb Z\) given by \(f(n)=2n+1\) is injective.
> **Setup.** Injective means equal outputs force equal inputs.
> **Steps.**
> 1. Assume \(f(a)=f(b)\) for arbitrary integers \(a,b\).
> 2. Then \(2a+1=2b+1\).
> 3. Subtract \(1\) and divide by \(2\) to get \(a=b\).
> **Answer.** Use the injectivity template: equal outputs imply equal inputs.
> **Check.** The proof starts from the definition of injective, not from sample values.

> [!thm] First Legal Move Test {#thm:first-legal-move-test}
> A proposed strategy passes the first legal move test when its opening sentence matches the logical form of the statement and creates the exact obligation needed for the conclusion.
> [!proof]
> A proof opening is not decoration. It determines what may be assumed, what is arbitrary, and what remains to prove. If the opening does not match the statement form, later algebra or set manipulation may prove a different claim.

> [!thm] Proof Strategy Test {#thm:proof-strategy-test}
> A proof strategy is complete when it classifies the statement form, names the method, states the first legal move, carries the proof through the relevant definitions, and checks that the conclusion is the original claim.
> [!proof]
> Classification identifies the proof obligation. The method chooses legal assumptions and targets. The first move begins the proof without changing the claim. Definitions provide the allowed transformations. The final check prevents a proof of a nearby but different statement.

## Common Failure Modes

- Starting an implication proof by assuming the conclusion.
- Using contradiction when a direct proof would expose the needed definition.
- Giving examples for a universal proof instead of an arbitrary-object argument.
- Forgetting the reverse implication in an equivalence proof.
- Proving existence but not uniqueness after the phrase "exactly one."
- Searching for a counterexample without checking the hypothesis.
- Proving a function property by sample inputs only.

## Practice Directions

- Write the statement form before the proof.
- State the first legal move in words before symbolic work.
- If stuck, ask which definition has not yet been expanded.
- For disproof, verify both parts of the counterexample: hypothesis true and conclusion false.
- For proof repair, identify whether the failure is a wrong assumption, missing case, missing direction, or unverified witness.

## Replies

To the first objection: proofs vary, but statement forms repeat. Strategy is teachable because the first legal move is controlled by the form of the claim.

To the second objection: contradiction is powerful but not automatically safest. It often hides the definitions that direct, contrapositive, cases, induction, or counterexample methods expose more cleanly.
