# Source Map

## Load-Bearing Sources

| Key | Role | Rights class | Use |
|---|---|---|---|
| `number-theory-repo-derived` | conceptual-spine | repo-derived | Supplies the repository-owned scope intent for the Number Theory book and the `Primes` chapter. |

## Non-Source Repo Artifacts Consulted

| Artifact | Use |
|---|---|
| `summa-mathematica/number-theory/chapters/01-divisibility/chapter.md` | Local style, proof depth, sidecar structure, and dependency vocabulary. |
| `summa-mathematica/number-theory/coverage-matrix.yaml` | Book topic accounting and target anchor registration. |
| `obsidian-llm-wiki/audits/number-theory/chapters/03-primes.md` | Audit failure statement and acceptance criteria. |

## Fact Inventory

| Topic | Chapter treatment | Evidence anchors |
|---|---|---|
| Prime and composite definitions | Defines primes as positive integers greater than `1` with only two positive divisors; separates composites and units. | `def:number-theory-prime`, `def:number-theory-composite` |
| Prime divisor existence | Proves every integer greater than `1` has a prime divisor by decreasing proper factors. | `thm:number-theory-prime-divisor-exists` |
| Infinitely many primes | Gives Euclid's finite-list contradiction proof and warns that product-plus-one need not itself be prime. | `thm:number-theory-infinitely-many-primes`, `ex:euclid-new-prime` |
| Prime factorization | Defines prime factorization and proves existence and uniqueness using induction and Euclid's lemma. | `def:number-theory-prime-factorization`, `thm:number-theory-fundamental-theorem-arithmetic` |
| Factoring examples | Factors `924`; exercises factor `1386`, `1848`, and `756`. | `ex:factor-924`, `exr:factor-1386`, `exr:factor-gcd-divisibility-synthesis` |
| Gcd and lcm applications | Computes gcd/lcm by minimum and maximum prime exponents. | `thm:number-theory-gcd-lcm-prime-exponents`, `ex:prime-exponent-gcd-lcm` |
| Basic distribution orientation | Introduces `pi(x)`, infinitude as unbounded growth, and modulo `6` candidate filters with counterexamples. | `def:number-theory-prime-counting-function`, `ex:mod-six-candidates` |
| Proof exercises | Exercises require prime divisor proof, Euclid proof, FTA uniqueness explanation, and square criterion by exponents. | `exr:prime-divisor-exists`, `exr:euclid-five-primes`, `exr:uniqueness-factorization-brief`, `exr:square-divisibility-exponents` |

## Clean-Room Note

The chapter was drafted in original prose from repository-owned scope notes and
local Summa patterns. External textbook prose was not used. Classical theorem
statements are standard mathematical facts; the exposition, examples,
exercise numerics, and proof wording are original to this remediation pass.
