# Source Map

## Source Discipline

- Clean-room drafting spine: `abstract-algebra-repo-derived`.
- External sources are locator evidence and boundary checks. Restricted
  references were not used as prose sources.
- Chapter statements, examples, proofs, and exercises are original. Standard
  definitions are expressed in local wording with hypotheses made explicit.

## Source Metadata

| Key | Work | Metadata used in this chapter | Rights role |
| --- | --- | --- | --- |
| `abstract-algebra-repo-derived` | *Abstract Algebra Repo-Derived Source Notes*, Summa Mathematica maintainers, 2026 | Repository-owned source note fixture; license `repository-owned`; access date 2026-05-21 | conceptual spine |
| `dummit-foote-abstract-algebra` | David S. Dummit and Richard M. Foote, *Abstract Algebra*, 3rd ed., Wiley, 2004 | ISBN `0-471-43334-9`; Appendix II for categories, functors, universal-property framing, and adjunction language; Part I Ch. 6 for free groups; Part II Ch. 7 for quotient rings; Part III Ch. 10 for free modules and tensor products | restricted boundary check |
| `judson-aata` | Thomas W. Judson, *Abstract Algebra: Theory and Applications*, Annual Edition 2020 | URL `https://aata.abstractalgebra.org/`; GFDL 1.2-or-later text; Ch. 10-11 for quotient groups and homomorphism theorem pacing; Ch. 20 for vector-space/free-module-adjacent pacing | restricted boundary check in this book |
| `pinter-book-of-abstract-algebra` | Charles C. Pinter, *A Book of Abstract Algebra*, 2nd ed., Dover reissue, 2010 | ISBN-13 `978-0-486-47417-5`; ISBN-10 `0-486-47417-8`; Ch. 12-16 for homomorphisms and quotient groups; Ch. 18-20 for ring homomorphisms and quotient rings; Ch. 28 for vector-space pacing | restricted pedagogy check |

## Load-Bearing Coverage

| Topic | Chapter anchors | Source locator evidence | Notes |
| --- | --- | --- | --- |
| Universal-property template and factorization language | `def:universal-property`, `thm:abstract-algebra-universal-properties-test` | Dummit-Foote Appendix II | Chapter states category, structure maps, competing data, existence, diagram equations, and uniqueness. |
| Uniqueness up to unique isomorphism | `thm:unique-isomorphism-principle`, Exercise 8 | Dummit-Foote Appendix II | Proof uses the universal property twice and verifies inverse composites by uniqueness. |
| Products | `def:product`, `ex:product-zmod-projections`, Exercise 1 | Dummit-Foote Appendix II | Chapter includes projection equations, an explicit group product factor map, and a direction-check diagram contrasting maps into products with maps out of coproducts. |
| Coproducts | `def:coproduct`, `ex:module-coproduct-direct-sum`, Exercise 2 | Dummit-Foote Appendix II; Dummit-Foote Part III Ch. 10 | Chapter states injection equations, module direct-sum coproduct, group free-product locator, and the same direction-check diagram. |
| Limits and colimits | `def:limits-colimits`, `def:equalizer-pullback`, `def:pushout-coequalizer` | Dummit-Foote Appendix II | Chapter frames products/equalizers/pullbacks as limits and coproducts/coequalizers/pushouts as colimits. |
| Equalizers and pullbacks | `def:equalizer-pullback`, `ex:equalizer-kernel-like`, Exercise 11 | Dummit-Foote Appendix II | Chapter gives an equalizer computation in `Grp` and explains the kernel-like special case. |
| Pushouts and coequalizers | `def:pushout-coequalizer`, `ex:pushout-amalgamated-modules`, Exercise 12 | Dummit-Foote Appendix II; module quotient background from Ch. 09 | Chapter constructs pushouts in `Z-Mod` as quotients of direct sums by gluing relations. |
| Quotient group universal property | `thm:quotient-group-universal-property`, `ex:quotient-group-factor-map`, Exercise 3 | Judson Ch. 10-11; Pinter Ch. 15-16; Dummit-Foote Part I Ch. 3 | Chapter proves well-definedness and unique factorization through `G/N`. |
| Quotient ring universal property | `thm:quotient-ring-universal-property`, `ex:quotient-ring-factor-map`, Exercise 4 | Dummit-Foote Part II Ch. 7; Pinter Ch. 18-20 | Chapter proves well-definedness and unique factorization through `R/I`. |
| Free modules | `def:free-object`, `thm:free-module-universal-property`, `ex:free-module-extension`, Exercise 5 | Dummit-Foote Part III Ch. 10; Judson Ch. 20; Pinter Ch. 28 | Chapter gives finitely supported construction and a fresh `Z^2 -> Z/9Z` exercise. |
| Free groups | `def:free-object`, `thm:free-group-universal-property`, `ex:free-group-extension`, Exercises 6 and 9 | Dummit-Foote Part I Ch. 6 | Chapter states the set-map extension property and uses a quotient of a free group for synthesis. |
| Tensor product universal property | `thm:tensor-product-universal-property`, `ex:tensor-factor-map`, Exercise 7 | Dummit-Foote Part III Ch. 10; module bridge from Ch. 09 | Chapter states the bilinear-to-linear factorization and gives explicit induced maps. |
| Adjunction introduction | `def:adjunction`, Exercise 13 | Dummit-Foote Appendix II; Dummit-Foote Part III Ch. 10 | Chapter introduces natural Hom-set bijections for free-forgetful examples and tensor-Hom framing. |
| Yoneda orientation | `def:yoneda-preview`, Exercise 13 | Dummit-Foote Appendix II and category source notes | Chapter marks Yoneda as conceptual preview: objects are determined by complete incoming or outgoing Hom-functor behavior. |
| Exercises and complete solutions | `exercises.json`; chapter Exercises and Solutions sections | Original exercises derived from chapter anchors and examples | Exercise set covers routine, conceptual, proof, synthesis, and error-diagnosis work. |

## Crossrefs And Figures

- Internal crossrefs target exported anchors in chapters 04, 07, 09, and 13.
- Knowledge-graph dependencies target the same earlier chapter anchors plus
  local universal-property anchors.
- No sidecar figure is required. Products, coproducts, quotients, tensor
  products, and adjunctions are represented by LaTeX diagrams and explicit
  factor-map formulas in `chapter.md`; the product/coproduct direction check
  is now included directly in the chapter prose.
