# Aquinas Style Scorecard

score: 17/20

- question form: asks how finite-precision arithmetic can be used without pretending computed values are exact
- objections: address recipe-first work, overtrust in printed digits, and treating error analysis as optional
- contrary section: ties computed numbers to finite representation and explicit error accounting
- main answer: adds unit roundoff, cancellation, roundoff propagation, and overflow/underflow scaling
- worked evidence: includes cancellation, rounded-pi, propagation, scaled norm, and truncation/roundoff tradeoff traces
- audit remediation: 2026-05-29 trace explicitly closes numeric propagation, roundoff scan, and overflow-scaling evidence
- replies: correctly reject digit claims unless scale and representation limits are named
- logical flow: exact target, format scale, dangerous operations, trace evidence, then interpretation
- voice: impersonal and restrained
- term control: distinguishes machine epsilon, unit roundoff, cancellation, overflow, underflow, truncation, and roundoff
- residual risk: still uses a toy decimal model rather than a full IEEE-754 subnormal/rounding-mode audit
