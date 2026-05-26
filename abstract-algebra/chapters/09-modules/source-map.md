# Source Map

## Source Discipline

- Clean-room drafting spine: `abstract-algebra-repo-derived`.
- External sources are used as boundary checks and locator evidence only.
- No external textbook prose was copied. Definitions, proofs, examples, and
  exercises are written in original chapter language with standard hypotheses
  made explicit.
- Restricted references are not used as conceptual spines.

## Source Metadata

| Key | Work | Metadata used in this chapter | Rights role |
| --- | --- | --- | --- |
| `abstract-algebra-repo-derived` | *Abstract Algebra Repo-Derived Source Notes*, Summa Mathematica maintainers, 2026 | Repository-owned source note fixture; license `repository-owned`; access date 2026-05-21 | conceptual spine |
| `dummit-foote-abstract-algebra` | David S. Dummit and Richard M. Foote, *Abstract Algebra*, 3rd ed., Wiley, 2004 | ISBN `0-471-43334-9`; Part III Ch. 10-12 used for module axioms, submodules, quotient modules, homomorphisms, free modules, exact sequences, tensor products, and PID structure theorem hypotheses | restricted boundary check |
| `judson-aata` | Thomas W. Judson, *Abstract Algebra: Theory and Applications*, Annual Edition 2020 | URL `https://aata.abstractalgebra.org/`; GFDL 1.2-or-later text; Ch. 20 used for vector-space specialization and basis pacing | restricted boundary check in this book |
| `pinter-book-of-abstract-algebra` | Charles C. Pinter, *A Book of Abstract Algebra*, 2nd ed., Dover reissue, 2010 | ISBN-13 `978-0-486-47417-5`; ISBN-10 `0-486-47417-8`; Ch. 28 used for vector-space specialization and first-contact pacing | restricted pedagogy check |

## Load-Bearing Coverage

| Topic | Chapter anchors | Source locator evidence | Notes |
| --- | --- | --- | --- |
| Module axioms and scalar action | `def:left-module`, `def:abstract-algebra-modules`, Exercises 1 and 8 | Dummit-Foote Part III Ch. 10 | Chapter states the abelian-group structure, scalar action, distributive laws, associativity of scalar action, and unit axiom. |
| Modules versus vector spaces | `def:left-module`, `def:module-examples`, `ex:vector-space-as-module`, Exercise 5 | Dummit-Foote Part III Ch. 10; Judson Ch. 20; Pinter Ch. 28 | Chapter distinguishes field scalars from general ring scalars and warns that generated modules need not be free. |
| `Z`-modules and abelian groups | `def:module-examples`, `ex:z-module-abelian-group`, Exercises 1, 3, 4, 6, 7 | Dummit-Foote Part III Ch. 10 | Chapter names base ring `Z` and uses abelian groups, torsion, kernels, quotients, exactness, and tensor products over `Z`. |
| Ideals as modules | `def:module-examples`, `ex:ideal-as-module`, Exercises 1 and 9 | Dummit-Foote Part III Ch. 10; ring/ideal background from Ch. 7 | Chapter treats ideals as submodules of the regular module over the same ring and names `Z` and `Q[x]` as base rings in examples. |
| Submodules and criterion | `def:submodule`, `thm:submodule-criterion`, Exercises 2 and 8 | Dummit-Foote Part III Ch. 10 | Criterion is proved from nonempty set, addition closure, scalar closure, zero via `0_R`, and inverses via `-1_R`. |
| Quotient modules | `def:quotient-module`, `ex:quotient-z-module`, Exercise 3 | Dummit-Foote Part III Ch. 10 | Chapter checks scalar well-definedness for quotient modules. |
| Homomorphisms, kernels, images, first isomorphism theorem | `def:module-homomorphism`, `thm:kernel-image-submodules`, `thm:first-isomorphism-theorem-modules`, `ex:module-hom-z-to-z6`, Exercise 4 | Dummit-Foote Part III Ch. 10 | Chapter proves kernel/image submodule results and first isomorphism theorem in module language. |
| Free modules and basis cautions | `def:free-module-basis`, Exercise 5 | Dummit-Foote Part III Ch. 10; Judson Ch. 20; Pinter Ch. 28 | Chapter gives `Q^3` as a free module and contrasts generated torsion `Z/6Z` with free `Z^2`. |
| Projective modules and splitting | `def:projective-module`, `thm:projective-lifting-splitting-test`, `ex:projective-lifting-z`, Exercise 13 | Dummit-Foote Part III Ch. 10 | Chapter defines projective modules by lifting across surjections, proves the lifting/splitting equivalence at first-course depth, and gives an explicit free-module lift. |
| Exact sequences | `def:exact-sequence`, `ex:short-exact-z-four`, Exercises 6 and 9 | Dummit-Foote Part III Ch. 10 | Examples check image equals next kernel and include injectivity/surjectivity for short exact sequences. |
| Tensor product introduction | `def:tensor-product-intro`, `ex:tensor-z-two-z-three`, Exercise 7 | Dummit-Foote Part III Ch. 10 | Chapter states bilinearity relations and the universal property, restricted to commutative base rings for the introductory left-module treatment. |
| PID structure theorem hypothesis | `thm:pid-structure-theorem-hypothesis`, Exercise 12 | Dummit-Foote Part III Ch. 12 | Chapter states the PID hypothesis explicitly and diagnoses misuse over `Z[x]`. |
| PID structure theorem forms | `thm:pid-structure-theorem` | Dummit-Foote Part III Ch. 12 | Chapter states invariant-factor and elementary-divisor forms, uniqueness up to associates, and the finitely generated abelian group specialization. |
| Smith normal form presentations | `thm:smith-normal-form-modules`, `thm:smith-row-column-workflow`, `ex:smith-z-presentation`, `ex:smith-row-column-workflow`, Exercises 10 and 14 | Dummit-Foote Part III Ch. 12 | Chapter teaches diagonalization by invertible row/column operations over a PID, including an explicit non-diagonal integer relation matrix. |
| `F[x]`-module canonical-form bridge | `def:fx-module-linear-operator`, `def:rational-canonical-form-bridge`, `ex:fx-module-jordan-bridge`, `ex:rational-canonical-invariant-factors`, Exercises 11 and 15 | Dummit-Foote Part III Ch. 12 plus polynomial PID result from Ch. 8 | Chapter explains how a linear operator makes a vector space into an `F[x]`-module, with invariant factors giving rational canonical form and elementary divisors giving Jordan data when polynomials split. |
| Chapter-level verification test | `thm:abstract-algebra-modules-test` | Repo-derived source plus Dummit-Foote Part III Ch. 10-12 | Test requires base ring, module/submodule/homomorphism data, closure or exactness, and theorem hypotheses. |

## Crossrefs And Figures

- Internal crossrefs target `06-rings#def:ring-with-identity`,
  `07-ideals-and-quotients#def:ideal`, and
  `08-polynomial-rings#thm:fx-euclidean-pid`.
- No figure is required. Module structure, quotient, exactness, and tensor
  product checks are handled by anchored worked examples and complete exercise
  solutions.
