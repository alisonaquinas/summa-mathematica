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

## See also

- [Spec](../obsidian-llm-wiki/superpowers/specs/2026-04-26-summa-mathematica-textbook-authoring-design.md)
- [Authoring guide](../docs/summa-textbook-authoring-guide.md)
- [Root AGENTS.md](../AGENTS.md)
