#!/usr/bin/env python3
"""Generate companion Jupyter notebooks for Summa Mathematica chapters."""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
GENERATOR = "scripts/generate_chapter_notebooks.py"


TOPIC_RULES: list[tuple[str, str, str, tuple[str, ...]]] = [
    (
        "machine_learning",
        "notebook-required",
        "Computational ML/data demo with a small synthetic data set.",
        (
            "machine-learning",
            "regression",
            "supervised",
            "loss",
            "risk",
            "regularization",
            "kernel",
            "neural",
            "cluster",
            "generative",
            "evaluation",
            "reinforcement",
            "policy",
            "bandit",
            "learning",
        ),
    ),
    (
        "numerical_image",
        "notebook-required",
        "Array, finite-difference, or image-style computation.",
        (
            "numerical",
            "pde",
            "hpc",
            "image",
            "imaging",
            "vision",
            "convolutional",
            "filter",
            "pixel",
            "finite-difference",
            "discret",
        ),
    ),
    (
        "ode_pde",
        "notebook-required",
        "Numerical evolution of a differential equation.",
        (
            "ode",
            "differential-equations",
            "differential equation",
            "flow",
            "stability",
            "continuation",
            "bessel",
            "legendre",
            "hermite",
            "laguerre",
            "hypergeometric",
        ),
    ),
    (
        "probability",
        "notebook-required",
        "Simulation of random variables, distributions, or information.",
        (
            "probability",
            "statistics",
            "stochastic",
            "random",
            "bayes",
            "markov",
            "martingale",
            "distribution",
            "entropy",
            "information",
            "mutual",
            "channel",
        ),
    ),
    (
        "signal_complex",
        "notebook-required",
        "Signal, Fourier, complex-plane, or transform visualization.",
        (
            "signal",
            "fourier",
            "harmonic",
            "complex",
            "analytic",
            "residue",
            "contour",
            "laplace",
            "z-transform",
            "wavelet",
            "frequency",
        ),
    ),
    (
        "linear_algebra",
        "notebook-recommended-visual",
        "Matrix computation, transformations, spectra, or tensor slices.",
        (
            "linear-algebra",
            "matrix",
            "matrices",
            "vector",
            "basis",
            "rank",
            "nullity",
            "determinant",
            "eigen",
            "diagonal",
            "orthogonal",
            "tensor",
            "svd",
            "inner product",
        ),
    ),
    (
        "calculus",
        "notebook-recommended-visual",
        "Function graph, derivative, integral, or series computation.",
        (
            "calculus",
            "limit",
            "continuity",
            "derivative",
            "integral",
            "series",
            "taylor",
            "riemann",
            "gradient",
            "jacobian",
            "surface",
            "parametric",
            "polar",
        ),
    ),
    (
        "graph_combinatorics",
        "notebook-optional-symbolic",
        "Finite graph, automaton, or combinatorial enumeration.",
        (
            "graph",
            "combinatorics",
            "tree",
            "matching",
            "flow",
            "automata",
            "language",
            "regular",
            "context-free",
            "algorithm",
            "data-structures",
            "heap",
            "search",
        ),
    ),
    (
        "algebra_number_crypto",
        "notebook-optional-symbolic",
        "Finite algebraic or modular-arithmetic computation.",
        (
            "abstract-algebra",
            "algebraic",
            "commutative",
            "galois",
            "number-theory",
            "cryptography",
            "group",
            "homomorphism",
            "quotient",
            "subgroup",
            "ring",
            "field",
            "ideal",
            "module",
            "prime",
            "modular",
            "elliptic",
            "finite-field",
            "polynomial",
        ),
    ),
    (
        "geometry_topology",
        "notebook-recommended-visual",
        "Geometric visualization or finite model of a topological idea.",
        (
            "geometry",
            "topology",
            "manifold",
            "curve",
            "surface",
            "rotation",
            "quaternion",
            "lie",
            "differential-geometry",
            "knot",
            "homology",
            "representation",
        ),
    ),
    (
        "logic_finite_model",
        "notebook-optional-symbolic",
        "Finite truth-table, relation, or proof-boundary model.",
        (
            "sets",
            "set-theory",
            "logic",
            "category",
            "homological",
            "universal",
        ),
    ),
]


SKIP_PROOF_ONLY_KEYWORDS = (
    "proof",
    "compactness",
    "connectedness",
    "separation axioms",
    "lebesgue measure",
    "caratheodory",
    "measurable",
    "universal property",
    "category",
    "natural transformation",
    "galois correspondence",
    "soundness",
    "completeness",
    "incompleteness",
    "cohomology",
    "scheme",
    "sheaf",
    "tor",
    "ext",
)


