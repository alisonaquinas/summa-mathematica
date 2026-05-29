# Book test report — `differential-equations`

**Generated:** 2026-05-29T00:02:25+00:00

## Gate A (build/render)

### A:markdownlint — SKIP
> markdownlint-cli2 not available (npx probe failed); skipped

### A:validate_manifest — PASS

```
# Book manifest validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\differential-equations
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
- book: C:\Users\aaqui\math-student-skills\summa-mathematica\differential-equations
- mode: check

- OK    [fig-de-01-modeling-balance] svg: source OK (check mode)
- OK    [fig-de-02-separable-branches] svg: source OK (check mode)
- OK    [fig-de-03-first-order-routing] svg: source OK (check mode)
- OK    [fig-de-04-direction-numerics] svg: source OK (check mode)
- OK    [fig-de-05-second-order-methods] svg: source OK (check mode)
- OK    [fig-de-06-resonance-response] svg: source OK (check mode)
- OK    [fig-de-07-system-flow] svg: source OK (check mode)
- OK    [fig-de-08-nullcline-chart] svg: source OK (check mode)
- OK    [fig-de-09-series-recurrence] svg: source OK (check mode)
- OK    [fig-de-10-transform-workflow] svg: source OK (check mode)
- OK    [fig-de-11-bvp-modes] svg: source OK (check mode)
- OK    [fig-de-12-routing-dashboard] svg: source OK (check mode)

## Summary: 12 ok, 0 xfail, 0 error(s)
```

### A:latex — PASS

```
LaTeX balance: OK
```

### A:coverage_matrix — PASS

```
# Coverage matrix validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\differential-equations
- issues: 0

All checks passed.
```

### A:exercises — PASS

```
# Exercise validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\differential-equations
- issues: 0

All checks passed.
```

**Gate A result: PASS**

## Gate D (originality hard)

**Status: PASS**

```
## Tier A n-gram
# Originality report

**Book:** `differential-equations`

## Warnings

- WARNING: source-trench-elementary-differential-equations has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\differential-equations\text\trench-elementary-differential-equations.txt, skipping
- WARNING: source-raisinghania-advanced-differential-equations has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\partial-differential-equations\text\raisinghania-advanced-differential-equations.txt, skipping
- WARNING: source-mat-504-advanced-differential-equations-1 has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\advanced-ode-special-functions\text\mat-504-advanced-differential-equations-1.txt, skipping

**Result: PASS** — no n-gram matches found.

WARNING: source-trench-elementary-differential-equations has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\differential-equations\text\trench-elementary-differential-equations.txt, skipping
WARNING: source-raisinghania-advanced-differential-equations has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\partial-differential-equations\text\raisinghania-advanced-differential-equations.txt, skipping
WARNING: source-mat-504-advanced-differential-equations-1 has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\advanced-ode-special-functions\text\mat-504-advanced-differential-equations-1.txt, skipping

## Tier B examples
# Example originality report (Tier-B)

**Book:** `differential-equations`

## Cache warnings

- WARNING: no example cache for trench-elementary-differential-equations
- WARNING: no example cache for raisinghania-advanced-differential-equations
- WARNING: no example cache for mat-504-advanced-differential-equations-1

**Result: WARN** — 0 overlap(s), 3 missing cache(s).  Tier-B requires review when enabled.

WARNING: no example cache for trench-elementary-differential-equations
WARNING: no example cache for raisinghania-advanced-differential-equations
WARNING: no example cache for mat-504-advanced-differential-equations-1
```

## Gate E (coverage)

**Status: PASS**

```
# Source coverage report

- book: differential-equations
- issues: 0

| source | listed in book? | referenced by chapters | load-bearing covered? |
|--------|----------------|----------------------|----------------------|
| differential-equations-repo-derived | yes | yes | n/a |
| trench-elementary-differential-equations | yes | yes | n/a |
| raisinghania-advanced-differential-equations | yes | yes | n/a |
| mat-504-advanced-differential-equations-1 | yes | yes | n/a |

All checks passed.
```

## Aquinas Style

**Status: PASS**

```
# Aquinas style validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\differential-equations
- issues: 0

All checks passed.
```

## Replacement Audit

**Status: PASS**

```
# Replacement audit

- book: differential-equations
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
