# Source Map

## Source Discipline

- Clean-room drafting spine: `abstract-algebra-repo-derived`.
- External sources are locator evidence and boundary checks. Restricted
  references were not used as prose sources.
- Chapter prose, examples, proofs, and exercises are original. Standard
  synthesis claims are stated in local wording and checked against the
  locators below.

## Source Metadata

| Key | Work | Metadata used in this chapter | Rights role |
| --- | --- | --- | --- |
| `abstract-algebra-repo-derived` | *Abstract Algebra Repo-Derived Source Notes*, Summa Mathematica maintainers, 2026 | Repository-owned source note fixture; license `repository-owned`; access date 2026-05-21 | conceptual spine |
| `judson-aata` | Thomas W. Judson, *Abstract Algebra: Theory and Applications*, Annual Edition 2020 | URL `https://aata.abstractalgebra.org/`; GFDL 1.2-or-later text; Ch. 3-11 for groups, kernels, quotients, and homomorphisms; Ch. 16-18 and Ch. 21-23 for rings, polynomial quotients, fields, finite fields, field extensions, and Galois groups | restricted boundary check in this book |
| `dummit-foote-abstract-algebra` | David S. Dummit and Richard M. Foote, *Abstract Algebra*, 3rd ed., Wiley, 2004 | ISBN `0-471-43334-9`; Part I Ch. 1-4 for groups, homomorphisms, quotients, and actions; Part II Ch. 7-9 for rings, ideals, polynomial rings, and quotient fields; Part III Ch. 10-12 for modules and PID structure; Part IV Ch. 13-14 for field extensions and Galois theory; Appendix II for categories and universal properties | restricted boundary check |
| `pinter-book-of-abstract-algebra` | Charles C. Pinter, *A Book of Abstract Algebra*, 2nd ed., Dover reissue, 2010 | ISBN-13 `978-0-486-47417-5`; ISBN-10 `0-486-47417-8`; Ch. 3-16 for groups, homomorphisms, kernels, and quotients; Ch. 17-28 for rings, quotient rings, polynomial rings, fields, and vector-space/module-adjacent pacing; Ch. 31-33 for Galois-theory entry pacing | restricted pedagogy check |

## Load-Bearing Coverage

| Topic | Chapter anchors | Source locator evidence | Notes |
| --- | --- | --- | --- |
| Integrated map from groups to rings to modules to fields/Galois theory to categories | `def:integrated-algebra-map`, synthesis table | Judson Ch. 3-23; Dummit-Foote Parts I-IV and Appendix II; Pinter Ch. 3-33 | Chapter gives an explicit cross-layer table of objects, maps, kernels, quotients, actions/representations, and universal questions. |
| Kernels and quotients as recurring constructions | `def:recurring-algebraic-construction`, `thm:synthesis-verification-test` | Judson Ch. 10-11 and Ch. 16; Dummit-Foote Part I Ch. 3, Part II Ch. 7, Part III Ch. 10; Pinter Ch. 15-20 | Chapter distinguishes normal subgroups, ideals, and submodules before forming quotients. |
| Actions and representations | `def:representation-as-action`, `ex:galois-root-action-synthesis`, Exercise 4 | Dummit-Foote Part I Ch. 4 and Part IV Ch. 14; Judson Ch. 23; Pinter Ch. 32 | Chapter treats a group action as a homomorphism to a symmetric group and uses the Galois action on roots as the capstone representation example. |
| Universal-property synthesis | `thm:synthesis-verification-test`, `ex:quotient-field-module-universal`, `ex:pid-module-presentation-synthesis`, Exercises 2, 3, and 5 | Dummit-Foote Appendix II, Part II Ch. 7, and Part III Ch. 10; Judson Ch. 10-11; Pinter Ch. 15-20 and Ch. 28 | Chapter requires existence and uniqueness of induced maps or direct well-definedness after quotienting. |
| Polynomial quotient `K[x]/(f)` | `ex:quotient-field-module-universal`, Exercise 1, Exercise 3 | Judson Ch. 17 and Ch. 21; Dummit-Foote Part II Ch. 7 and Part IV Ch. 13; Pinter Ch. 23-28 | Example uses `Q[x]/(x^2-3)` and exercises use `F_3[x]/(x^2+1)` and the minimal-polynomial quotient theorem. |
| Galois group action on roots | `ex:galois-root-action-synthesis`, Exercise 4 | Judson Ch. 23; Dummit-Foote Part IV Ch. 14; Pinter Ch. 31-32 | Chapter uses the splitting field of `x^3-2`; exercise changes the polynomial to `x^3-5`. The Exercise 4 solution now gives the full capstone chain: Eisenstein irreducibility, degree count, generating automorphisms, faithful root action, subgroup index, and fixed field. |
| Modules over PIDs | `ex:pid-module-presentation-synthesis`, Exercise 5 | Dummit-Foote Part III Ch. 10-12; Pinter Ch. 28 | Chapter uses a `Z`-module presentation, Smith normal form, invariant factors, and quotient factorization. |
| Capstone exercises and complete solutions | `exercises.json`; chapter Capstone Exercises and Complete Solutions sections | Original exercises derived from chapter anchors and examples | Exercise set covers routine, conceptual, proof, synthesis, and error-diagnosis work and each exercise has a solution anchor. |

## Crossrefs And Figures

- Internal crossrefs target exported anchors in chapters 01, 03, 04, 05, 07,
  08, 09, 10, 12, 13, and 14.
- Knowledge-graph dependencies mirror the same earlier-chapter anchors plus
  local synthesis anchors.
- No sidecar figure is required. The integrated map table, worked examples,
  and expanded cubic-Galois capstone solution supply the deterministic display
  needed by this synthesis chapter.
