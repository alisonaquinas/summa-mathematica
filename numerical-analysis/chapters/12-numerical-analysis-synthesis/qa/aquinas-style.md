# Aquinas Style Scorecard

score: 18/20

- question form: asks how to select an algorithm and verification plan for a new problem
- objections: covers recipe-only method selection, residual/plot overconfidence, and assuming library calls settle the mathematics
- contrary section: ties good practice to structure, data quality, cost, error tolerance, and failure modes
- main answer: definitions include workflow, verification-first practice, implementation boundary, PDE capstone workflow, and refinement protocol
- replies: separate mathematical assumptions from software execution
- logical flow: classify target -> choose method by assumptions -> derive heat capstone -> select solver -> refine and report limits
- voice: practical and restrained
- term control: CFL, sparse tridiagonal solve, finite difference, refinement, and HPC constraints are used consistently
- revision note: added a complete heat-equation capstone with explicit/implicit branches and solver/refinement checks
- remaining limitation: multidimensional PDE/HPC details remain continuation material, not full replacement coverage
