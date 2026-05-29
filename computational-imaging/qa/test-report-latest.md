# Book test report — `computational-imaging`

**Generated:** 2026-05-29T15:58:48+00:00

## Gate A (build/render)

### A:markdownlint — SKIP
> markdownlint-cli2 not available (npx probe failed); skipped

### A:validate_manifest — PASS

```
# Book manifest validation

- book: C:\Users\aaqui\math-student-skills\summa-mathematica\computational-imaging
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
- book: C:\Users\aaqui\math-student-skills\summa-mathematica\computational-imaging
- mode: check


## Summary: 0 ok, 0 xfail, 0 error(s)
```

### A:latex — PASS

```
LaTeX balance: OK
```

**Gate A result: PASS**

## Gate D (originality hard)

**Status: PASS**

```
## Tier A n-gram
# Originality report

**Book:** `computational-imaging`

## Warnings

- WARNING: source-computational-imaging-source-notes has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\text\computational-imaging-source-notes.txt, skipping

**Result: PASS** — no n-gram matches found.

WARNING: source-computational-imaging-source-notes has no normalized text companion at C:\Users\aaqui\math-student-skills\sources\text\computational-imaging-source-notes.txt, skipping
```

## Gate E (coverage)

**Status: PASS**

```
# Source coverage report

- book: computational-imaging
- issues: 0

| source | listed in book? | referenced by chapters | load-bearing covered? |
|--------|----------------|----------------------|----------------------|
| computational-imaging-source-notes | yes | yes | n/a |

## Warnings
- WARNING: could not resolve family for source 'computational-imaging-source-notes'; skipping load-bearing check

All checks passed.

WARNING: could not resolve family for source 'computational-imaging-source-notes'; skipping load-bearing check
```

## Summary

| Gate | Result |
|------|--------|
| A (build/render) | PASS |
| D (originality hard) | PASS |
| E (coverage) | PASS |

**Overall: all gates pass**