BOOK_DEFAULT_TEMPLATE = {
    "abstract-algebra": "algebra_number_crypto",
    "advanced-linear-algebra": "linear_algebra",
    "advanced-ode-special-functions": "ode_pde",
    "advanced-probability": "probability",
    "algebra-foundations": "algebra_number_crypto",
    "algebraic-automata-theory": "graph_combinatorics",
    "algebraic-geometry": "geometry_topology",
    "algebraic-geometry-ii": "geometry_topology",
    "calculus-sequence": "calculus",
    "commutative-algebra": "algebra_number_crypto",
    "complex-analysis": "signal_complex",
    "complex-analysis-ii": "signal_complex",
    "computational-imaging": "numerical_image",
    "computational-imaging-ii": "numerical_image",
    "computer-vision": "numerical_image",
    "computer-vision-ii": "numerical_image",
    "convex-optimization": "machine_learning",
    "convex-optimization-ii": "machine_learning",
    "cryptography": "algebra_number_crypto",
    "cryptography-ii": "algebra_number_crypto",
    "data-science": "machine_learning",
    "data-structures-algorithms": "graph_combinatorics",
    "differential-equations": "ode_pde",
    "differential-geometry": "geometry_topology",
    "differential-geometry-ii": "geometry_topology",
    "ergodic-theory": "probability",
    "functional-analysis": "linear_algebra",
    "functional-analysis-ii": "linear_algebra",
    "galois-theory": "algebra_number_crypto",
    "game-theory": "machine_learning",
    "geometric-algebra": "geometry_topology",
    "geometry-trigonometry": "geometry_topology",
    "graph-theory-combinatorics": "graph_combinatorics",
    "graph-theory-combinatorics-ii": "graph_combinatorics",
    "harmonic-analysis": "signal_complex",
    "harmonic-analysis-ii": "signal_complex",
    "homological-algebra": "logic_finite_model",
    "information-theory": "probability",
    "lie-theory": "geometry_topology",
    "linear-algebra": "linear_algebra",
    "machine-learning": "machine_learning",
    "machine-learning-ii": "machine_learning",
    "machine-learning-systems": "machine_learning",
    "mathematical-logic": "logic_finite_model",
    "mathematical-physics": "ode_pde",
    "natural-language-processing": "machine_learning",
    "number-theory": "algebra_number_crypto",
    "number-theory-ii": "algebra_number_crypto",
    "numerical-analysis": "numerical_image",
    "numerical-pde-hpc": "numerical_image",
    "partial-differential-equations": "ode_pde",
    "probability-statistics": "probability",
    "proof-and-sets": "logic_finite_model",
    "quaternion-math": "geometry_topology",
    "real-analysis": "calculus",
    "reinforcement-learning": "machine_learning",
    "reinforcement-learning-ii": "machine_learning",
    "representation-theory": "algebra_number_crypto",
    "seminumerical-algorithms": "numerical_image",
    "set-theory-foundations": "logic_finite_model",
    "signal-processing": "signal_complex",
    "signal-processing-ii": "signal_complex",
    "stochastic-dynamics": "probability",
    "tensor-math": "linear_algebra",
    "topology": "geometry_topology",
    "topology-ii": "geometry_topology",
}


