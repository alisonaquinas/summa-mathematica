# AGENTS.md

This directory hosts standalone, LLM-consumable mathematics textbooks. Each book is a self-contained sub-project under `<book-slug>/`, governed by `book.json`. The directory as a whole is a single Obsidian vault.

## Invariants

- one chapter directory per chapter; `chapter.md` is the only prose file inside
- never duplicate prose content from cited sources; originality is enforced by
  `scripts/summa/check_originality_ngram.py` and, when required, by
  `scripts/summa/check_originality_examples.py`
- Phase-6 books must fail closed: source rights metadata, `coverage-matrix.yaml`,
  `exercise-plan.yaml`, chapter `exercises.json`, Aquinas style scorecards, and
  replacement-audit evidence are required before publication
- restricted references are boundary checks only; they cannot be conceptual
  spines or sources for prose drafting
- cross-book references must target an anchor declared in the destination book's `cross-book-exports.json`
- every chapter advances through the status pipeline (`planned → outlined → drafting → drafted → originality-checked → proofread → tested → published`); no skipping
- `cross-book-index.json` is generated, never hand-edited

## Boundary

This nested repository must remain standalone. Do not add references to parent
repository paths, including parent documentation, planning files, or wiki pages.
