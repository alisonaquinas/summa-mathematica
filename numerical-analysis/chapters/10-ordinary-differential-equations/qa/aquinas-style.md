# Aquinas Style Scorecard

score: 17/20

- question form: asks how to advance an IVP while tracking accuracy and stability
- objections: challenge method-name recipes, local-error-only trust, and omitted stability analysis
- contrary section: connects model, local update, global error, and stability restriction
- main answer: includes explicit Euler, RK methods, stiffness, embedded estimates, implicit steps, and stability regions
- worked evidence: includes Euler/RK4 comparison, embedded reject/accept table, backward-Euler amplification, and stability-region step table
- audit remediation: 2026-05-29 trace explicitly closes solver-step, adaptive tolerance, and explicit/implicit stability evidence
- replies: correctly identify stiffness when stability forces smaller steps than accuracy alone
- logical flow: IVP target, local method, local/global error, stability restriction, adaptivity, then implicit/stiffness response
- voice: impersonal and restrained
- term control: keeps LTE/GTE, embedded error, implicit solve, amplification factor, stability region, and stiffness distinct
- residual risk: nonlinear implicit solves are framed through `G(y)=0`; only scalar amplification arithmetic is fully traced
