#!/usr/bin/env python3
"""Validate generated notebook figures and chapter references."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SECTION_HEADING = "## Notebook Figures"
GENERATOR = "scripts/export_notebook_figures.py"


def generated_manifest_entries(book_slug: str) -> list[dict[str, Any]]:
    path = ROOT / book_slug / "figures" / "manifest.json"
    if not path.exists():
        return []
    manifest = json.loads(path.read_text(encoding="utf-8"))
    return [
        entry
        for entry in manifest.get("figures", [])
        if entry.get("engine") == "matplotlib" and entry.get("generator") == GENERATOR
    ]


def section_text(chapter_text: str) -> str:
    marker = SECTION_HEADING
    start = chapter_text.find(marker)
    if start == -1:
        return ""
    next_heading = chapter_text.find("\n## ", start + len(marker))
    if next_heading == -1:
        return chapter_text[start:]
    return chapter_text[start:next_heading]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-at-least-one", action="store_true", help="Fail if no generated figures exist.")
    args = parser.parse_args()

    failures: list[str] = []
    root_manifest_path = ROOT / "notebook-figures.json"
    if not root_manifest_path.exists():
        failures.append("missing notebook-figures.json")
        root_manifest = {"books": [], "totals": {"figures": 0}}
    else:
        root_manifest = json.loads(root_manifest_path.read_text(encoding="utf-8"))

    root_entries: list[dict[str, Any]] = []
    for book in root_manifest.get("books", []):
        for entry in book.get("figures", []):
            item = dict(entry)
            item["book"] = book["slug"]
            root_entries.append(item)

    manifest_total = root_manifest.get("totals", {}).get("figures")
    if manifest_total != len(root_entries):
        failures.append(f"root figure total mismatch: expected {len(root_entries)}, got {manifest_total}")
    if args.require_at_least_one and not root_entries:
        failures.append("no generated notebook figures found")

    per_book_entries: list[dict[str, Any]] = []
    for book_json in sorted(path for path in ROOT.glob("*/book.json") if path.parent.name != "_template"):
        book_slug = book_json.parent.name
        for entry in generated_manifest_entries(book_slug):
            item = dict(entry)
            item["book"] = book_slug
            per_book_entries.append(item)

    root_key = sorted((entry["book"], entry["src"], entry.get("chapter", "")) for entry in root_entries)
    book_key = sorted((entry["book"], entry["src"], entry.get("chapter", "")) for entry in per_book_entries)
    if root_key != book_key:
        failures.append("root notebook-figures.json does not match per-book figure manifests")

    referenced_files: set[Path] = set()
    for entry in root_entries:
        book_slug = entry["book"]
        chapter_id = entry.get("chapter")
        src = entry.get("src")
        if not chapter_id or not src:
            failures.append(f"malformed figure entry: {book_slug}: {entry}")
            continue
        figure_path = ROOT / book_slug / "figures" / "src" / src
        chapter_path = ROOT / book_slug / "chapters" / chapter_id / "chapter.md"
        if not figure_path.exists():
            failures.append(f"missing generated figure file: {figure_path.relative_to(ROOT)}")
        elif figure_path.stat().st_size <= 0:
            failures.append(f"empty generated figure file: {figure_path.relative_to(ROOT)}")
        if not chapter_path.exists():
            failures.append(f"missing chapter for generated figure: {chapter_path.relative_to(ROOT)}")
            continue
        chapter_text = chapter_path.read_text(encoding="utf-8")
        block = section_text(chapter_text)
        expected_link = f"../../figures/src/{src}"
        if not block:
            failures.append(f"missing Notebook Figures section: {chapter_path.relative_to(ROOT)}")
        elif expected_link not in block:
            failures.append(f"generated figure not linked in chapter: {chapter_path.relative_to(ROOT)} -> {expected_link}")
        referenced_files.add(figure_path.resolve())

    for chapter_path in ROOT.glob("*/chapters/*/chapter.md"):
        text = chapter_path.read_text(encoding="utf-8")
        block = section_text(text)
        if not block:
            continue
        links = re.findall(r"\]\(\.\./\.\./figures/src/([^)]+)\)", block)
        if not links:
            failures.append(f"Notebook Figures section has no links: {chapter_path.relative_to(ROOT)}")
        for link in links:
            target = chapter_path.parents[2] / "figures" / "src" / link
            if not target.exists():
                failures.append(f"chapter links missing figure: {chapter_path.relative_to(ROOT)} -> {link}")

    for figure_path in ROOT.glob("*/figures/src/notebook-*.png"):
        if figure_path.resolve() not in referenced_files:
            failures.append(f"orphan generated figure: {figure_path.relative_to(ROOT)}")

    print({"root_figures": len(root_entries), "per_book_figures": len(per_book_entries), "failures": len(failures)})
    if failures:
        for failure in failures[:100]:
            print(failure)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