TEMPLATE_CODE: dict[str, str] = {
    "linear_algebra": r'''
import numpy as np
import matplotlib.pyplot as plt

A = np.array([[1.3, 0.7], [0.4, 1.1]])
theta = np.linspace(0, 2*np.pi, 200)
circle = np.vstack([np.cos(theta), np.sin(theta)])
image = A @ circle

print("A =")
print(A)
print("det(A) =", round(float(np.linalg.det(A)), 4))
print("rank(A) =", np.linalg.matrix_rank(A))
print("eigenvalues =", np.round(np.linalg.eigvals(A), 4))

fig, ax = plt.subplots(figsize=(5, 5))
ax.plot(circle[0], circle[1], label="unit circle")
ax.plot(image[0], image[1], label="image under A")
ax.quiver([0, 0], [0, 0], A[0], A[1], angles="xy", scale_units="xy", scale=1, color=["C2", "C3"])
ax.set_aspect("equal")
ax.axhline(0, color="0.8", linewidth=0.8)
ax.axvline(0, color="0.8", linewidth=0.8)
ax.legend()
ax.set_title("A matrix as geometry")
plt.show()
''',
    "calculus": r'''
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

x = sp.symbols("x")
f = sp.sin(x) + x**2/6
df = sp.diff(f, x)
area = sp.integrate(f, (x, 0, sp.pi))

grid = np.linspace(0, float(np.pi), 300)
fv = sp.lambdify(x, f, "numpy")(grid)
dfv = sp.lambdify(x, df, "numpy")(grid)

print("f(x) =", f)
print("f'(x) =", df)
print("Integral from 0 to pi =", sp.N(area, 8))

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(grid, fv, label="f")
ax.plot(grid, dfv, label="f'")
ax.fill_between(grid, 0, fv, alpha=0.18)
ax.set_title("Function, derivative, and accumulated area")
ax.legend()
plt.show()
''',
    "ode_pde": r'''
import numpy as np
import matplotlib.pyplot as plt

def rk4_step(f, t, y, h):
    k1 = f(t, y)
    k2 = f(t + h/2, y + h*k1/2)
    k3 = f(t + h/2, y + h*k2/2)
    k4 = f(t + h, y + h*k3)
    return y + h*(k1 + 2*k2 + 2*k3 + k4)/6

def rhs(t, y):
    return y * (1 - y/8) - 0.15

t = np.linspace(0, 12, 241)
y = np.empty_like(t)
y[0] = 1.0
for n in range(len(t)-1):
    y[n+1] = rk4_step(rhs, t[n], y[n], t[n+1]-t[n])

print("initial value =", y[0])
print("final value =", round(float(y[-1]), 4))

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(t, y)
ax.set_xlabel("t")
ax.set_ylabel("y(t)")
ax.set_title("Numerical solution of a nonlinear ODE")
plt.show()
''',
    "probability": r'''
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
n_trials = 5000
n_terms = 40
samples = rng.exponential(scale=1.0, size=(n_trials, n_terms))
standardized_means = np.sqrt(n_terms) * (samples.mean(axis=1) - 1.0)

print("sample mean of standardized means =", round(float(standardized_means.mean()), 4))
print("sample std of standardized means =", round(float(standardized_means.std()), 4))

fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(standardized_means, bins=45, density=True, alpha=0.65, label="simulation")
xs = np.linspace(-4, 4, 300)
normal_pdf = np.exp(-xs**2/2) / np.sqrt(2*np.pi)
ax.plot(xs, normal_pdf, color="black", label="N(0,1) density")
ax.set_title("A central-limit style simulation")
ax.legend()
plt.show()
''',
    "signal_complex": r'''
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 1, 512, endpoint=False)
signal = np.sin(2*np.pi*5*t) + 0.5*np.sin(2*np.pi*17*t)
freq = np.fft.rfftfreq(t.size, d=t[1]-t[0])
amp = np.abs(np.fft.rfft(signal)) / t.size
amp[1:-1] *= 2
print("bin spacing =", freq[1] - freq[0])
print("Nyquist frequency =", freq[-1])

fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(10, 3.6))
ax0.plot(t, signal)
ax0.set_title("Signal")
ax0.set_xlabel("time")
ax1.stem(freq[:40], amp[:40], basefmt=" ")
ax1.set_title("Single-sided Fourier amplitudes")
ax1.set_xlabel("frequency")
plt.tight_layout()
plt.show()
''',
    "machine_learning": r'''
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
x = np.linspace(-2, 2, 60)
y = 1.2 - 0.7*x + 0.45*x**2 + rng.normal(0, 0.2, size=x.size)
X = np.column_stack([np.ones_like(x), x, x**2])
w = np.zeros(X.shape[1])
lr = 0.04
losses = []
for _ in range(600):
    pred = X @ w
    grad = 2 * X.T @ (pred - y) / len(y)
    w -= lr * grad
    losses.append(float(np.mean((pred-y)**2)))

print("fitted weights =", np.round(w, 4))
print("final MSE =", round(losses[-1], 4))

fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(10, 3.6))
ax0.scatter(x, y, s=18, label="data")
ax0.plot(x, X @ w, color="black", label="fit")
ax0.legend()
ax0.set_title("Small regression model")
ax1.plot(losses)
ax1.set_title("Gradient descent loss")
ax1.set_xlabel("iteration")
plt.tight_layout()
plt.show()
''',
    "graph_combinatorics": r'''
import itertools
import numpy as np
import matplotlib.pyplot as plt

nodes = list(range(6))
edges = {(0,1), (0,2), (1,3), (2,3), (2,4), (3,5), (4,5)}
A = np.zeros((len(nodes), len(nodes)), dtype=int)
for i, j in edges:
    A[i, j] = A[j, i] = 1

def bfs(start):
    seen, frontier, order = {start}, [start], []
    while frontier:
        v = frontier.pop(0)
        order.append(v)
        for u in np.where(A[v] == 1)[0]:
            if int(u) not in seen:
                seen.add(int(u))
                frontier.append(int(u))
    return order

print("adjacency matrix:")
print(A)
print("BFS order from 0:", bfs(0))
print("number of triangles:", sum(A[i,j] and A[j,k] and A[i,k] for i,j,k in itertools.combinations(nodes, 3)))

pos = {i: (np.cos(2*np.pi*i/6), np.sin(2*np.pi*i/6)) for i in nodes}
fig, ax = plt.subplots(figsize=(5, 5))
for i, j in edges:
    ax.plot([pos[i][0], pos[j][0]], [pos[i][1], pos[j][1]], color="0.55")
ax.scatter([pos[i][0] for i in nodes], [pos[i][1] for i in nodes], s=180)
for i in nodes:
    ax.text(pos[i][0], pos[i][1], str(i), ha="center", va="center", color="white")
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("Finite graph model")
plt.show()
''',
    "algebra_number_crypto": r'''
import math
import sympy as sp

modulus = 11
units = [a for a in range(1, modulus) if math.gcd(a, modulus) == 1]
table = [[(a*b) % modulus for b in units] for a in units]

x = sp.symbols("x")
poly = x**4 + x + 1
values = {a: int(poly.subs(x, a) % modulus) for a in range(modulus)}
roots = [a for a, value in values.items() if value == 0]

print("units modulo", modulus, "=", units)
print("first multiplication-table row =", table[0])
print("polynomial:", poly)
print("roots modulo", modulus, "=", roots)
print("value table =", values)
''',
    "geometry_topology": r'''
X = {"a", "b", "c"}
topology = [set(), {"a"}, {"a", "b"}, X]

def is_topology(open_sets, universe):
    opens = [frozenset(s) for s in open_sets]
    open_set = set(opens)
    if frozenset() not in open_set or frozenset(universe) not in open_set:
        return False
    for u in opens:
        for v in opens:
            if u | v not in open_set or u & v not in open_set:
                return False
    return True

def closure(point_set, open_sets, universe):
    closed_sets = [set(universe) - set(o) for o in open_sets]
    containing = [c for c in closed_sets if set(point_set) <= c]
    result = set(universe)
    for c in containing:
        result &= c
    return result

print("finite topology:", topology)
print("valid topology:", is_topology(topology, X))
print("closure of {'b'}:", closure({"b"}, topology, X))
assert is_topology(topology, X)
''',
    "numerical_image": r'''
import numpy as np
import matplotlib.pyplot as plt

n = 40
u = np.zeros((n, n))
u[n//2-3:n//2+3, n//2-3:n//2+3] = 1.0
alpha = 0.18
assert alpha <= 0.25, "2D explicit heat update is unstable when alpha > 0.25"
snapshots = [u.copy()]
for _ in range(60):
    # np.roll gives periodic boundary conditions.
    lap = np.roll(u, 1, 0) + np.roll(u, -1, 0) + np.roll(u, 1, 1) + np.roll(u, -1, 1) - 4*u
    u = u + alpha * lap
snapshots.append(u.copy())
print("boundary condition: periodic")
print("stability condition alpha <= 0.25:", alpha <= 0.25)

fig, axes = plt.subplots(1, 2, figsize=(7, 3.4))
for ax, img, title in zip(axes, snapshots, ["initial array", "after diffusion"]):
    im = ax.imshow(img, cmap="viridis", vmin=0, vmax=1)
    ax.set_title(title)
    ax.axis("off")
fig.colorbar(im, ax=axes, fraction=0.046)
plt.show()
''',
    "logic_finite_model": r'''
import itertools

def implies(p, q):
    return (not p) or q

rows = []
for p, q in itertools.product([False, True], repeat=2):
    rows.append((p, q, implies(p, q), implies(not q, not p)))

print("p      q      p=>q   contrapositive")
for row in rows:
    print("{:<6} {:<6} {:<6} {:<6}".format(*map(str, row)))
print("The columns match in every finite truth assignment:", all(r[2] == r[3] for r in rows))
''',
}


