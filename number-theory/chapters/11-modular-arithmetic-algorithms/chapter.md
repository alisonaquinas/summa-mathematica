---
title: Modular Arithmetic Algorithms
status: tested
sources:
  - number-theory-repo-derived section 1
kg_deps:
  def:number-theory-modular-arithmetic-algorithms: []
  def:number-theory-binary-exponentiation:
    - def:number-theory-modular-arithmetic-algorithms
  def:number-theory-probable-prime-test:
    - def:number-theory-binary-exponentiation
  def:number-theory-algorithmic-hardness:
    - def:number-theory-probable-prime-test
  thm:number-theory-modular-arithmetic-algorithms-test:
    - def:number-theory-binary-exponentiation
  thm:number-theory-extended-euclid:
    - def:number-theory-modular-arithmetic-algorithms
  thm:number-theory-crt-algorithm:
    - def:number-theory-modular-arithmetic-algorithms
exports:
  - def:number-theory-modular-arithmetic-algorithms
  - def:number-theory-binary-exponentiation
  - def:number-theory-probable-prime-test
  - def:number-theory-algorithmic-hardness
  - thm:number-theory-modular-arithmetic-algorithms-test
  - thm:number-theory-extended-euclid
  - thm:number-theory-crt-algorithm
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Which algorithms make modular arithmetic computable at scale?

## Objections

One objection says modular algorithms are just calculator shortcuts. Another says primality, factoring, and discrete logarithms are the same kind of problem. A third says complexity can be ignored in a first pass.

## On The Contrary

Efficient modular arithmetic preserves invariants: gcd, residue, exponent, witness condition, and runtime.

## Main Answer

> [!def] Modular Arithmetic Algorithms {#def:number-theory-modular-arithmetic-algorithms}
> Core algorithms include extended Euclid, modular inverse computation, binary exponentiation, constructive CRT, probable-prime testing, factoring methods, and discrete-log algorithms.

> [!def] Binary Exponentiation {#def:number-theory-binary-exponentiation}
> Binary exponentiation computes `a^e mod n` by scanning the bits of `e`, repeatedly squaring the base and multiplying into an accumulator when a bit is `1`.

> [!def] Probable-Prime Witness {#def:number-theory-probable-prime-test}
> A probable-prime test searches for evidence that a number is composite. In Miller-Rabin, a base is a witness when the square chain violates the pattern forced by an odd prime.

> [!def] Algorithmic Hardness Separation {#def:number-theory-algorithmic-hardness}
> Primality testing asks whether `n` is prime; factoring asks for nontrivial factors; discrete logarithm asks for `x` from `g^x=h`. These have different known algorithms and security roles.

> [!thm] Modular Algorithm Toolkit {#thm:number-theory-modular-arithmetic-algorithms-test}
> Extended Euclid computes gcd and Bezout coefficients in logarithmic division count; binary exponentiation computes `a^e mod n` with `O(log e)` modular multiplications; CRT combines compatible coprime moduli with inverses.
> [!proof]
> Euclid strictly reduces remainders. Binary exponentiation follows exponent bits and preserves the invariant that processed bits have been folded into the accumulator. CRT basis terms are built to be `1` modulo one modulus and `0` modulo the others.

> [!thm] Extended Euclid Inverse Criterion {#thm:number-theory-extended-euclid}
> `a` has an inverse modulo `n` exactly when `gcd(a,n)=1`; any Bezout coefficient `x` in `ax+ny=1` is such an inverse.

> [!thm] Constructive CRT {#thm:number-theory-crt-algorithm}
> For pairwise coprime moduli `m_i`, the solution modulo `M=prod m_i` is the sum of `a_i M_i y_i`, where `M_i=M/m_i` and `M_i y_i == 1 (mod m_i)`.

Pseudocode for square-and-multiply:

```text
result := 1
base := a mod n
while e > 0:
    if e is odd: result := result * base mod n
    base := base * base mod n
    e := floor(e/2)
return result
```

## Worked Examples

> [!example] Routine computation {ex:11-modular-arithmetic-algorithms-routine}
> **Problem.** Find `37^{-1} mod 101`.
>
> **Setup.** Use extended Euclid.
>
> **Steps.**
>
> 1. Euclid gives `101=2*37+27`, `37=1*27+10`, `27=2*10+7`, `10=1*7+3`, `7=2*3+1`.
> 2. Back substitution gives `1=11*101-30*37`.
> 3. Thus `37*(-30) == 1 (mod 101)`.
>
> **Answer.** The inverse is `71`.
>
> **Check.** `37*71 == 1 (mod 101)`.

> [!example] Conceptual boundary {ex:11-modular-arithmetic-algorithms-boundary}
> **Problem.** Why does `21` have no inverse modulo `35`?
>
> **Setup.** Test the gcd before attempting extended-Euclid output as an inverse.
>
> **Steps.**
>
> 1. `gcd(21,35)=7`.
> 2. An inverse would imply `21x == 1 (mod 35)`.
> 3. The left side is divisible by `7` modulo `35`, while `1` is not.
>
> **Answer.** No inverse exists because `21` is not a unit modulo `35`.
>
> **Check.** Algorithm first, but hypothesis first too.

> [!example] Source-backed continuation {ex:11-modular-arithmetic-algorithms-continuation}
> **Problem.** Compute `5^117 mod 19` with a binary trace.
>
> **Setup.** `117` in binary is `1110101_2`.
>
> **Steps.**
>
> 1. Squares: `5^2 == 6`, `5^4 == 17`, `5^8 == 4`, `5^16 == 16`, `5^32 == 9`, `5^64 == 5` modulo `19`.
> 2. Use exponents `64+32+16+4+1`.
> 3. Product `5*9*16*17*5 == 1 (mod 19)`.
>
> **Answer.** `5^117 == 1 (mod 19)`.
>
> **Source route.** Elementary modular computation routes to the NTIC source cluster; DLP, EC scalar multiplication, and attack algorithms route to the Washington and Silverman elliptic-curve files.

## Visible Practice Flow

1. `exr:11-modular-arithmetic-algorithms-routine`: compute a modular inverse.
2. `exr:11-modular-arithmetic-algorithms-conceptual`: explain why a nonunit has no inverse.
3. `exr:11-modular-arithmetic-algorithms-derivation`: trace binary exponentiation.
4. `exr:11-modular-arithmetic-algorithms-synthesis`: combine congruences with CRT.
5. `exr:11-modular-arithmetic-algorithms-error-diagnosis`: distinguish primality testing from factoring.

## Working Method

1. Identify the computational task: inverse, power, CRT, primality, factorization, or logarithm.
2. State the invariant and complexity variable.
3. Use pseudocode with reductions after each multiplication.
4. Verify by direct congruence, gcd condition, CRT residues, witness condition, or runtime bound.

## Common Failure Mode

Do not infer "easy to test prime" means "easy to factor." Those are different tasks.

## Replies

To the first objection: algorithms are proofs with resource bounds. To the second: primality, factoring, and DLP separate by input/output and known methods. To the third: complexity is part of the mathematical claim when numbers are large.
