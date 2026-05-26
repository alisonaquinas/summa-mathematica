# Aquinas Style Scorecard

score: 18/20

- question form: asks how a numerical solution of `Ax=b` should be computed and interpreted
- objections: separates recipe-only thinking, residual overconfidence, and error-analysis neglect
- contrary section: tied to pivot growth, conditioning, residuals, and backward/forward interpretation
- main answer: definitions cover direct factorization, pivoting, iterative residuals, and preconditioning
- replies: explain why solver output needs hypotheses and verification evidence
- logical flow: target -> row operations/factorization -> iteration -> residual and conditioning checks
- voice: restrained, computational, and source-aware
- term control: `PA=LU`, Cholesky, CG, residual history, and preconditioner are used consistently
- revision note: strengthened with pivoting arithmetic, Jacobi residual history, and sparse SPD solver-choice examples
- remaining limitation: does not attempt a full Krylov convergence theorem
