#!/usr/bin/env python3
"""Validate generated chapter notebooks for structural and teaching-fit checks."""

from __future__ import annotations

import argparse
import ast
import contextlib
import io
import json
import os
from pathlib import Path
import warnings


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
    "Brownian-style Gaussian increments": {"advanced-probability", "brownian", "martingale", "sde", "ito"},
    "mixed equilibrium": {"game-theory", "equilibrium", "strategy", "game"},
    "Viterbi tag sequence": {"machine-learning-ii", "natural-language-processing", "sequence", "tagging"},
    "LCG sequence": {"seminumerical-algorithms", "random-number-generation", "arithmetic"},
}

FORBIDDEN_NOTEBOOK_TEXT = (
    "Change one numeric value or finite object in the demonstration.",
    "Re-run the chapter's check and compare it with the sidecar example.",
)

MIN_APPLIED_COVERAGE: dict[str, float] = {}

REQUIRED_CHAPTER_MARKERS = {
    "computer-vision/notebooks/built/01-image-formation.ipynb": ["distorted pixel", "radial distortion factor"],
    "computer-vision/notebooks/built/05-geometry-and-calibration.ipynb": ["homography mapped point", "DLT rows"],
    "computer-vision/notebooks/built/08-segmentation.ipynb": ["mask intersection", "minimum graph-cut energy"],
    "computer-vision/notebooks/built/11-detection.ipynb": ["P3 best IoU", "mAP"],
    "convex-optimization/notebooks/built/04-duality.ipynb": ["lower bound", "wrong sign"],
    "convex-optimization/notebooks/built/07-proximal-and-splitting-methods.ipynb": ["box projection", "prox_{0.5 |.|}"],
    "information-theory/notebooks/built/07-error-correcting-codes.ipynb": ["syndrome H r mod 2", "correctable errors"],
    "information-theory/notebooks/built/08-rate-distortion.ipynb": ["R(D)", "test-channel expected distortion"],
    "machine-learning-systems/notebooks/built/04-distributed-training.ipynb": ["all-reduce averaged gradient", "slowest worker", "synchronous data-parallel training"],
    "machine-learning-systems/notebooks/built/09-privacy-security-and-robustness.ipynb": ["membership inference", "adversarial margin"],
    "natural-language-processing/notebooks/built/05-tagging.ipynb": ["Viterbi tag sequence", "best path score"],
    "natural-language-processing/notebooks/built/09-context-free-parsing.ipynb": ["top chart cell", "sentence parsed by CFG", "full-span"],
    "reinforcement-learning/notebooks/built/02-markov-decision-processes.ipynb": ["transition row valid", "one-step lookahead"],
    "reinforcement-learning/notebooks/built/08-actor-critic-and-policy-gradient.ipynb": ["REINFORCE update", "baseline"],
    "topology/notebooks/built/05-quotient-spaces.ipynb": ["saturated", "endpoint representatives"],
    "proof-and-sets/notebooks/built/02-sets-and-membership.ipynb": ["membership in {n: n = 4k+1}", "P({0,1})"],
    "proof-and-sets/notebooks/built/03-functions-and-relations.ipynb": ["declared function", "input failures"],
    "advanced-probability/notebooks/built/01-conditional-expectation.ipynb": ["E[X | first coin]", "tower property"],
    "advanced-probability/notebooks/built/02-martingales.ipynb": ["fair-game path", "conditional expected increment"],
    "advanced-probability/notebooks/built/03-stopping-times.ipynb": ["first hitting time", "stopping-time lesson"],
    "advanced-probability/notebooks/built/05-levy-processes.ipynb": ["Poisson-process increments", "stationary increment"],
    "advanced-probability/notebooks/built/06-weak-convergence.ipynb": ["standardized", "normal CDF"],
    "advanced-probability/notebooks/built/07-ito-calculus-introduction.ipynb": ["Ito increment", "quadratic-variation"],
    "advanced-probability/notebooks/built/08-sdes-and-fokker-planck.ipynb": ["Euler-Maruyama", "drift pulls"],
    "advanced-probability/notebooks/built/09-filtering-and-smoothing.ipynb": ["filtered posterior", "predicted state"],
    "advanced-probability/notebooks/built/10-advanced-probability-synthesis.ipynb": ["synthesis check", "martingale mean"],
    "game-theory/notebooks/built/06-shapley-value.ipynb": ["Shapley values", "efficiency sum"],
    "game-theory/notebooks/built/07-bayesian-games.ipynb": ["Bayesian best response", "expected payoff"],
    "game-theory/notebooks/built/08-auctions-and-mechanism-design.ipynb": ["Vickrey auction", "payment"],
    "game-theory/notebooks/built/09-repeated-and-evolutionary-games.ipynb": ["grim trigger", "deviate"],
    "machine-learning-ii/notebooks/built/04-ranking-and-recommendation.ipynb": ["DCG", "NDCG"],
    "machine-learning-ii/notebooks/built/05-causal-inference-for-ml.ipynb": ["ATE estimate", "control mean"],
    "machine-learning-ii/notebooks/built/06-decision-focused-learning.ipynb": ["decision regret", "chosen action"],
    "machine-learning-ii/notebooks/built/07-offline-policy-evaluation.ipynb": ["importance-sampling OPE", "behavior probabilities"],
    "machine-learning-ii/notebooks/built/08-deployment-boundary-routing.ipynb": ["deployment decision", "serving latency"],
    "seminumerical-algorithms/notebooks/built/04-floating-point-algorithms.ipynb": ["naive floating", "compensated summation"],
    "seminumerical-algorithms/notebooks/built/05-polynomial-arithmetic.ipynb": ["polynomial product", "coefficients"],
    "seminumerical-algorithms/notebooks/built/07-cryptographic-computation-boundaries.ipynb": ["crypto boundary", "constant-time"],
    "convex-optimization/notebooks/built/01-convex-sets.ipynb": ["convex combination", "cone test"],
    "convex-optimization/notebooks/built/05-kkt-conditions.ipynb": ["stationarity residual", "complementarity"],
    "convex-optimization/notebooks/built/08-newton-and-interior-point-methods.ipynb": ["barrier gradient", "Newton"],
    "information-theory/notebooks/built/02-source-coding.ipynb": ["Huffman", "Kraft"],
    "information-theory/notebooks/built/06-typicality.ipynb": ["empirical one frequency", "typical"],
    "information-theory/notebooks/built/09-information-geometry.ipynb": ["KL(P||Q)", "cross entropy"],
    "computer-vision/notebooks/built/06-stereo.ipynb": ["measured disparity", "triangulated depth"],
    "computer-vision/notebooks/built/12-tracking.ipynb": ["assignment cost matrix", "nearest-neighbor assignment"],
    "computer-vision/notebooks/built/13-reconstruction.ipynb": ["triangulated 3D point", "disparity"],
    "machine-learning-systems/notebooks/built/03-frameworks-and-computation-graphs.ipynb": ["reverse-mode gradients", "forward prediction", "graph nodes"],
    "machine-learning-systems/notebooks/built/10-sustainable-and-governed-ml-systems.ipynb": ["CO2e", "governance release"],
    "natural-language-processing/notebooks/built/08-chunking-and-named-entities.ipynb": ["BIO chunks", "New York", "invalid BIO boundary"],
    "natural-language-processing/notebooks/built/10-feature-grammars-and-semantics.ipynb": ["feature-unification", "agreement", "feature structures"],
    "machine-learning/notebooks/built/09-neural-networks.ipynb": ["ReLU prediction", "dead ReLU"],
    "machine-learning/notebooks/built/13-generative-models.ipynb": ["VAE ELBO", "mode collapse"],
    "machine-learning/notebooks/built/14-evaluation.ipynb": ["rough two-SE interval", "leakage features"],
    "abstract-algebra/notebooks/built/01-groups.ipynb": ["U(12)", "closure:"],
    "algebra-foundations/notebooks/built/13-sequences-and-series.ipynb": ["arithmetic terms:", "geometric terms:"],
    "algebraic-geometry/notebooks/built/04-dimension-and-smoothness.ipynb": ["curve equation:", "singular points"],
    "complex-analysis/notebooks/built/03-cauchy-riemann-equations.ipynb": ["u_x =", "Cauchy-Riemann holds:"],
    "computational-imaging/notebooks/built/02-radon-transform-and-sinograms.ipynb": ["sinogram shape =", "phantom", "Change the phantom radius"],
    "computational-imaging/notebooks/built/07-regularization.ipynb": ["Tikhonov deblurring", "lambda={lam}", "Change lambda or the blur kernel"],
    "differential-equations/notebooks/built/09-series-solutions.ipynb": ["series approximation", "residual through computed order"],
    "differential-equations/notebooks/built/10-laplace-transform.ipynb": ["Laplace transform =", "inverse transform ="],
    "homological-algebra/notebooks/built/06-tor-and-ext.ipynb": ["kernel of multiplication by 2 mod 2", "toy Tor certificate"],
    "machine-learning/notebooks/built/05-regularization.ipynb": ["coefficient norms:", "Regularization shrinks flexible fits"],
    "machine-learning/notebooks/built/06-classification.ipynb": ["accuracy =", "precision ="],
    "machine-learning/notebooks/built/07-kernels.ipynb": ["kernel matrix shape =", "support-vector-prediction"],
    "machine-learning/notebooks/built/08-trees-and-ensembles.ipynb": ["best tested threshold", "forest generalizes better"],
    "machine-learning/notebooks/built/10-representation-learning.ipynb": ["singular values =", "variance captured by first representation"],
    "machine-learning/notebooks/built/12-unsupervised-learning.ipynb": ["centers =", "Unsupervised clustering by k-means"],
    "numerical-analysis/notebooks/built/01-floating-point-arithmetic.ipynb": ["machine epsilon =", "stable algebraic rewrite"],
    "numerical-analysis/notebooks/built/02-conditioning-and-stability.ipynb": ["condition number =", "perturbed solution ="],
    "numerical-analysis/notebooks/built/05-numerical-differentiation.ipynb": ["forward err", "central err"],
    "probability-statistics/notebooks/built/02-conditional-probability.ipynb": ["P(disease | positive)", "Base-rate warning"],
    "probability-statistics/notebooks/built/03-random-variables.ipynb": ["E[die roll] approx", "die roll"],
    "probability-statistics/notebooks/built/05-common-distributions.ipynb": ["sample mean =", "Binomial distribution by simulation"],
    "probability-statistics/notebooks/built/06-joint-distributions.ipynb": ["P_X =", "joint equals product marginals"],
    "probability-statistics/notebooks/built/07-limit-theorems.ipynb": ["standardized mean approx mean/std", "Limit theorem: standardized sample means"],
    "probability-statistics/notebooks/built/13-bayesian-updating.ipynb": ["posterior Beta parameters", "posterior mean"],
    "signal-processing/notebooks/built/05-z-transform.ipynb": ["partial Z-transform =", "outside pole radius"],
    "signal-processing/notebooks/built/07-fir-and-iir-filter-design.ipynb": ["DC gain =", "ex:07-poles"],
    "topology/notebooks/built/01-topological-spaces.ipynb": ["finite topology:", "topology-closure-sierpinski"],
    "data-science/notebooks/built/02-data-import-and-tidy-data.ipynb": ["missing fraction by course", "tidy"],
    "data-science/notebooks/built/03-data-cleaning-and-missingness.ipynb": ["missing fraction by column", "cleaning certificate"],
    "data-science/notebooks/built/04-exploratory-data-analysis.ipynb": ["grouped EDA summary", "Score distribution"],
    "data-science/notebooks/built/05-visualization-workflows.ipynb": ["visualization certificate", "Truncated scale"],
    "data-science/notebooks/built/06-resampling-and-experiments.ipynb": ["randomization p-value", "bootstrap 95% interval"],
    "data-science/notebooks/built/07-regression-workflow.ipynb": ["regression coefficients", "Residual check"],
    "data-science/notebooks/built/08-classification-clustering-and-recommendation.ipynb": ["nearest-centroid classification", "recommendation similarity"],
    "data-science/notebooks/built/09-time-series-workflow.ipynb": ["first-difference check", "temporal"],
    "numerical-analysis/notebooks/built/08-eigenvalue-computation.ipynb": ["power step", "Rayleigh"],
    "probability-statistics/notebooks/built/08-sampling.ipynb": ["stratified population-weighted estimate", "nonresponse caveat"],
    "probability-statistics/notebooks/built/12-regression.ipynb": ["least-squares line", "SSE"],
    "probability-statistics/notebooks/built/14-simulation.ipynb": ["Monte Carlo SE", "bootstrap median SE"],
    "differential-equations/notebooks/built/12-differential-equations-synthesis.ipynb": ["integrating factor", "regular singular"],
    "stochastic-dynamics/notebooks/built/05-stochastic-differential-equations.ipynb": ["master-equation derivative", "generator row sums"],
    "stochastic-dynamics/notebooks/built/10-sde-simulation-and-estimation.ipynb": ["Euler-Maruyama update", "estimated increment variance rate"],
}


