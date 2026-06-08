#!/usr/bin/env python3
"""Validate generated chapter notebooks for structural and teaching-fit checks."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

GENERIC_MARKERS = {
    "Small regression model": {"regression", "supervised-learning", "linear-models", "loss-and-risk"},
    "Function, derivative, and accumulated area": {
        "change-and-limits",
        "continuity",
        "limits-and-continuity",
        "derivative",
        "derivatives",
        "differentiation",
        "integral",
        "integrals",
        "integration",
        "sequences-and-series",
        "riemann-integration",
        "power-series",
        "fourier-series",
        "series-solutions",
        "numerical-differentiation",
    },
    "Numerical solution of a nonlinear ODE": {"ode", "odes", "differential-equations", "modeling-with-odes"},
    "A central-limit style simulation": {"limit-theorems", "simulation", "sampling", "distributions"},
    "Finite graph model": {"graph", "graphs", "tree", "trees", "automata", "binary-search-trees", "trees-and-ensembles"},
    "A matrix as geometry": {
        "matrix",
        "linear-algebra",
        "linear",
        "eigen",
        "rank",
        "systems",
        "tensor",
        "tensors",
        "compact-operators",
        "spectral-theory",
        "unbounded-operators",
        "bundles-and-tensors",
    },
    "Convex optimization: descent path": {"convex-optimization", "optimization"},
    "Q-table after one update": {"reinforcement-learning", "q-learning", "bellman", "bandit", "policy"},
    "query scores": {"natural-language-processing", "nlp", "text", "token", "parsing"},
    "I(X;Y)": {"information-theory", "entropy", "channel", "mutual"},
    "rollback triggered": {"machine-learning-systems", "deployment", "serving", "monitoring", "systems"},
    "gradient magnitude": {"computer-vision", "vision", "image", "edges", "feature"},
}

MIN_APPLIED_COVERAGE = {
    "computer-vision": 0.70,
    "computer-vision-ii": 0.70,
    "convex-optimization": 0.90,
    "convex-optimization-ii": 0.90,
    "information-theory": 0.90,
    "machine-learning-systems": 0.90,
    "natural-language-processing": 0.90,
    "reinforcement-learning": 0.90,
    "reinforcement-learning-ii": 0.90,
}


def marker_allowed(marker: str, notebook_path: str) -> bool:
    path_text = notebook_path.lower()
    return any(token in path_text for token in GENERIC_MARKERS[marker])


def main() -> None:
    manifest = json.loads((ROOT / "notebook-manifest.json").read_text(encoding="utf-8"))
    failures: list[str] = []
    paths = []
    for book in manifest["books"]:
        chapter_count = len(book["chapters"])
        notebook_count = sum(1 for chapter in book["chapters"] if chapter.get("notebook"))
        minimum = MIN_APPLIED_COVERAGE.get(book["slug"])
        if minimum is not None and notebook_count / max(chapter_count, 1) < minimum:
            failures.append(
                f"low applied coverage: {book['slug']}: {notebook_count}/{chapter_count} below {minimum:.0%}"
            )
        for chapter in book["chapters"]:
            notebook = chapter.get("notebook")
            if notebook:
                paths.append(ROOT / notebook)
            else:
                stale = ROOT / book["slug"] / "notebooks" / "built" / f"{chapter['chapter']}.ipynb"
                if stale.exists():
                    failures.append(f"stale skipped notebook: {stale.relative_to(ROOT)}")

    for path in paths:
        if not path.exists():
            failures.append(f"missing notebook: {path.relative_to(ROOT)}")
            continue
        try:
            nb = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            failures.append(f"invalid JSON: {path.relative_to(ROOT)}: {exc}")
            continue
        text = "\n".join("".join(cell.get("source", [])) for cell in nb.get("cells", []))
        if "## Reading Map" not in text:
            failures.append(f"missing reading map: {path.relative_to(ROOT)}")
        if "## Chapter Examples" not in text:
            failures.append(f"missing chapter examples: {path.relative_to(ROOT)}")
        if "No structured examples were found" in text or "Loaded 0 chapter examples" in text:
            failures.append(f"empty examples: {path.relative_to(ROOT)}")
        for cell in nb.get("cells", []):
            if cell.get("cell_type") == "code" and cell.get("outputs"):
                failures.append(f"saved code outputs: {path.relative_to(ROOT)}")
                break
        rel = str(path.relative_to(ROOT)).replace("\\", "/")
        for marker in GENERIC_MARKERS:
            if marker in text and not marker_allowed(marker, rel):
                failures.append(f"generic demo marker mismatch: {rel}: {marker}")

    print(
        {
            "books": manifest["totals"]["books"],
            "chapters": manifest["totals"]["chapters"],
            "notebooks": manifest["totals"]["notebooks"],
            "skipped": manifest["totals"]["skipped"],
            "checked_paths": len(paths),
            "failures": len(failures),
        }
    )
    if failures:
        for failure in failures[:100]:
            print(failure)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
