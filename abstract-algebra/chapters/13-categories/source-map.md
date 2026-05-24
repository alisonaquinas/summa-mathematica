# Source Map

## Source Discipline

- Clean-room drafting: chapter prose, examples, and exercises are original.
- External sources are locator evidence and boundary checks. No external
  textbook prose was copied.
- `abstract-algebra-repo-derived` supplies the repository-owned source role.
  The real-source locators below verify the load-bearing category-theory and
  algebra examples.

## Source Metadata

| Key | Work | Metadata used in this chapter | Rights role |
| --- | --- | --- | --- |
| `abstract-algebra-repo-derived` | *Abstract Algebra Repo-Derived Source Notes*, Summa Mathematica maintainers, 2026 | Repository-owned source note fixture; license `repository-owned`; access date 2026-05-21 | conceptual spine fixture |
| `dummit-foote-abstract-algebra` | David S. Dummit and Richard M. Foote, *Abstract Algebra*, 3rd ed., Wiley, 2004 | ISBN `0-471-43334-9`; Appendix II for categories, functors, and natural transformations; Ch. 5 for commutators and quotient groups; Part II Ch. 7 for rings; Part III Ch. 10 for modules | restricted boundary check |
| `judson-aata` | Thomas W. Judson, *Abstract Algebra: Theory and Applications*, Annual Edition 2020 | URL `https://aata.abstractalgebra.org/`; GFDL 1.2-or-later text; Ch. 3-12 for group homomorphism and quotient-group pacing; Ch. 16 for ring examples; Ch. 20 for vector-space/module-adjacent pacing | restricted boundary check in this book |
| `pinter-book-of-abstract-algebra` | Charles C. Pinter, *A Book of Abstract Algebra*, 2nd ed., Dover reissue, 2010 | ISBN-13 `978-0-486-47417-5`; ISBN-10 `0-486-47417-8`; Ch. 12-16 for homomorphisms and quotient groups; Ch. 17-22 for rings and fields; Ch. 28 for vector-space pacing | restricted pedagogy check |

## Load-Bearing Coverage

| Topic | Chapter anchors | Source locator evidence | Notes |
| --- | --- | --- | --- |
| Formal category definition: objects, morphisms, identities, composition, associativity, identity laws | `def:category`, `thm:abstract-algebra-categories-test` | Dummit-Foote Appendix II | Chapter states all category data and axioms explicitly before examples. |
| Algebraic categories `Grp`, `Ring`, `R-Mod` | `def:algebraic-categories`, `prop:algebraic-examples-are-categories`, `ex:grp-category-check`, Exercises 1-2 | Dummit-Foote Appendix II, Part II Ch. 7, Part III Ch. 10; Judson Ch. 3-16; Pinter Ch. 12-28 | Chapter checks identity and composition in `Grp`, `Ring`, and `R-Mod`. |
| Field caveats | `def:algebraic-categories`, Exercise 5 | Dummit-Foote Appendix II and Part II Ch. 7; Judson Ch. 16; Pinter Ch. 21-22 | Chapter states that fields form a category but do not inherit general ring quotient behavior. |
| Functor definition | `def:functor` | Dummit-Foote Appendix II | Chapter requires object and morphism action plus identity and composition preservation. |
| Forgetful functor `R-Mod -> Ab` | `prop:forgetful-and-unit-functors`, Exercise 2 | Dummit-Foote Appendix II and Part III Ch. 10 | Chapter proves identities and composition are preserved. |
| Unit-group functor `Ring -> Grp` | `prop:forgetful-and-unit-functors`, `ex:unit-group-functor`, Exercise 3 | Dummit-Foote Appendix II and Part II Ch. 7 | Chapter proves units map to units and checks functor laws. |
| Natural transformation definition and naturality squares | `def:natural-transformation`, `ex:double-dual-naturality`, `ex:abelianization-naturality`, Exercises 4 and 6 | Dummit-Foote Appendix II; Dummit-Foote Ch. 5 and Part III Ch. 10 | Chapter includes two concrete naturality-square examples with complete computations. |
| Chapter-level verification test | `thm:abstract-algebra-categories-test` | Repo-derived source role plus the external locators above | Test requires category, functoriality, and naturality checks before categorical language is accepted. |

## Crossrefs And Figures

- Internal crossrefs target exported anchors in chapters 03, 04, 06, 09, and 10.
- Knowledge-graph dependencies target the same local chapter anchors and exported
  anchors from those earlier chapters.
- No figure is required. Naturality squares are rendered as LaTeX arrays in the
  chapter, and no sidecar figure manifest is needed for this chapter.