CHAPTER_DEMO_CODE: dict[tuple[str, str], str] = {
    ("machine-learning", "06-classification"): r'''
import numpy as np

y_true = np.array([1, 1, 1, 0, 0, 0, 1, 0])
y_pred = np.array([1, 1, 0, 0, 1, 0, 1, 0])
tp = int(np.sum((y_true == 1) & (y_pred == 1)))
tn = int(np.sum((y_true == 0) & (y_pred == 0)))
fp = int(np.sum((y_true == 0) & (y_pred == 1)))
fn = int(np.sum((y_true == 1) & (y_pred == 0)))
accuracy = (tp + tn) / len(y_true)
precision = tp / (tp + fp)
recall = tp / (tp + fn)

print({"TP": tp, "TN": tn, "FP": fp, "FN": fn})
print("accuracy =", round(accuracy, 3))
print("precision =", round(precision, 3))
print("recall =", round(recall, 3))
assert round(accuracy, 3) == 0.75
''',
    ("data-science", "02-data-import-and-tidy-data"): r'''
import pandas as pd

raw = pd.DataFrame({
    "student": ["A", "B", "C"],
    "algebra": [87, None, 91],
    "calculus": [90, 82, None],
})
tidy = raw.melt(id_vars="student", var_name="course", value_name="score")
missing_by_course = tidy.groupby("course")["score"].apply(lambda s: s.isna().mean())

print(raw)
print(tidy)
print("missing fraction by course")
print(missing_by_course)
assert set(tidy.columns) == {"student", "course", "score"}
assert len(tidy) == 6
''',
    ("data-science", "09-time-series-workflow"): r'''
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

dates = pd.date_range("2026-01-01", periods=48, freq="W")
t = np.arange(len(dates))
trend = 0.08 * t
season = 1.5 * np.sin(2 * np.pi * t / 12)
series = pd.Series(10 + trend + season, index=dates)
rolling = series.rolling(4).mean()
print("first differences")
print(series.diff().dropna().head())
fig, ax = plt.subplots(figsize=(8, 3.6))
series.plot(ax=ax, label="observed")
rolling.plot(ax=ax, label="4-week rolling mean")
ax.set_title("Time-series workflow: trend plus seasonality")
ax.legend()
plt.show()
''',
    ("numerical-analysis", "01-floating-point-arithmetic"): r'''
import numpy as np

eps = np.finfo(float).eps
x = 1e8
bad = np.sqrt(x + 1) - np.sqrt(x)
stable = 1 / (np.sqrt(x + 1) + np.sqrt(x))
print("machine epsilon =", eps)
print("naive cancellation result =", bad)
print("stable algebraic rewrite =", stable)
print("relative error =", abs(bad - stable) / stable)
assert abs(bad - stable) / stable > 1e-9
''',
    ("numerical-analysis", "02-conditioning-and-stability"): r'''
import numpy as np

A = np.array([[1.0, 1.0], [1.0, 1.0001]])
b = np.array([2.0, 2.0001])
delta_b = np.array([0.0, 1e-6])
x = np.linalg.solve(A, b)
x_perturbed = np.linalg.solve(A, b + delta_b)
print("condition number =", round(float(np.linalg.cond(A)), 1))
print("solution =", x)
print("perturbed solution =", x_perturbed)
print("relative solution change =", np.linalg.norm(x_perturbed - x) / np.linalg.norm(x))
assert np.linalg.cond(A) > 1e4
''',
    ("computational-imaging", "02-radon-transform-and-sinograms"): r'''
import numpy as np
import matplotlib.pyplot as plt

n = 64
y, x = np.mgrid[-1:1:complex(n), -1:1:complex(n)]
phantom = ((x + 0.25)**2 + y**2 < 0.25**2).astype(float)
phantom += 0.7 * (((x - 0.25)**2 / 0.18**2 + (y + 0.1)**2 / 0.35**2) < 1)
angles = np.linspace(0, 180, 36, endpoint=False)
sinogram = []
for angle in angles:
    theta = np.deg2rad(angle)
    coord = x * np.cos(theta) + y * np.sin(theta)
    bins = np.linspace(coord.min(), coord.max(), n + 1)
    projection = np.array([phantom[(coord >= bins[i]) & (coord < bins[i + 1])].sum() for i in range(n)])
    sinogram.append(projection)
sinogram = np.array(sinogram)
print("sinogram shape =", sinogram.shape)
fig, axes = plt.subplots(1, 2, figsize=(8, 3.6))
axes[0].imshow(phantom, cmap="gray")
axes[0].set_title("phantom")
axes[1].imshow(sinogram, aspect="auto", cmap="magma", extent=[-1, 1, angles[-1], angles[0]])
axes[1].set_title("sinogram")
for ax in axes:
    ax.axis("off")
plt.tight_layout()
plt.show()
''',
    ("probability-statistics", "02-conditional-probability"): r'''
prior = 0.02
sensitivity = 0.95
false_positive = 0.08
evidence = sensitivity * prior + false_positive * (1 - prior)
posterior = sensitivity * prior / evidence
print("P(disease | positive) =", round(posterior, 4))
print("Base-rate warning: high sensitivity need not imply high posterior when prior is small.")
assert posterior < 0.25
''',
    ("differential-equations", "10-laplace-transform"): r'''
import sympy as sp

t, s = sp.symbols("t s", positive=True)
f = sp.exp(-2*t) * sp.sin(3*t)
F = sp.laplace_transform(f, t, s, noconds=True)
back = sp.inverse_laplace_transform(F, s, t)
print("f(t) =", f)
print("Laplace transform =", F)
print("inverse transform =", sp.simplify(back))
assert sp.simplify(back - f) == 0
''',
    ("abstract-algebra", "01-groups"): r'''
import math

modulus = 12
units = [a for a in range(modulus) if math.gcd(a, modulus) == 1]
table = [[(a*b) % modulus for b in units] for a in units]
identity_ok = all((1*a) % modulus == a and (a*1) % modulus == a for a in units)
inverse_ok = all(any((a*b) % modulus == 1 for b in units) for a in units)
closure_ok = all(value in units for row in table for value in row)
print("U(12) =", units)
print("closure:", closure_ok, "identity:", identity_ok, "inverses:", inverse_ok)
assert closure_ok and identity_ok and inverse_ok
''',
    ("machine-learning", "05-regularization"): r'''
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(4)
x = np.linspace(-1, 1, 30)
y = 1 + 2*x + rng.normal(0, 0.25, size=x.size)
X = np.column_stack([np.ones_like(x), x, x**2, x**3, x**4])
lambdas = [0, 0.1, 1, 10]
weights = []
for lam in lambdas:
    penalty = lam * np.eye(X.shape[1])
    penalty[0, 0] = 0
    weights.append(np.linalg.solve(X.T @ X + penalty, X.T @ y))
print("coefficient norms:", [round(float(np.linalg.norm(w[1:])), 3) for w in weights])
fig, ax = plt.subplots(figsize=(7, 4))
ax.scatter(x, y, s=18)
for lam, w in zip(lambdas, weights):
    ax.plot(x, X @ w, label=f"lambda={lam}")
ax.set_title("Regularization shrinks flexible fits")
ax.legend()
plt.show()
''',
    ("machine-learning", "07-kernels"): r'''
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-3, 3, 80)[:, None]
gamma = 0.8
K = np.exp(-gamma * (x - x.T)**2)
print("kernel matrix shape =", K.shape)
print("symmetric:", np.allclose(K, K.T))
print("minimum eigenvalue =", round(float(np.linalg.eigvalsh(K).min()), 8))
fig, ax = plt.subplots(figsize=(4.5, 4))
ax.imshow(K, cmap="viridis")
ax.set_title("RBF kernel similarity matrix")
ax.axis("off")
plt.show()
''',
    ("machine-learning", "09-neural-networks"): r'''
import numpy as np

rng = np.random.default_rng(3)
X = np.array([[0,0], [0,1], [1,0], [1,1]], dtype=float)
y = np.array([[0], [1], [1], [0]], dtype=float)
W1 = rng.normal(scale=1.0, size=(2, 4))
b1 = np.zeros((1, 4))
W2 = rng.normal(scale=1.0, size=(4, 1))
b2 = np.zeros((1, 1))
sigmoid = lambda z: 1 / (1 + np.exp(-z))
h = sigmoid(X @ W1 + b1)
pred = sigmoid(h @ W2 + b2)
loss = float(np.mean((pred - y)**2))
print("hidden activations")
print(np.round(h, 3))
print("predictions", np.round(pred.ravel(), 3))
print("MSE before training =", round(loss, 4))
''',
    ("machine-learning", "12-unsupervised-learning"): r'''
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(5)
X = np.vstack([rng.normal([-1, 0], 0.25, (30, 2)), rng.normal([1, 0.3], 0.25, (30, 2))])
centers = X[[0, -1]].copy()
for _ in range(8):
    dist = ((X[:, None, :] - centers[None, :, :])**2).sum(axis=2)
    labels = dist.argmin(axis=1)
    centers = np.vstack([X[labels == k].mean(axis=0) for k in range(2)])
print("centers =", np.round(centers, 3))
fig, ax = plt.subplots(figsize=(5, 4))
ax.scatter(X[:,0], X[:,1], c=labels)
ax.scatter(centers[:,0], centers[:,1], marker="x", s=120, color="black")
ax.set_title("Unsupervised clustering by k-means")
plt.show()
''',
}


