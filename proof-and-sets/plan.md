# Proof and Sets Plan

## Scope

This pilot teaches the first layer of mathematical communication: statements,
quantifiers, sets, functions, and relations. It excludes induction, cardinality,
number theory, and full proof-method taxonomy except where needed to support
the three pilot chapters.

## Audience And Prerequisites

The reader is a first-year undergraduate or advanced secondary student who can
manipulate algebraic notation but has not yet learned how mathematical prose is
structured.

## Source Roster

- `proof-and-sets-repo-derived`: repo-derived conceptual spine.
- `book-of-proof`: restricted boundary check for proof and set-topic coverage.

The Aquinas article form is used at chapter scale: each chapter begins with a
question, raises common objections, gives a compact contrary view, presents the
main answer, and closes with replies that resolve the objections.

## Chapter Dependency DAG

```mermaid
flowchart LR
    C1[01 Mathematical Speech] --> C2[02 Sets and Membership]
    C2 --> C3[03 Functions and Relations]
```

## Per-Chapter Intent

`01-mathematical-speech` teaches statements, quantifiers, implications, and
the difference between a claim and a reason. It uses the repo-derived source as
the spine and checks its boundaries against `book-of-proof`.

`02-sets-and-membership` treats sets as objects described by membership tests,
then introduces subset, equality, union, intersection, and complement through
the question "what must be checked?"

`03-functions-and-relations` introduces functions as structured assignments and
relations as sets of ordered pairs, making domain, codomain, image, inverse
image, reflexivity, symmetry, and transitivity explicit.