def marker_allowed(marker: str, notebook_path: str) -> bool:
    path_text = notebook_path.lower()
    return any(token in path_text for token in GENERIC_MARKERS[marker])


def execute_notebook_smoke(paths: list[Path]) -> list[str]:
    os.environ.setdefault("MPLBACKEND", "Agg")
    failures: list[str] = []
    for path in paths:
        nb = json.loads(path.read_text(encoding="utf-8"))
        namespace = {"__name__": "__notebook_validation__"}
        for index, cell in enumerate(nb.get("cells", [])):
            if cell.get("cell_type") != "code":
                continue
            source = "".join(cell.get("source", []))
            try:
                with warnings.catch_warnings(), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    warnings.simplefilter("ignore")
                    exec(compile(source, f"{path.relative_to(ROOT)}#cell{index}", "exec"), namespace)
            except Exception as exc:  # pragma: no cover - diagnostic path for generated notebooks
                failures.append(f"execution failure: {path.relative_to(ROOT)} cell {index}: {type(exc).__name__}: {exc}")
                break
    return failures


def exact_demo_notebook_rels() -> list[str]:
    generator = ROOT / "scripts" / "generate_chapter_notebooks.py"
    tree = ast.parse(generator.read_text(encoding="utf-8"))
    rels: list[str] = []
    for node in ast.walk(tree):
        value = None
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "CHAPTER_DEMO_CODE" for target in node.targets
        ):
            value = node.value
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) and node.target.id == "CHAPTER_DEMO_CODE":
            value = node.value
        if not isinstance(value, ast.Dict):
            continue
        for key in value.keys:
            if not isinstance(key, ast.Tuple) or len(key.elts) != 2:
                continue
            book = ast.literal_eval(key.elts[0])
            chapter = ast.literal_eval(key.elts[1])
            rels.append(f"{book}/notebooks/built/{chapter}.ipynb")
    return sorted(set(rels))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--skip-execution-smoke",
        action="store_true",
        help="Skip the bounded code-cell execution smoke test.",
    )
    args = parser.parse_args()

    manifest = json.loads((ROOT / "notebook-manifest.json").read_text(encoding="utf-8"))
    failures: list[str] = []
    paths = []
    referenced: set[Path] = set()
    smoke_paths: dict[str, Path] = {}
    book_json_paths = sorted(path for path in ROOT.glob("*/book.json") if path.parent.name != "_template")
    expected_book_slugs = [path.parent.name for path in book_json_paths]
    manifest_book_slugs = [book["slug"] for book in manifest["books"]]
    if manifest_book_slugs != expected_book_slugs:
        failures.append(f"manifest book list mismatch: expected {len(expected_book_slugs)} books")

    for book in manifest["books"]:
        book_dir = ROOT / book["slug"]
        book_json = book_dir / "book.json"
        if not book_json.exists():
            failures.append(f"manifest references missing book: {book['slug']}")
            continue
        source_book = json.loads(book_json.read_text(encoding="utf-8"))
        expected_chapters = [chapter["id"] for chapter in source_book.get("chapters", []) if isinstance(chapter, dict)]
        manifest_chapters = [chapter["chapter"] for chapter in book["chapters"]]
        if manifest_chapters != expected_chapters:
            failures.append(f"chapter list mismatch: {book['slug']}")
        local_manifest = book_dir / "notebooks" / "manifest.json"
        if not local_manifest.exists():
            failures.append(f"missing per-book manifest: {book['slug']}")
        else:
            local = json.loads(local_manifest.read_text(encoding="utf-8"))
            if local != book:
                failures.append(f"per-book manifest mismatch: {book['slug']}")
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
                path = ROOT / notebook
                paths.append(path)
                referenced.add(path.resolve())
                template = chapter.get("template")
                if template and template not in smoke_paths:
                    smoke_paths[template] = path
            else:
                stale = ROOT / book["slug"] / "notebooks" / "built" / f"{chapter['chapter']}.ipynb"
                if stale.exists():
                    failures.append(f"stale skipped notebook: {stale.relative_to(ROOT)}")

    recomputed = {
        "books": len(manifest["books"]),
        "chapters": sum(len(book["chapters"]) for book in manifest["books"]),
        "notebooks": len(paths),
    }
    recomputed["skipped"] = recomputed["chapters"] - recomputed["notebooks"]
    if manifest.get("totals") != recomputed:
        failures.append(f"manifest totals mismatch: expected {recomputed}, got {manifest.get('totals')}")

    for built in ROOT.glob("*/notebooks/built/*.ipynb"):
        if built.resolve() not in referenced:
            failures.append(f"orphan notebook: {built.relative_to(ROOT)}")

    for rel in exact_demo_notebook_rels():
        if (ROOT / rel).exists() and rel not in REQUIRED_CHAPTER_MARKERS:
            failures.append(f"exact-demo notebook lacks required markers: {rel}")

    for rel in REQUIRED_CHAPTER_MARKERS:
        required_path = ROOT / rel
        if not required_path.exists():
            failures.append(f"missing required-marker notebook: {rel}")
        elif required_path.resolve() not in referenced:
            failures.append(f"required-marker notebook not referenced by manifest: {rel}")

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
        for forbidden in FORBIDDEN_NOTEBOOK_TEXT:
            if forbidden in text:
                failures.append(f"forbidden generic notebook text: {path.relative_to(ROOT)}: {forbidden}")
        for cell in nb.get("cells", []):
            if cell.get("cell_type") == "code" and cell.get("outputs"):
                failures.append(f"saved code outputs: {path.relative_to(ROOT)}")
                break
        rel = str(path.relative_to(ROOT)).replace("\\", "/")
        for marker in REQUIRED_CHAPTER_MARKERS.get(rel, []):
            if marker not in text:
                failures.append(f"missing required chapter marker: {rel}: {marker}")
        for marker in GENERIC_MARKERS:
            if marker in text and not marker_allowed(marker, rel):
                failures.append(f"generic demo marker mismatch: {rel}: {marker}")

    executed_smoke = 0
    if not args.skip_execution_smoke:
        required_paths = [ROOT / rel for rel in REQUIRED_CHAPTER_MARKERS if (ROOT / rel).exists()]
        smoke_list = []
        for path in required_paths + [smoke_paths[key] for key in sorted(smoke_paths)]:
            if path not in smoke_list:
                smoke_list.append(path)
        executed_smoke = len(smoke_list)
        failures.extend(execute_notebook_smoke(smoke_list))

    print(
        {
            "books": manifest["totals"]["books"],
            "chapters": manifest["totals"]["chapters"],
            "notebooks": manifest["totals"]["notebooks"],
            "skipped": manifest["totals"]["skipped"],
            "checked_paths": len(paths),
            "executed_smoke": executed_smoke,
            "failures": len(failures),
        }
    )
    if failures:
        for failure in failures[:100]:
            print(failure)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
