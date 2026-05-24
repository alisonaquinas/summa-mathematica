# Source Map

## Source Discipline

- Clean-room drafting: original chapter prose, examples, and exercises were
  authored from the local outline and algebraic reconstruction.
- External sources are locator evidence and boundary checks. No external
  textbook prose was copied.
- `abstract-algebra-repo-derived` supplies the repository-owned source role for
  this book. Its source-note fixture is concise, so every load-bearing field
  extension topic below is also mapped to real abstract-algebra sources with
  locators.

## Source Metadata

| Key | Work | Metadata used in this chapter | Rights role |
| --- | --- | --- | --- |
| `abstract-algebra-repo-derived` | *Abstract Algebra Repo-Derived Source Notes*, Summa Mathematica maintainers, 2026 | Repository-owned source note fixture; license `repository-owned`; access date 2026-05-21 | conceptual spine fixture |
| `dummit-foote-abstract-algebra` | David S. Dummit and Richard M. Foote, *Abstract Algebra*, 3rd ed., Wiley, 2004 | ISBN `0-471-43334-9`; Part IV Ch. 13 used for extension degree, algebraic elements, minimal polynomials, splitting fields, separability, and normality | restricted boundary check |
| `judson-aata` | Thomas W. Judson, *Abstract Algebra: Theory and Applications*, Annual Edition 2020 | URL `https://aata.abstractalgebra.org/`; GFDL 1.2-or-later text; Ch. 21 for field extensions and splitting fields; Ch. 22 for finite fields and characteristic examples | restricted boundary check in this book |
| `pinter-book-of-abstract-algebra` | Charles C. Pinter, *A Book of Abstract Algebra*, 2nd ed., Dover reissue, 2010 | ISBN-13 `978-0-486-47417-5`; ISBN-10 `0-486-47417-8`; Ch. 28-33 used for vector-space degree, field extensions, algebraic extensions, and Galois-theory entry pacing | restricted pedagogy check |

## Load-Bearing Coverage

| Topic | Chapter anchors | Source locator evidence | Notes |
| --- | --- | --- | --- |
| Field extension `L/K` as field inclusion and scalar restriction | `def:field-extension`, `def:abstract-algebra-field-extensions` | Judson Ch. 21; Dummit-Foote Part IV Ch. 13; Pinter Ch. 28-30 | Chapter explicitly says `L/K` is not a quotient and uses vector-space language. |
| Degree `[L:K]` as vector-space dimension | `def:degree-of-extension`, `ex:q-sqrt-two-degree`, Exercise 1 | Pinter Ch. 28-30; Dummit-Foote Part IV Ch. 13 | Degree is tied to basis size and finite-dimensionality. |
| Algebraic versus transcendental elements | `def:algebraic-transcendental`, Exercise 2 | Judson Ch. 21; Dummit-Foote Part IV Ch. 13; Pinter Ch. 30-31 | Exercise distinguishes `sqrt(5)`, `t+sqrt(5)`, and base-field dependence. |
| Minimal polynomials | `def:minimal-polynomial`, Exercises 1, 4, 8 | Judson Ch. 21; Dummit-Foote Part IV Ch. 13 | Chapter proves irreducibility of minimal polynomials and uniqueness from least degree. |
| Simple algebraic degree theorem | `thm:simple-algebraic-degree`, `ex:q-sqrt-two-degree`, Exercise 4 | Judson Ch. 21; Dummit-Foote Part IV Ch. 13 | Chapter proves `[K(alpha):K]=deg m_alpha` using division by `m_alpha` and the quotient field `K[x]/(m_alpha)`. |
| Tower law | `thm:tower-law-field-extensions`, `ex:tower-degree`, Exercise 5 | Pinter Ch. 28-30; Dummit-Foote Part IV Ch. 13 | Chapter gives a basis-product proof and warns that the formula requires `K subset M subset L`. |
| Splitting fields | `def:splitting-field`, `ex:splitting-field-cubic`, Exercises 3, 7 | Judson Ch. 21; Pinter Ch. 29-31; Dummit-Foote Part IV Ch. 13 | Concrete constructions include `x^2+1` over `F_3` and `x^3-2` over `Q`. |
| Algebraic closure | `def:algebraic-closure` | Dummit-Foote Part IV Ch. 13; Judson Ch. 21 | Chapter uses algebraic closure as a common ambient root field and avoids overclaiming construction details. |
| Separability and characteristic `p` derivative checks | `def:separable-extension`, `lemma:separability-derivative-test`, `ex:characteristic-p-separability`, Exercise 6 | Judson Ch. 21-22; Dummit-Foote Part IV Ch. 13 | Chapter checks `x^p-t` over `F_p(t)` and `x^2-s` over `F_2(s)` as inseparable examples. |
| Normality | `def:normal-extension`, `prop:splitting-fields-normal`, Exercise 7 | Dummit-Foote Part IV Ch. 13; Pinter Ch. 31-33 | Chapter distinguishes a single-root extension from the normal splitting field for `x^3-2`. |
| Chapter-level verification test | `thm:abstract-algebra-field-extensions-test` | Repo-derived source role plus the external locators above | Test requires base-field declaration, minimal polynomial before degree, actual tower nesting, splitting-field completion, separability, and normality checks. |

## Crossrefs And Figures

- Internal crossrefs target `08-polynomial-rings#def:irreducible-polynomial`,
  `08-polynomial-rings#thm:polynomial-degree-laws`,
  `10-fields#def:field`, and
  `10-fields#thm:irreducible-quotient-field`.
- No figure is required. The chapter's constructions are expressed through
  anchored worked examples and complete exercise solutions.
