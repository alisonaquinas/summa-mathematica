# Book test report — `probability-statistics`

**Generated:** 2026-05-29T01:12:07+00:00

## Gate A (build/render)

### A:markdownlint — SKIP
> markdownlint-cli2 not available (npx probe failed); skipped

### A:validate_manifest — PASS

```
# Book manifest validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\probability-statistics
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
- book: C:\Users\aaqui\math-student-skills\summa-mathematica\probability-statistics
- mode: check

- OK    [distribution-shapes] svg: source OK (check mode)
- OK    [joint-transform] svg: source OK (check mode)
- OK    [bayesian-updating-flow] svg: source OK (check mode)

## Summary: 3 ok, 0 xfail, 0 error(s)
```

### A:latex — PASS

```
LaTeX balance: OK
```

### A:coverage_matrix — PASS

```
# Coverage matrix validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\probability-statistics
- issues: 0

All checks passed.
```

### A:exercises — PASS

```
# Exercise validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\probability-statistics
- issues: 0

All checks passed.
```

**Gate A result: PASS**

## Gate D (originality hard)

**Status: PASS**

```
## Tier A n-gram
# Originality report

**Book:** `probability-statistics`

**Result: PASS** — no n-gram matches found.

## Tier B examples
# Example originality report (Tier-B)

**Book:** `probability-statistics`

**Result: PASS** — no example signature overlaps found.
```

## Gate E (coverage)

**Status: PASS**

```
# Source coverage report

- book: probability-statistics
- issues: 0

| source | listed in book? | referenced by chapters | load-bearing covered? |
|--------|----------------|----------------------|----------------------|
| probability-statistics-repo-derived | yes | yes | yes |

All checks passed.
```

## Aquinas Style

**Status: PASS**

```
# Aquinas style validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\probability-statistics
- issues: 0

All checks passed.
```

## Replacement Audit

**Status: PASS**

```
# Replacement audit

- book: probability-statistics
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
