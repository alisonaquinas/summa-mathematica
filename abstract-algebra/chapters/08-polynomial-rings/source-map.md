# Source Map

## Source Discipline

- Clean-room drafting spine: `abstract-algebra-repo-derived`.
- External sources are used as boundary checks and locator evidence only.
- No external textbook prose was copied. Definitions and proofs are restated in
  original chapter language, with standard hypotheses made explicit.

## Source Metadata

| Key | Work | Metadata used in this chapter | Rights role |
| --- | --- | --- | --- |
| `abstract-algebra-repo-derived` | *Abstract Algebra Repo-Derived Source Notes*, Summa Mathematica maintainers, 2026 | Repository-owned source note fixture; license `repository-owned`; access date 2026-05-21 | conceptual spine |
| `dummit-foote-abstract-algebra` | David S. Dummit and Richard M. Foote, *Abstract Algebra*, 3rd ed., Wiley, 2004 | ISBN `0-471-43334-9`; Part II Ch. 7-9 used for rings, Euclidean domains, PIDs, polynomial rings, UFD context, and irreducibility criteria | restricted boundary check |
| `judson-aata` | Thomas W. Judson, *Abstract Algebra: Theory and Applications*, Annual Edition 2020 | URL `https://aata.abstractalgebra.org/`; GFDL 1.2-or-later text; Ch. 17 used for polynomials and Ch. 21 for finite-field context | restricted boundary check in this book |
| `pinter-book-of-abstract-algebra` | Charles C. Pinter, *A Book of Abstract Algebra*, 2nd ed., Dover reissue, 2010 | ISBN-13 `978-0-486-47417-5`; ISBN-10 `0-486-47417-8`; Ch. 23-27 used for polynomial rings, factoring, and field extensions | restricted pedagogy check |

## Load-Bearing Coverage

| Topic | Chapter anchors | Source locator evidence | Notes |
| --- | --- | --- | --- |
| Polynomial construction and arithmetic | `def:polynomial-over-ring`, `thm:polynomial-degree-laws`, Exercise 1 | Judson Ch. 17; Pinter Ch. 23; Dummit-Foote Part II Ch. 7 | Chapter states coefficientwise addition, convolution multiplication, formal-variable distinction, and degree hypotheses. |
| Degree, leading coefficient, monic normalization | `def:degree-leading-monic`, `thm:polynomial-degree-laws` | Judson Ch. 17; Dummit-Foote Part II Ch. 7 | Product degree law is limited to integral domains. |
| Division algorithm over fields | `thm:division-algorithm-fx`, `ex:polynomial-division-q`, Exercises 2-3 | Judson Ch. 17; Dummit-Foote Part II Ch. 9 | Field hypothesis is stated and non-field failure in `Z[x]` is included. |
| Ideals in `F[x]`, Euclidean property, and domain-tower placement | `thm:fx-euclidean-pid`, `ex:principal-ideal-fx`, Exercise 4 | Dummit-Foote Part II Ch. 8-9; Judson Ch. 17; Chapter 6 domain-tower anchor | Proof sketches Euclidean property, derives principal ideals by least degree, and places `F[x]` as Euclidean/PID/UFD/domain but not usually a field. |
| Irreducibility over a field | `def:irreducible-polynomial`, `thm:low-degree-root-test`, Exercise 5 | Dummit-Foote Part II Ch. 9; Pinter Ch. 24-26 | Chapter states field-relative irreducibility and root criterion for degrees 2 and 3. |
| Gauss lemma | `thm:gauss-lemma-polynomials` | Dummit-Foote Part II Ch. 9; Pinter Ch. 24 | Stated for primitive integer polynomials and used as transfer from `Z[x]` to `Q[x]`. |
| Eisenstein criterion | `thm:eisenstein-criterion`, `ex:factor-q-r-c`, Exercises 6 and 8 | Dummit-Foote Part II Ch. 9; Pinter Ch. 25 | Hypotheses on the prime, leading coefficient, nonleading coefficients, and constant term are explicit. |
| Mod-p reduction | `thm:mod-p-reduction-criterion`, `ex:mod-p-inconclusive`, Exercises 7 and 9 | Dummit-Foote Part II Ch. 9 | Criterion includes primitive and leading-coefficient hypotheses, warns that the converse is false, and gives an explicit reducible-reduction/no-conclusion example. |
| Factorization over `Q`, `R`, `C`, finite fields | `ex:factor-q-r-c`, `ex:finite-field-factorization`, `ex:finite-field-squarefree-factorization`, Exercises 7-10 | Judson Ch. 17 and Ch. 21; Pinter Ch. 23-27; Dummit-Foote Part II Ch. 9 | Examples compare `x^4+1` over `Q/R/C/F_2` and include finite-field reducibility/irreducibility workflows in `F_2[x]` beyond root testing. |
| Chapter-level verification test | `def:abstract-algebra-polynomial-rings`, `thm:abstract-algebra-polynomial-rings-test` | Repo-derived source plus the external locators above | Test requires coefficient ring, hypothesis check, and verification in the same ring. |

## Crossrefs And Figures

- Internal crossrefs target `06-rings#def:polynomial-ring` and
  `07-ideals-and-quotients#def:ideal`.
- No figure is required; algebraic algorithms are covered by anchored worked
  examples and exercise solutions.
