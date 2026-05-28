---
title: Graph Theory Combinatorics Synthesis
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §14
kg_deps:
  def:graph-theory-combinatorics-graph-theory-combinatorics-synthesis: []
  thm:graph-theory-combinatorics-graph-theory-combinatorics-synthesis-test:
    - def:graph-theory-combinatorics-graph-theory-combinatorics-synthesis
  thm:graph-theory-combinatorics-graph-theory-combinatorics-synthesis-method:
    - def:graph-theory-combinatorics-graph-theory-combinatorics-synthesis
exports:
  - def:graph-theory-combinatorics-graph-theory-combinatorics-synthesis
  - thm:graph-theory-combinatorics-graph-theory-combinatorics-synthesis-test
  - thm:graph-theory-combinatorics-graph-theory-combinatorics-synthesis-method
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do we choose a method when a problem could be counted, graphed, optimized, or randomized?

## Objections

1. A familiar theorem can be applied before identifying the certificate direction.
2. Counting, recurrence, and generating functions can be treated as interchangeable.
3. Synthesis can become a list of topics rather than a decision workflow.

## On The Contrary

A reliable solution begins by naming the object, the hypotheses, and the certificate the final line must provide.

## Main Answer

> [!def] Graph Theory Combinatorics Synthesis Core Definition {#def:graph-theory-combinatorics-graph-theory-combinatorics-synthesis}
> A synthesis workflow matches the requested certificate to a method: count, construction, obstruction, optimization duality, algebraic encoding, or probabilistic existence.

> [!thm] Graph Theory Combinatorics Synthesis Main Theorem {#thm:graph-theory-combinatorics-graph-theory-combinatorics-synthesis-test}
> Method-selection principle: if a proposed method's output certificate does not prove the requested direction, the method is incomplete even when its computation is correct.
> [!proof]
> A correct computation has a logical type: equality count, upper bound, lower-bound construction, obstruction, existence proof, or optimality certificate. A problem also asks for one of these types. If the types differ, the final line does not imply the claim. Matching types is therefore necessary for a valid solution.

> [!thm] Graph Theory Combinatorics Synthesis Method Check {#thm:graph-theory-combinatorics-graph-theory-combinatorics-synthesis-method}
> A method is valid only when its output certificate proves the requested direction.
> [!proof]
> The final certificate must imply the claim. A construction, obstruction, equality, upper bound, lower bound, or existence proof has a specific logical direction; using the wrong type leaves a gap.

Load-bearing ideas:

- Use direct counting for explicit finite choices.
- Use OGFs or recurrences when size decomposes across n.
- Use matching/flow when an optimum has a dual certificate.
- Use coloring/planarity/extremal methods when obstructions matter.
- Use probabilistic or algebraic methods when explicit construction is hard or structure is encoded.

Teaching development:

| Problem signal | First method to test | Certificate |
| --- | --- | --- |
| ordered finite construction | product/sum rules | exact count |
| size split or recurrence | generating function | coefficient identity |
| pair vertices without conflict | matching/Hall | matching or obstruction subset |
| route under capacities | max flow | flow plus cut |
| draw without crossings | planarity | embedding or obstruction |
| forbid dense subgraph | extremal theorem | construction plus upper bound |
| prove existence indirectly | probabilistic method | positive-probability outcome |
| reverse cumulative sums | Mobius inversion | poset inversion |

Multi-method problems often need two certificates. Mantel needs a construction and an upper bound. Coloring needs an upper coloring and a lower obstruction. Flow optimality needs a feasible flow and a cut of equal value.

Small boundary cases are part of synthesis: `n=0`, disconnected graphs, repeated roots, nonintegral design parameters, and nonregular graph matrices catch method mismatch early.

A structural picture for the workflow:

```mermaid
flowchart TD
  Q[Question asks what?] --> C{Certificate type}
  C --> Count[Exact count]
  C --> Opt[Optimum]
  C --> Obs[Obstruction]
  C --> Exist[Existence]
  Count --> GF[Counting or GF]
  Opt --> Flow[Matching or flow]
  Obs --> Planar[Coloring, planarity, extremal]
  Exist --> Prob[Probabilistic or construction]
```

Worked examples:

> [!example] Problem: maximize edges in a triangle-free graph. {#ex:14-graph-theory-combinatorics-synthesis-synthesis-mantel}
> **Problem.** Problem: maximize edges in a triangle-free graph.
>
> **Setup.** Need both lower and upper bounds.
>
> **Answer.** Use `K_{floor n/2,ceil n/2}` for lower bound and Mantel proof for upper bound.
>
> **Check.** One side alone is incomplete.

> [!example] Problem: prove `chi(C_5)=3`. {#ex:14-graph-theory-combinatorics-synthesis-synthesis-coloring}
> **Problem.** Problem: prove `chi(C_5)=3`.
>
> **Setup.** Need upper and lower certificates.
>
> **Answer.** Display a 3-coloring and cite odd cycle for non-bipartite lower bound.
>
> **Check.** Certificates match.

> [!example] Problem: find largest bipartite matching. {#ex:14-graph-theory-combinatorics-synthesis-synthesis-flow-matching}
> **Problem.** Problem: find largest bipartite matching.
>
> **Setup.** Optimization with dual certificate.
>
> **Answer.** Use augmenting paths or max flow, then Hall/cover/cut certificate.
>
> **Check.** A maximal matching alone may fail.

> [!example] Problem: count solutions to `a+b+c=n` for variable n. {#ex:14-graph-theory-combinatorics-synthesis-synthesis-count-gf}
> **Problem.** Problem: count solutions to `a+b+c=n` for variable n.
>
> **Setup.** Parameter n suggests a generating function.
>
> **Answer.** Use `(1-x)^{-3}` and extract `binomial(n+2,2)`.
>
> **Check.** For one fixed n, direct stars-and-bars also works.

## Teaching Audit Deepening

The 2026-05-28 teaching audit asked this chapter to move beyond primer coverage. The examples below add one proof certificate and one procedural workflow with the checks a student must learn to perform.

> [!example] Flow cut certifies matching {#ex:14-graph-theory-combinatorics-synthesis-audit-proof}
> **Problem.** Explain why a max-flow cut certifies a maximum bipartite matching.
>
> **Setup.** Use the standard unit-capacity matching reduction.
>
> **Steps.**
> 1. Integral flows correspond to matchings.
> 2. Matchings correspond to integral flows.
> 3. A cut of equal value proves no larger flow or matching exists.
>
> **Answer.** The matching size, flow value, and cut certificate agree.
> **Check.** Unit capacities and integrality are essential.

> [!example] Capstone method choice {#ex:14-graph-theory-combinatorics-synthesis-audit-procedure}
> **Problem.** A problem asks for the largest number of triangle-free edges and an example. Choose methods.
>
> **Setup.** The wording asks for optimum plus witness.
>
> **Steps.**
> 1. Identify the forbidden subgraph K_3.
> 2. Use Mantel for the upper bound.
> 3. Use a balanced complete bipartite graph for the construction.
>
> **Answer.** The solution needs both theorem and construction.
> **Check.** A probabilistic example would not give the exact optimum.

## Working Method

1. Classify the object and the requested certificate.
1. State the hypotheses before using a theorem or formula.
1. Compute or construct with labels, order, and boundary cases visible.
1. Verify that the certificate proves the requested direction.
1. Test a small case or known obstruction.

## Common Failure Mode

The recurring failure is a type mismatch: a computation is correct, but it proves a different claim. Repair it by naming the certificate type before the final line.

## Replies

Formula lists are secondary to object models. Theorem names are useful only with hypotheses. Boundary cases are part of the proof, because they expose hidden assumptions.
