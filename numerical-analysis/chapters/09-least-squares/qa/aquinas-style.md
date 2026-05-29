# Aquinas Style Scorecard

score: 17/20

- question form: asks how to approximate and interpret an overdetermined system
- objections: address normal-equation recipes, residual/plot overtrust, and missing sensitivity checks
- contrary section: states residual orthogonality rather than exact solution
- main answer: includes normal equations, QR least squares, SVD rank diagnostics, and scaling
- worked evidence: adds explicit thin-QR computation and singular-value rank/tolerance table
- audit remediation: 2026-05-29 diagnostic explicitly closes rank, scaling, residual, and solver-route reporting evidence
- replies: distinguish fit quality from coefficient reliability
- logical flow: least-squares target, residual orthogonality, stable QR solve, SVD rank diagnostic, then reporting discipline
- voice: impersonal and restrained
- term control: keeps residual orthogonality, normal equations, QR, SVD rank, scaling, and coefficient sensitivity distinct
- residual risk: SVD computation is diagnostic by singular values; a full hand SVD factorization is still omitted for length
