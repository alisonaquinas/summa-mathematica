# Book test report — `functional-analysis`

**Generated:** 2026-05-24T22:48:12+00:00

## Gate A (build/render)

### A:markdownlint — SKIP
> markdownlint-cli2 not available (npx probe failed); skipped

### A:validate_manifest — PASS

```
# Book manifest validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\functional-analysis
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
- book: C:\Users\aaqui\math-student-skills\summa-mathematica\functional-analysis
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

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\functional-analysis
- issues: 0

All checks passed.
```

### A:exercises — PASS

```
# Exercise validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\functional-analysis
- issues: 0

All checks passed.
```

**Gate A result: PASS**

## Gate D (originality hard)

**Status: PASS**

```
## Tier A n-gram
# Originality report

**Book:** `functional-analysis`

## Warnings

- WARNING: source-conway-course-in-functional-analysis has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\functional-analysis\text\conway-course-in-functional-analysis.txt, skipping
- WARNING: source-brezis-functional-analysis-sobolev-pde has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\functional-analysis\text\brezis-functional-analysis-sobolev-pde.txt, skipping
- WARNING: source-rudin-functional-analysis-2e has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\functional-analysis\text\rudin-functional-analysis-2e.txt, skipping
- WARNING: source-kreyszig-introductory-functional-analysis has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\functional-analysis\text\kreyszig-introductory-functional-analysis.txt, skipping
- WARNING: source-reed-simon-functional-analysis-vol1 has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\functional-analysis\text\reed-simon-functional-analysis-vol1.txt, skipping

**Result: PASS** — no n-gram matches found.

WARNING: source-conway-course-in-functional-analysis has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\functional-analysis\text\conway-course-in-functional-analysis.txt, skipping
WARNING: source-brezis-functional-analysis-sobolev-pde has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\functional-analysis\text\brezis-functional-analysis-sobolev-pde.txt, skipping
WARNING: source-rudin-functional-analysis-2e has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\functional-analysis\text\rudin-functional-analysis-2e.txt, skipping
WARNING: source-kreyszig-introductory-functional-analysis has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\functional-analysis\text\kreyszig-introductory-functional-analysis.txt, skipping
WARNING: source-reed-simon-functional-analysis-vol1 has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\functional-analysis\text\reed-simon-functional-analysis-vol1.txt, skipping

## Tier B examples
# Example originality report (Tier-B)

**Book:** `functional-analysis`

## Cache warnings

- WARNING: no example cache for conway-course-in-functional-analysis
- WARNING: no example cache for brezis-functional-analysis-sobolev-pde
- WARNING: no example cache for rudin-functional-analysis-2e
- WARNING: no example cache for kreyszig-introductory-functional-analysis
- WARNING: no example cache for reed-simon-functional-analysis-vol1

**Result: WARN** — 0 overlap(s), 5 missing cache(s).  Tier-B requires review when enabled.

WARNING: no example cache for conway-course-in-functional-analysis
WARNING: no example cache for brezis-functional-analysis-sobolev-pde
WARNING: no example cache for rudin-functional-analysis-2e
WARNING: no example cache for kreyszig-introductory-functional-analysis
WARNING: no example cache for reed-simon-functional-analysis-vol1
```

## Gate E (coverage)

**Status: PASS**

```
# Source coverage report

- book: functional-analysis
- issues: 0

| source | listed in book? | referenced by chapters | load-bearing covered? |
|--------|----------------|----------------------|----------------------|
| functional-analysis-repo-derived | yes | yes | n/a |
| conway-course-in-functional-analysis | yes | yes | n/a |
| brezis-functional-analysis-sobolev-pde | yes | yes | n/a |
| rudin-functional-analysis-2e | yes | yes | n/a |
| kreyszig-introductory-functional-analysis | yes | yes | n/a |
| reed-simon-functional-analysis-vol1 | yes | yes | n/a |

## Warnings
- WARNING: no source-notes file found for family 'summa-functional-analysis' (expected summa-functional-analysis-source-notes.md); skipping load-bearing check

All checks passed.

WARNING: no source-notes file found for family 'summa-functional-analysis' (expected summa-functional-analysis-source-notes.md); skipping load-bearing check
```

## Aquinas Style

**Status: PASS**

```
# Aquinas style validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\functional-analysis
- issues: 0

All checks passed.
```

## Replacement Audit

**Status: PASS**

```
# Replacement audit

- book: functional-analysis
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
