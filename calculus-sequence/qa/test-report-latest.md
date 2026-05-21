# Book test report — `calculus-sequence`

**Generated:** 2026-05-21T02:39:59+00:00

## Gate A (build/render)

### A:markdownlint — SKIP
> markdownlint-cli2 not available (npx probe failed); skipped

### A:validate_manifest — PASS

```
# Book manifest validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\calculus-sequence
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
- book: C:\Users\aaqui\math-student-skills\summa-mathematica\calculus-sequence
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

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\calculus-sequence
- issues: 0

All checks passed.
```

### A:exercises — PASS

```
# Exercise validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\calculus-sequence
- issues: 0

All checks passed.
```

**Gate A result: PASS**

## Gate D (originality hard)

**Status: PASS**

```
## Tier A n-gram
# Originality report

**Book:** `calculus-sequence`

**Result: PASS** — no n-gram matches found.

## Tier B examples
# Example originality report (Tier-B)

**Book:** `calculus-sequence`

**Result: PASS** — no example signature overlaps found.
```

## Gate E (coverage)

**Status: PASS**

```
# Source coverage report

- book: calculus-sequence
- issues: 0

| source | listed in book? | referenced by chapters | load-bearing covered? |
|--------|----------------|----------------------|----------------------|
| calculus-sequence-repo-derived | yes | yes | n/a |

## Warnings
- WARNING: no source-notes file found for family 'summa-calculus-sequence' (expected summa-calculus-sequence-source-notes.md); skipping load-bearing check

All checks passed.

WARNING: no source-notes file found for family 'summa-calculus-sequence' (expected summa-calculus-sequence-source-notes.md); skipping load-bearing check
```

## Aquinas Style

**Status: PASS**

```
# Aquinas style validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\calculus-sequence
- issues: 0

All checks passed.
```

## Replacement Audit

**Status: PASS**

```
# Replacement audit

- book: calculus-sequence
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
