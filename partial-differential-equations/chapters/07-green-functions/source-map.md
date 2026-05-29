# Source Map

- Clean-room source: `partial-differential-equations-repo-derived`.
- Boundary/reference alignment: Ivrii is used only to check Green-function, distribution, and symmetry scope. Raisinghania is a boundary check for classical kernel placement. Neither is used as drafting source.
- Legal boundary: no external prose, examples, tables, or exercises are copied or normalized. Interval, image-source, and free-space kernel examples are repository-owned computations.
- Load-bearing topics:
  - operator/domain/boundary dependence
  - continuity and jump conditions, including explicit derivative-jump computations
  - self-adjoint symmetry check
  - free-space versus bounded-domain kernels

| Chapter anchor | Clean-room source lane | Teaching artifact |
| --- | --- | --- |
| `def:partial-differential-equations-green-functions` | §7 operator/domain/boundary dependence | definition requires operator, domain, boundary condition |
| `def:green-jump-condition`, `thm:partial-differential-equations-green-functions-test` | §7 continuity and jump conditions | interval Dirichlet kernel derivation |
| `ex:green-jump-computation` | §7 continuity and jump conditions | two-piece linear construction and jump-sign check |
| `thm:green-self-adjoint-symmetry` | §7 symmetry | Green-identity proof |
| `ex:green-interval-dirichlet` | §7 bounded-domain kernels | solution of `-u''=1` on `(0,1)` |
| `def:green-boundary-correction`, `ex:green-half-line-image` | §7 boundary correction | image-source Dirichlet kernel |
| `def:green-free-space-fundamental-solution`, `ex:green-free-space-poisson` | §7 free-space comparison | `R^3` Poisson kernel boundary warning |

- Rights status: repository-owned synthesis; external PDFs remain boundary references, not normalized drafting caches.