TEMPLATE_VARY_PROMPTS: dict[str, list[str]] = {
    "linear_algebra": ["Change matrix entries.", "Compare rank, determinant, and geometric image."],
    "calculus": ["Change the function or interval.", "Compare symbolic derivative/integral with the plot."],
    "ode_pde": ["Change step size, initial value, or right-hand side.", "Check whether qualitative behavior persists."],
    "probability": ["Change sample size or distribution.", "Watch convergence and variability."],
    "signal_complex": ["Change sample rate and signal frequencies.", "Check bin spacing, Nyquist, and amplitude scaling."],
    "machine_learning": ["Change labels/features or learning rate.", "Compare metric or loss changes."],
    "graph_combinatorics": ["Change edges or start node.", "Check which graph invariants change."],
    "algebra_number_crypto": ["Change modulus, operation, or polynomial.", "Check closure, inverses, roots, or congruences."],
    "geometry_topology": ["Change the parametrized object or rotation.", "Check which geometric quantities stay invariant."],
    "numerical_image": ["Change alpha, boundary condition, or iteration count.", "Check stability and boundary artifacts."],
    "logic_finite_model": ["Change proposition formulas or finite domain.", "Check which rows witness failure."],
}


def slug_text(*parts: str) -> str:
    return " ".join(parts).lower().replace("_", "-")


