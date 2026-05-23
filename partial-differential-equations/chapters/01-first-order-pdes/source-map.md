# Source Map

## Source Use

- Clean-room source: `partial-differential-equations-repo-derived`.
- Rights class: `repo-derived`, repository-owned.
- Bibliography metadata: `summa-mathematica/partial-differential-equations/bibliography.yaml`.
- Normalized source note: `sources/summa-partial-differential-equations/text/partial-differential-equations-repo-derived.txt`.
- Drafting aids used as non-source repo artifacts: `Skills/lagrange-linear-pde-guide/`
  and `Skills/nonlinear-pde-first-order-guide/`.
- Raw external textbook prose was not used for drafting.

## Load-Bearing Claims

| Chapter material | Support role | Evidence target |
|---|---|---|
| First-order PDE notation \(F(x,y,z,p,q)=0\) and classification into linear, quasilinear, and nonlinear cases | Repo-derived scope plus internal PDE skill terminology | `def:first-order-pde` |
| Characteristic curves and ODE system \(dx/ds=P\), \(dy/ds=Q\), \(dz/ds=R\) | Internal Lagrange/characteristic workflow | `def:characteristic-curve`, `ex:transport-characteristics` |
| Lagrange auxiliary equations `dx/P = dy/Q = dz/R` | Internal Lagrange workflow | `def:lagrange-auxiliary-equations` |
| Two independent first integrals and general solution `phi(u,v)=0` | Internal Lagrange workflow | `thm:lagrange-characteristic-solution-test`, `ex:lagrange-two-integrals` |
| Complete, general, singular, and particular integrals for nonlinear first-order PDEs | Internal nonlinear PDE workflow | `def:nonlinear-integrals` |
| Charpit auxiliary equations and method boundary | Internal nonlinear PDE workflow | `thm:charpit-equations` |
| Nonlinear Clairaut example and verification | Clean-room constructed example | `ex:clairaut-nonlinear-integral` |

## Originality Notes

The examples use simple constructed equations chosen for transparent
verification:

- \(z_x+z_y=0\) with sinusoidal initial data for characteristics.
- \(xp+yq=z\) for Lagrange first integrals \(y/x\) and \(z/x\).
- \(z=xp+yq+p^2+q^2\) for nonlinear Clairaut complete and singular integrals.

These examples are short enough to audit algebraically and are not copied from
external source prose.
