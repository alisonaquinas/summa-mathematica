# Source Map

## Source Discipline

- Clean-room drafting: chapter prose, examples, and exercises are original.
- External sources are locator evidence and boundary checks. No external
  textbook prose was copied.
- `abstract-algebra-repo-derived` supplies the repository-owned source role.
  The real-source locators below verify the load-bearing Galois-theory content.

## Source Metadata

| Key | Work | Metadata used in this chapter | Rights role |
| --- | --- | --- | --- |
| `abstract-algebra-repo-derived` | *Abstract Algebra Repo-Derived Source Notes*, Summa Mathematica maintainers, 2026 | Repository-owned source note fixture; license `repository-owned`; access date 2026-05-21 | conceptual spine fixture |
| `judson-aata` | Thomas W. Judson, *Abstract Algebra: Theory and Applications*, Annual Edition 2020 | URL `https://aata.abstractalgebra.org/`; GFDL 1.2-or-later text; Ch. 23.1 for field automorphisms and Ch. 23.2 for the Fundamental Theorem | restricted boundary check in this book |
| `dummit-foote-abstract-algebra` | David S. Dummit and Richard M. Foote, *Abstract Algebra*, 3rd ed., Wiley, 2004 | ISBN `0-471-43334-9`; Part IV Ch. 14.1 for Galois extensions and automorphism groups; Ch. 14.2 for the Fundamental Theorem and normal-subgroup criterion | restricted boundary check |
| `pinter-book-of-abstract-algebra` | Charles C. Pinter, *A Book of Abstract Algebra*, 2nd ed., Dover reissue, 2010 | ISBN-13 `978-0-486-47417-5`; ISBN-10 `0-486-47417-8`; Ch. 32 for field automorphisms, Galois groups, Galois correspondence, and the Fundamental Theorem | restricted pedagogy check |

## Load-Bearing Coverage

| Topic | Chapter anchors | Source locator evidence | Notes |
| --- | --- | --- | --- |
| Base-fixing automorphism group `Aut_K(L)` / `Gal(L/K)` | `def:galois-automorphism-group` | Judson Ch. 23.1; Dummit-Foote Part IV Ch. 14.1; Pinter Ch. 32 | Chapter makes the base field part of the data and requires pointwise fixing of `K`. |
| Fixed fields | `def:fixed-field`, Exercise 3 | Judson Ch. 23.1; Pinter Ch. 32; Dummit-Foote Part IV Ch. 14.2 | Chapter proves fixed elements form a field and that subgroup inclusion reverses fixed-field inclusion. |
| Finite Galois extension criterion | `def:galois-extension`, `thm:galois-order-degree` | Dummit-Foote Part IV Ch. 14.1; Pinter Ch. 32; Judson Ch. 23.1 | Chapter states finite Galois means separable plus normal and uses the group-order equals extension-degree criterion only after those hypotheses. |
| Fundamental Theorem of Galois Theory | `thm:fundamental-theorem-galois-theory`, `def:abstract-algebra-galois-correspondence` | Judson Ch. 23.2; Dummit-Foote Part IV Ch. 14.2; Pinter Ch. 32 | Statement includes finite Galois hypotheses, inverse maps, inclusion reversal, and degree formulas. |
| Normal subgroups and Galois intermediate fields | `prop:normal-subgroups-intermediate-galois`, Exercise 6 | Dummit-Foote Part IV Ch. 14.2; Pinter Ch. 32 | Chapter states `M=L^H` is Galois over `K` exactly when `H` is normal in `G`, with quotient group `G/H`. |
| Quadratic correspondence | `ex:quadratic-correspondence`, Exercise 1 | Judson Ch. 23.1-23.2; Pinter Ch. 32 | Original example uses `Q(sqrt(5))/Q`; exercise uses `Q(sqrt(11))/Q`. |
| Biquadratic correspondence | `ex:biquadratic-correspondence`, Exercises 2 and 6 | Dummit-Foote Part IV Ch. 14.2; Pinter Ch. 32 | Original example computes all fixed fields of `Q(sqrt(2),sqrt(3))/Q`; exercise changes radicals to `sqrt(2),sqrt(5)`. The chapter now includes a small subgroup/intermediate-field lattice display to make inclusion reversal visible. |
| Cyclotomic correspondence practice | Exercise 5 | Judson Ch. 23.3; Dummit-Foote Part IV Ch. 14.5; Pinter Ch. 32-33 | Exercise identifies the real quadratic fixed field `Q(zeta_5 + zeta_5^-1)=Q(sqrt(5))` inside `Q(zeta_5)`. |
| Non-Galois misuse warning | `ex:non-galois-cubic-warning`, Exercise 4 | Judson Ch. 23.1-23.2; Dummit-Foote Part IV Ch. 14.1-14.2; Pinter Ch. 31-32 | Chapter contrasts `Q(cuberoot(2))/Q` with its splitting field and refuses the automorphism-count equality for the nonnormal extension. |
| Chapter-level verification test | `thm:abstract-algebra-galois-correspondence-test` | Repo-derived source role plus the external locators above | Test requires finite Galois verification, automorphism group computation, fixed-field computation, inclusion reversal, and non-Galois guardrail. |

## Crossrefs And Figures

- Internal crossrefs target `03-homomorphisms#def:isomorphism-automorphism` and
  `11-field-extensions#def:abstract-algebra-field-extensions`.
- Knowledge-graph dependencies also target
  `11-field-extensions#def:field-extension`,
  `11-field-extensions#def:separable-extension`, and
  `11-field-extensions#def:normal-extension`.
- No sidecar figure is required. The biquadratic table and the added lattice
  display in `chapter.md` supply the deterministic correspondence display.