def normalized_tokens(text: str) -> tuple[str, set[str], str]:
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return " ".join(tokens), set(tokens), " ".join(tokens)


def keyword_score(text: str, keywords: tuple[str, ...]) -> int:
    normalized, token_set, phrase_text = normalized_tokens(text)
    score = 0
    for keyword in keywords:
        key_tokens = re.findall(r"[a-z0-9]+", keyword.lower())
        if not key_tokens:
            continue
        if len(key_tokens) == 1:
            token = key_tokens[0]
            if token in token_set or f"{token}s" in token_set:
                score += 1
        elif " ".join(key_tokens) in phrase_text:
            score += 1
    return score


def compact_id_list(path: Path) -> list[str]:
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return []
    if isinstance(data, list):
        return [str(item.get("id", "")) for item in data if isinstance(item, dict) and item.get("id")]
    if isinstance(data, dict):
        ids: list[str] = []
        for value in data.values():
            if isinstance(value, list):
                ids.extend(str(item.get("id", "")) for item in value if isinstance(item, dict) and item.get("id"))
        return ids
    return []


def strip_markdown(text: str) -> str:
    text = re.sub(r"<!--.*?-->", "", text)
    text = re.sub(r"^\s*>\s?", "", text, flags=re.MULTILINE)
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"`([^`]*)`", r"\1", text)
    return text.strip()


def section_text(markdown: str, heading: str) -> str:
    pattern = rf"^##+\s+{re.escape(heading)}\s*$"
    match = re.search(pattern, markdown, flags=re.MULTILINE)
    if not match:
        return ""
    start = match.end()
    next_heading = re.search(r"^##+\s+", markdown[start:], flags=re.MULTILINE)
    end = start + next_heading.start() if next_heading else len(markdown)
    return strip_markdown(markdown[start:end])


def bullet_section(markdown: str, heading: str, limit: int = 6) -> list[str]:
    body = section_text(markdown, heading)
    bullets: list[str] = []
    for line in body.splitlines():
        line = line.strip()
        if line.startswith("- "):
            bullets.append(strip_markdown(line[2:]))
        if len(bullets) >= limit:
            break
    return bullets


def callout_titles(markdown: str, limit: int = 6) -> list[str]:
    titles: list[str] = []
    for match in re.finditer(r"^\s*>\s*\[!(def|thm)\]\s+(.+?)(?:\s+\{#.+?\})?\s*$", markdown, flags=re.MULTILINE):
        kind = "definition" if match.group(1) == "def" else "theorem"
        title = strip_markdown(match.group(2))
        titles.append(f"{kind}: {title}")
        if len(titles) >= limit:
            break
    return titles


def example_items(data: Any) -> list[dict[str, Any]]:
    if isinstance(data, list):
        return [item for item in data if isinstance(item, dict)]
    if isinstance(data, dict):
        for key in ("examples", "worked_examples", "items"):
            value = data.get(key)
            if isinstance(value, list):
                return [item for item in value if isinstance(item, dict)]
        for value in data.values():
            if isinstance(value, list) and all(isinstance(item, dict) for item in value):
                return value
    return []


def load_examples(path: Path, limit: int | None = None) -> list[dict[str, str]]:
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return []
    items = example_items(data)
    examples: list[dict[str, str]] = []
    for item in items:
        examples.append(
            {
                "id": str(item.get("id", "")),
                "problem": strip_markdown(str(item.get("problem", ""))),
                "setup": strip_markdown(str(item.get("setup", ""))),
                "answer": strip_markdown(str(item.get("answer", ""))),
                "check": strip_markdown(str(item.get("check", ""))),
            }
        )
        if limit is not None and len(examples) >= limit:
            break
    return examples


def load_chapter_context(chapter_dir: Path) -> dict[str, Any]:
    chapter_md = chapter_dir / "chapter.md"
    markdown = chapter_md.read_text(encoding="utf-8") if chapter_md.exists() else ""
    anchors = callout_titles(markdown)
    concepts = bullet_section(markdown, "Load-Bearing Concepts")
    if not concepts:
        concepts = bullet_section(markdown, "Learning Targets")
    if not concepts:
        concepts = anchors[:6]
    return {
        "question": section_text(markdown, "Question"),
        "concepts": concepts,
        "anchors": anchors,
        "examples": load_examples(chapter_dir / "examples.json"),
    }


