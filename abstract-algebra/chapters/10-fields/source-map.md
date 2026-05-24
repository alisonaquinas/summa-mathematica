# Source Map

## Source Discipline

- Clean-room drafting: original chapter prose, examples, and exercises were
  authored from the local outline and algebraic reconstruction.
- External sources are used as locator evidence and boundary checks. No
  external textbook prose was copied.
- `abstract-algebra-repo-derived` supplies the repository-owned source role for
  this book. Its current source-note fixture is concise, so all load-bearing
  field facts below are also mapped to real abstract-algebra sources with
  locators.

## Source Metadata

| Key | Work | Metadata used in this chapter | Rights role |
| --- | --- | --- | --- |
| `abstract-algebra-repo-derived` | *Abstract Algebra Repo-Derived Source Notes*, Summa Mathematica maintainers, 2026 | Repository-owned source note fixture; license `repository-owned`; access date 2026-05-21 | conceptual spine fixture |
| `dummit-foote-abstract-algebra` | David S. Dummit and Richard M. Foote, *Abstract Algebra*, 3rd ed., Wiley, 2004 | ISBN `0-471-43334-9`; Part II Ch. 7 used for rings, fields, ideals, quotient rings; Part IV Ch. 13 used for first field-extension and polynomial-quotient context | restricted boundary check |
| `judson-aata` | Thomas W. Judson, *Abstract Algebra: Theory and Applications*, Annual Edition 2020 | URL `https://aata.abstractalgebra.org/`; GFDL 1.2-or-later text; Ch. 16 for characteristic, Ch. 18 for fields of fractions, Ch. 21 for polynomial quotient field extensions, Ch. 22 for finite fields | restricted boundary check in this book |
| `pinter-book-of-abstract-algebra` | Charles C. Pinter, *A Book of Abstract Algebra*, 2nd ed., Dover reissue, 2010 | ISBN-13 `978-0-486-47417-5`; ISBN-10 `0-486-47417-8`; Ch. 21 for fields/characteristic and Ch. 23-27 for polynomial quotients and field-extension entry points | restricted pedagogy check |

## Load-Bearing Coverage

| Topic | Chapter anchors | Source locator evidence | Notes |
| --- | --- | --- | --- |
| Field definition and field-versus-domain distinction | `def:field`, `ex:field-domain-classification`, Exercise 1 | Judson Ch. 16 and Ch. 21; Pinter Ch. 21; Dummit-Foote Part II Ch. 7 | Chapter requires commutative ring with `1 != 0`, inverse for every nonzero element, and zero-divisor checks for failures. |
| Field implies domain; finite domain implies field | `def:field`, Exercise 5 | Judson Ch. 16-18; Pinter Ch. 21; Dummit-Foote Part II Ch. 7 | Proof uses inverse cancellation for fields and injective multiplication on a finite domain. |
| Characteristic `0` versus characteristic `p` | `def:characteristic-prime-field`, `prop:field-characteristic-prime`, Exercise 2 | Judson Ch. 16 and Ch. 22; Pinter Ch. 21; Dummit-Foote Part II Ch. 7 | Chapter proves positive field characteristic is prime and distinguishes the characteristic from cardinality. |
| Prime fields | `def:characteristic-prime-field`, `prop:field-characteristic-prime`, Exercise 2 | Judson Ch. 18 and Ch. 22; Pinter Ch. 21 | Prime field is identified as `Q` in characteristic `0` and `F_p` in characteristic `p`. |
| Field of fractions | `def:field-of-fractions`, `thm:field-of-fractions-construction`, `ex:fraction-field-f3t`, Exercise 3 | Judson Ch. 18; Pinter Ch. 21 | Construction uses pair equivalence, embeds an integral domain, and includes the universal factor map into any containing field. |
| Polynomial quotient fields | `thm:irreducible-quotient-field`, `ex:f2-quadratic-field`, `ex:reducible-quotient-failure`, Exercises 4, 6, 8 | Judson Ch. 17 and Ch. 21; Dummit-Foote Part II Ch. 7 and Part IV Ch. 13; Pinter Ch. 23-27 | Chapter states and proves `F[x]/(f)` is a field exactly when `f` is irreducible; reducible quotients are diagnosed by zero divisors. |
| Finite fields and finite-field examples | `def:finite-field`, `prop:finite-field-size-construction`, `ex:f2-quadratic-field`, Exercises 4, 6, 7 | Judson Ch. 22; Pinter Ch. 21; Judson Ch. 21 for quotient examples | Chapter gives `F_p`, the `p^n` size rule, `F_2[x]/(x^2+x+1)`, and `F_3[u]/(u^2+1)`. |
| Extension entry point | `thm:irreducible-quotient-field`, `ex:f2-quadratic-field` | Judson Ch. 21; Dummit-Foote Part IV Ch. 13; Pinter Ch. 27 | Quotient `F[x]/(f)` is presented as a field containing the image of `F` and a root of `f`, without developing the full next-chapter extension theory. |
| Chapter-level verification test | `def:abstract-algebra-fields`, `thm:abstract-algebra-fields-test` | Repo-derived source role plus the external locators above | Test requires inverse theorem, characteristic/prime-field awareness, fraction-domain hypothesis, and irreducible quotient polynomial. |

## Crossrefs And Figures

- Internal crossrefs target `06-rings#def:integral-domain-field`,
  `07-ideals-and-quotients#def:quotient-ring`, and
  `08-polynomial-rings#def:irreducible-polynomial`.
- No figure is required. The chapter's algebraic constructions are expressed
  through anchored worked examples and complete exercise solutions.
