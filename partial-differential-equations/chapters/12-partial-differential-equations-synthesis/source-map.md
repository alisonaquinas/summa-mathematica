# Source Map

- Clean-room source: `partial-differential-equations-repo-derived`.
- Boundary/reference alignment: Raisinghania Parts II-IV are used only to check classical constant-coefficient, canonical-form, transform, and coordinate-BVP scope. Ivrii is used only to check eigenvalue/spectrum and weak/Green route boundaries. Neither is used as drafting source.
- Legal boundary: no external prose, examples, tables, or exercises are copied or normalized. All routing cases are repository-owned synthesis.
- Load-bearing topics:
  - method selection across PDE type
  - constant-coefficient operator and canonical-form handoff
  - Laplace/Fourier transform applications
  - coordinate BVPs with Bessel/Legendre and eigenvalue/spectrum routing

| Chapter anchor | Clean-room source lane | Teaching artifact |
| --- | --- | --- |
| `def:synthesis-method-selection`, `ex:synthesis-method-table` | §12 method selection | decision table and verification column |
| `def:constant-coefficient-handoff`, `ex:synthesis-operator-canonical-transform` | §12 constant-coefficient handoff | operator example `(D_x-D_y)u=e^x` |
| `def:canonical-form-handoff`, `ex:synthesis-operator-canonical-transform` | §12 canonical/Riemann/Monge handoff | hyperbolic canonical variables for `u_xx-u_yy=0` |
| `ex:synthesis-laplace-transform-bvp` | §12 Laplace-transform applications | half-line heat boundary forcing route |
| `def:special-function-bvp-routing`, `ex:synthesis-special-spectrum` | §12 coordinate BVPs with Bessel/Legendre routing | disk eigenvalue Bessel route |
| `def:spectrum-routing`, `ex:synthesis-special-spectrum` | §12 eigenvalue/spectrum routing | boundary-selected eigenvalues and mode checks |

- Rights status: repository-owned synthesis; external PDFs remain boundary references, not normalized drafting caches.