def markdown_list(items: list[str], empty: str) -> str:
    if not items:
        return f"- {empty}"
    return "\n".join(f"- {item}" for item in items)


def example_markdown(examples: list[dict[str, str]]) -> str:
    if not examples:
        return "No structured examples were found in `examples.json`."
    blocks: list[str] = []
    for example in examples:
        parts = [f"### {example['id'] or 'example'}"]
        for label in ("problem", "setup", "answer", "check"):
            value = example.get(label, "")
            if value:
                parts.append(f"**{label.title()}.** {value}")
        blocks.append("\n\n".join(parts))
    return "\n\n".join(blocks)


def examples_data_code(examples: list[dict[str, str]]) -> str:
    payload = json.dumps(examples, indent=2, ensure_ascii=False)
    return (
        f"chapter_examples = {payload}\n"
        "print('Loaded', len(chapter_examples), 'chapter examples')\n"
        "for ex in chapter_examples:\n"
        "    print('\\n' + ex.get('id', 'example'))\n"
        "    print('problem:', ex.get('problem', '')[:240])\n"
        "    print('check:', ex.get('check', '')[:240])"
    )


def classify(book_slug: str, chapter: dict[str, Any], chapter_dir: Path) -> tuple[str | None, str, str]:
    chapter_id = str(chapter.get("id", ""))
    title = str(chapter.get("title", chapter_id))
    exact_demo = CHAPTER_DEMO_CODE.get((book_slug, chapter_id))
    if exact_demo is not None:
        default_template = BOOK_DEFAULT_TEMPLATE.get(book_slug) or "logic_finite_model"
        for template, label, rationale, _ in TOPIC_RULES:
            if template == default_template:
                return template, label, rationale
    bits = [chapter_id, title]
    text = slug_text(*bits)
    raw_signal = max(keyword_score(text, keywords) for _, _, _, keywords in TOPIC_RULES)
    if keyword_score(text, SKIP_PROOF_ONLY_KEYWORDS) and raw_signal == 0:
        return None, "skip-proof-only", "No natural computational, visual, finite, or numerical demonstration was detected."
    if raw_signal == 0:
        return None, "skip-proof-only", "No chapter-specific computational keyword matched."
    default_template = BOOK_DEFAULT_TEMPLATE.get(book_slug)
    best: tuple[str, str, str, float] | None = None
    for template, label, rationale, keywords in TOPIC_RULES:
        score = float(keyword_score(text, keywords))
        if template == default_template:
            score += 0.25
        if score and (best is None or score > best[3]):
            best = (template, label, rationale, score)
    if best:
        return best[0], best[1], best[2]
    return None, "skip-proof-only", "No strong computational keyword matched."


def demo_code_for(book_slug: str, chapter_id: str, template: str) -> str:
    return CHAPTER_DEMO_CODE.get((book_slug, chapter_id), TEMPLATE_CODE[template])


def vary_prompt_for(template: str) -> str:
    prompts = TEMPLATE_VARY_PROMPTS.get(template, ["Change parameters.", "Compare with the chapter text."])
    return "\n".join(f"- {prompt}" for prompt in prompts)


def markdown_cell(source: str) -> dict[str, Any]:
    return {"cell_type": "markdown", "metadata": {}, "source": source.splitlines(keepends=True)}


def code_cell(source: str) -> dict[str, Any]:
    clean = source.strip("\n") + "\n"
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": clean.splitlines(keepends=True),
    }


