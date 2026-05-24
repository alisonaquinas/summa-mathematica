# Book test report — `abstract-algebra`

**Generated:** 2026-05-24T22:48:12+00:00

## Gate A (build/render)

### A:markdownlint — SKIP
> markdownlint-cli2 not available (npx probe failed); skipped

### A:validate_manifest — PASS

```
# Book manifest validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\abstract-algebra
- issues: 0

All checks passed.
```

### A:lint_cross_refs — PASS

```
lint_cross_refs: all checks passed
```

### A:build_figures — PASS

```
# build_figures
- book: C:\Users\aaqui\math-student-skills\summa-mathematica\abstract-algebra
- mode: check


## Summary: 0 ok, 0 xfail, 0 error(s)
```

### A:latex — PASS

```
LaTeX balance: OK
```

### A:coverage_matrix — PASS

```
# Coverage matrix validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\abstract-algebra
- issues: 0

All checks passed.
```

### A:exercises — PASS

```
# Exercise validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\abstract-algebra
- issues: 0

All checks passed.
```

**Gate A result: PASS**

## Gate D (originality hard)

**Status: PASS**

```
## Tier A n-gram
# Originality report

**Book:** `abstract-algebra`

## Warnings

- WARNING: source-judson-aata has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\abstract-algebra\text\judson-aata.txt, skipping
- WARNING: source-dummit-foote-abstract-algebra has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\abstract-algebra\text\dummit-foote-abstract-algebra.txt, skipping
- WARNING: source-pinter-book-of-abstract-algebra has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\abstract-algebra\text\pinter-book-of-abstract-algebra.txt, skipping
- WARNING: source-sagemath-docs has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\text\sagemath-docs.txt, skipping

**Result: PASS** — no n-gram matches found.

WARNING: source-judson-aata has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\abstract-algebra\text\judson-aata.txt, skipping
WARNING: source-dummit-foote-abstract-algebra has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\abstract-algebra\text\dummit-foote-abstract-algebra.txt, skipping
WARNING: source-pinter-book-of-abstract-algebra has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\abstract-algebra\text\pinter-book-of-abstract-algebra.txt, skipping
WARNING: source-sagemath-docs has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\text\sagemath-docs.txt, skipping

## Tier B examples
# Example originality report (Tier-B)

**Book:** `abstract-algebra`

## Cache warnings

- WARNING: no example cache for judson-aata
- WARNING: no example cache for dummit-foote-abstract-algebra
- WARNING: no example cache for pinter-book-of-abstract-algebra
- WARNING: no example cache for sagemath-docs

**Result: WARN** — 0 overlap(s), 4 missing cache(s).  Tier-B requires review when enabled.

WARNING: no example cache for judson-aata
WARNING: no example cache for dummit-foote-abstract-algebra
WARNING: no example cache for pinter-book-of-abstract-algebra
WARNING: no example cache for sagemath-docs
```

## Gate E (coverage)

**Status: PASS**

```
# Source coverage report

- book: abstract-algebra
- issues: 0

| source | listed in book? | referenced by chapters | load-bearing covered? |
|--------|----------------|----------------------|----------------------|
| judson-aata | yes | yes | n/a |
| dummit-foote-abstract-algebra | yes | yes | n/a |
| pinter-book-of-abstract-algebra | yes | yes | n/a |
| abstract-algebra-repo-derived | yes | yes | n/a |
| sagemath-docs | yes | yes | n/a |

## Warnings
- WARNING: could not resolve family for source 'sagemath-docs'; skipping load-bearing check
- WARNING: no source-notes file found for family 'summa-abstract-algebra' (expected summa-abstract-algebra-source-notes.md); skipping load-bearing check

All checks passed.

WARNING: could not resolve family for source 'sagemath-docs'; skipping load-bearing check
WARNING: no source-notes file found for family 'summa-abstract-algebra' (expected summa-abstract-algebra-source-notes.md); skipping load-bearing check
```

## Aquinas Style

**Status: PASS**

```
# Aquinas style validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\abstract-algebra
- issues: 0

All checks passed.
```

## Replacement Audit

**Status: PASS**

```
# Replacement audit

- book: abstract-algebra
- issues: 0

All replacement audit checks passed.
```

## Summary

| Gate | Result |
|------|--------|
| A (build/render) | PASS |
| D (originality hard) | PASS |
| E (coverage) | PASS |
| Aquinas style | PASS |
| Replacement audit | PASS |

**Overall: all gates pass**
