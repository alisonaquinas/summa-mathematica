# Source Map

Clean-room drafting note: the chapter prose, examples, pseudocode, and
exercises are original. External sources below were used for fact boundaries,
standard theorem placement, metadata, and CAS syntax checks; no source prose
was copied.

## Source Roles

| Source | Role | Locators | Chapter use |
| --- | --- | --- | --- |
| `abstract-algebra-repo-derived` | conceptual spine | book-local source note for chapter intent | scope, anchor intent, exercise coverage policy |
| `judson-aata` | open undergraduate boundary/source check | Ch. 2; Ch. 16-18; Sage appendices | Euclidean algorithm, Bezout certificates, modular inverses, polynomial division/irreducibility, Sage-in-course context |
| `dummit-foote-abstract-algebra` | restricted boundary check | Part II Ch. 7-9 | Euclidean domains, PIDs/UFDs, polynomial rings, Gauss/mod-p irreducibility criteria |
| `pinter-book-of-abstract-algebra` | restricted pedagogy check | Ch. 23-27 | first-course pacing for polynomial rings, factoring, and field-extension bridge |
| `sagemath-docs` | CAS syntax boundary check | Sage polynomial rings and multivariate ideal reference pages | `PolynomialRing`, finite fields, `groebner_basis()`, `basis_is_groebner()`, exact reduction syntax |

## Fact Inventory

| Artifact | Load-bearing claim | Evidence |
| --- | --- | --- |
| `def:computational-algebra-workflow` | computational work must specify object, allowed exact procedure, and certificate | repo-derived scope; Judson Sage appendices; Dummit-Foote Part II Ch. 7-9 |
| `def:exact-symbolic-computation` | exact parent rings differ from numeric sampling | SageMath documentation for parent rings and exact polynomial-ring operations |
| `thm:extended-euclidean-certificate` | Euclidean algorithm yields gcd and Bezout identity | Judson Ch. 2; Dummit-Foote Part II Ch. 8 |
| `thm:modular-inverse-criterion` | invertibility modulo `n` is equivalent to gcd one | Judson Ch. 3 and Ch. 2 Bezout machinery |
| `thm:mod-p-factor-screen` | primitive integer polynomial irreducibility can be certified by irreducible mod-p reduction under degree-preserving hypotheses | Dummit-Foote Part II Ch. 9; Pinter Ch. 23-27 |
| `def:groebner-basis-overview` | Groebner bases give leading-term and normal-form certificates for multivariable ideal membership | SageMath multivariate ideal reference |
| `thm:buchberger-criterion-overview` | S-polynomial reductions to zero verify Groebner basis status | SageMath multivariate ideal reference for Groebner-basis verification methods |
| `ex:inverse-mod-seventy-nine` | hand-computable modular inverse and congruence check | original numbers; Judson Ch. 2-3 theorem boundary |
| `ex:factor-screen-f3` | root test for quadratic over finite field and mod-p inference | original polynomial; Dummit-Foote Part II Ch. 9 and Pinter Ch. 23-27 boundary |
| `ex:groebner-normal-form` | zero normal form certifies ideal membership | original small ideal; SageMath ideal-reduction syntax reference |

## Rights And Integrity Notes

- `dummit-foote-abstract-algebra` and `pinter-book-of-abstract-algebra` remain
  restricted boundary/pedagogy checks only.
- `judson-aata` is used for open-access theorem boundary and Sage-course
  context.
- `sagemath-docs` is an official web reference, classified here as a
  restricted boundary check because no normalized source text companion is
  present; it is used only for command-syntax verification.
- No chapter link points from `summa-mathematica` to parent-repo files.