def notebook_for(
    book_slug: str,
    book_title: str,
    chapter: dict[str, Any],
    template: str,
    label: str,
    rationale: str,
    example_ids: list[str],
    context: dict[str, Any],
) -> dict[str, Any]:
    chapter_id = str(chapter["id"])
    chapter_title = str(chapter.get("title", chapter_id))
    examples_note = ", ".join(example_ids[:6]) if example_ids else "none recorded"
    if len(example_ids) > 6:
        examples_note += f", and {len(example_ids) - 6} more"
    cells = [
        markdown_cell(
            f"# {chapter_title}\n\n"
            f"Companion notebook for `{book_slug}/chapters/{chapter_id}/chapter.md`.\n\n"
            f"Label: `{label}`. Template: `{template}`. {rationale}\n\n"
            "These cells are demonstrations, not replacements for the chapter proof or prose."
        ),
        markdown_cell(
            "## Chapter hooks\n\n"
            f"- Book: {book_title}\n"
            f"- Chapter id: `{chapter_id}`\n"
            f"- Example ids available in metadata: {examples_note}\n"
            "- Change the parameters below to test nearby cases."
        ),
        markdown_cell(
            "## Reading Map\n\n"
            f"**Question.** {context.get('question') or 'No question section found.'}\n\n"
            "**Load-bearing concepts.**\n\n"
            f"{markdown_list(context.get('concepts', []), 'No explicit concept list found.')}\n\n"
            "**Definitions and tests to keep beside the computation.**\n\n"
            f"{markdown_list(context.get('anchors', []), 'No definition/theorem callouts found.')}"
        ),
        markdown_cell(
            "## Chapter Examples\n\n"
            "These are copied from the chapter sidecar metadata so the computation stays tied to the text.\n\n"
            f"{example_markdown(context.get('examples', []))}"
        ),
        code_cell(
            "import numpy as np\n"
            "import sympy as sp\n"
            "import matplotlib.pyplot as plt\n\n"
            "np.set_printoptions(precision=4, suppress=True)\n"
            "plt.rcParams.update({'figure.dpi': 120})\n"
            "print('Notebook setup complete.')"
        ),
        code_cell(examples_data_code(context.get("examples", []))),
        markdown_cell("## Demonstration\n\nRun the cell and inspect how the computed object changes as parameters change."),
        code_cell(demo_code_for(book_slug, chapter_id, template)),
        markdown_cell(
            "## What to vary\n\n"
            f"{vary_prompt_for(template)}\n"
            "- Check which qualitative facts stay stable.\n"
            "- Compare the computation with the chapter's definitions and examples.\n"
            "- Write one sentence naming what the code verifies and what it does not prove."
        ),
    ]
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {
                "codemirror_mode": {"name": "ipython", "version": 3},
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
            },
            "summa_mathematica": {
                "book": book_slug,
                "chapter": chapter_id,
                "generator": GENERATOR,
                "label": label,
                "template": template,
            },
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def discover_books(selected: set[str] | None = None) -> list[tuple[Path, dict[str, Any]]]:
    books: list[tuple[Path, dict[str, Any]]] = []
    for book_json in sorted(ROOT.glob("*/book.json")):
        book_dir = book_json.parent
        if book_dir.name == "_template":
            continue
        if selected and book_dir.name not in selected:
            continue
        try:
            data = json.loads(book_json.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise SystemExit(f"Invalid JSON in {book_json}: {exc}") from exc
        books.append((book_dir, data))
    return books


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def generate(selected: set[str] | None, dry_run: bool) -> dict[str, Any]:
    generated_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    manifest: dict[str, Any] = {
        "version": 1,
        "generated_at": generated_at,
        "generator": GENERATOR,
        "books": [],
        "totals": {"books": 0, "chapters": 0, "notebooks": 0},
    }

    for book_dir, book in discover_books(selected):
        book_slug = str(book.get("slug", book_dir.name))
        book_title = str(book.get("title", book_slug.replace("-", " ").title()))
        chapters = list(book.get("chapters", []))
        if not dry_run:
            built_dir = book_dir / "notebooks" / "built"
            if built_dir.exists():
                for old_notebook in built_dir.glob("*.ipynb"):
                    old_notebook.unlink()
        book_entry = {
            "slug": book_slug,
            "title": book_title,
            "notebook_dir": f"{book_slug}/notebooks/built",
            "chapters": [],
        }
        for chapter in chapters:
            if not isinstance(chapter, dict) or not chapter.get("id"):
                continue
            chapter_id = str(chapter["id"])
            chapter_dir = book_dir / "chapters" / chapter_id
            template, label, rationale = classify(book_slug, chapter, chapter_dir)
            example_ids = compact_id_list(chapter_dir / "examples.json")
            rel_path = Path(book_slug) / "notebooks" / "built" / f"{chapter_id}.ipynb"
            if template is not None:
                abs_path = ROOT / rel_path
                if not dry_run:
                    context = load_chapter_context(chapter_dir)
                    nb = notebook_for(book_slug, book_title, chapter, template, label, rationale, example_ids, context)
                    write_json(abs_path, nb)
            book_entry["chapters"].append(
                {
                    "chapter": chapter_id,
                    "title": str(chapter.get("title", chapter_id)),
                    "notebook": str(rel_path).replace("\\", "/") if template is not None else None,
                    "label": label,
                    "template": template,
                    "rationale": rationale,
                    "example_ids": example_ids,
                }
            )
        manifest["books"].append(book_entry)

    manifest["totals"]["books"] = len(manifest["books"])
    manifest["totals"]["chapters"] = sum(len(book["chapters"]) for book in manifest["books"])
    manifest["totals"]["notebooks"] = sum(
        1 for book in manifest["books"] for chapter in book["chapters"] if chapter["notebook"]
    )
    manifest["totals"]["skipped"] = manifest["totals"]["chapters"] - manifest["totals"]["notebooks"]
    if not dry_run:
        for book in manifest["books"]:
            write_json(ROOT / book["slug"] / "notebooks" / "manifest.json", book)
        write_json(ROOT / "notebook-manifest.json", manifest)
        summary = [
            "# Notebook Manifest",
            "",
            f"Generated by `{GENERATOR}` at `{generated_at}`.",
            "",
            f"- Books: {manifest['totals']['books']}",
            f"- Chapters: {manifest['totals']['chapters']}",
            f"- Notebooks: {manifest['totals']['notebooks']}",
            f"- Proof-only skipped: {manifest['totals']['skipped']}",
            "",
            "Each generated notebook lives at `<book>/notebooks/built/<chapter>.ipynb` and records its label/template in notebook metadata.",
            "",
        ]
        (ROOT / "notebook-manifest.md").write_text("\n".join(summary), encoding="utf-8")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--book", action="append", help="Generate only this book slug. Repeatable.")
    parser.add_argument("--dry-run", action="store_true", help="Report counts without writing files.")
    args = parser.parse_args()

    selected = set(args.book) if args.book else None
    manifest = generate(selected, args.dry_run)
    print(
        "Generated"
        if not args.dry_run
        else "Would generate",
        manifest["totals"]["notebooks"],
        "notebooks across",
        manifest["totals"]["books"],
        "books.",
    )


if __name__ == "__main__":
    main()
