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
    "advanced-probability": "stochastic_process",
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
    "computer-vision": "computer_vision",
    "computer-vision-ii": "computer_vision",
    "convex-optimization": "convex_optimization",
    "convex-optimization-ii": "convex_optimization",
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
    "game-theory": "game_theory",
    "geometric-algebra": "geometry_topology",
    "geometry-trigonometry": "geometry_topology",
    "graph-theory-combinatorics": "graph_combinatorics",
    "graph-theory-combinatorics-ii": "graph_combinatorics",
    "harmonic-analysis": "signal_complex",
    "harmonic-analysis-ii": "signal_complex",
    "homological-algebra": "logic_finite_model",
    "information-theory": "information_theory",
    "lie-theory": "geometry_topology",
    "linear-algebra": "linear_algebra",
    "machine-learning": "machine_learning",
    "machine-learning-ii": "structured_ml",
    "machine-learning-systems": "ml_systems",
    "mathematical-logic": "logic_finite_model",
    "mathematical-physics": "ode_pde",
    "natural-language-processing": "natural_language_processing",
    "number-theory": "algebra_number_crypto",
    "number-theory-ii": "algebra_number_crypto",
    "numerical-analysis": "numerical_image",
    "numerical-pde-hpc": "numerical_image",
    "partial-differential-equations": "ode_pde",
    "probability-statistics": "probability",
    "proof-and-sets": "logic_finite_model",
    "quaternion-math": "geometry_topology",
    "real-analysis": "calculus",
    "reinforcement-learning": "reinforcement_learning",
    "reinforcement-learning-ii": "reinforcement_learning",
    "representation-theory": "algebra_number_crypto",
    "seminumerical-algorithms": "seminumerical_algorithms",
    "set-theory-foundations": "logic_finite_model",
    "signal-processing": "signal_complex",
    "signal-processing-ii": "signal_complex",
    "stochastic-dynamics": "probability",
    "tensor-math": "linear_algebra",
    "topology": "geometry_topology",
    "topology-ii": "geometry_topology",
}


APPLIED_DEFAULT_BOOKS = {
    "computer-vision",
    "computer-vision-ii",
    "convex-optimization",
    "convex-optimization-ii",
    "advanced-probability",
    "game-theory",
    "information-theory",
    "machine-learning-ii",
    "machine-learning-systems",
    "natural-language-processing",
    "reinforcement-learning",
    "reinforcement-learning-ii",
    "seminumerical-algorithms",
}


EXACT_ONLY_BOOKS = {
    "abstract-algebra",
    "advanced-linear-algebra",
    "advanced-ode-special-functions",
    "advanced-probability",
    "algebra-foundations",
    "algebraic-automata-theory",
    "algebraic-geometry",
    "algebraic-geometry-ii",
    "calculus-sequence",
    "commutative-algebra",
    "complex-analysis",
    "complex-analysis-ii",
    "computational-imaging",
    "computational-imaging-ii",
    "computer-vision",
    "computer-vision-ii",
    "convex-optimization",
    "convex-optimization-ii",
    "cryptography",
    "cryptography-ii",
    "data-structures-algorithms",
    "differential-equations",
    "differential-geometry",
    "differential-geometry-ii",
    "ergodic-theory",
    "functional-analysis",
    "functional-analysis-ii",
    "galois-theory",
    "game-theory",
    "geometry-trigonometry",
    "graph-theory-combinatorics",
    "graph-theory-combinatorics-ii",
    "harmonic-analysis",
    "harmonic-analysis-ii",
    "homological-algebra",
    "information-theory",
    "linear-algebra",
    "machine-learning",
    "machine-learning-ii",
    "machine-learning-systems",
    "mathematical-logic",
    "natural-language-processing",
    "number-theory",
    "number-theory-ii",
    "numerical-analysis",
    "numerical-pde-hpc",
    "partial-differential-equations",
    "proof-and-sets",
    "quaternion-math",
    "real-analysis",
    "reinforcement-learning",
    "reinforcement-learning-ii",
    "representation-theory",
    "seminumerical-algorithms",
    "set-theory-foundations",
    "signal-processing",
    "signal-processing-ii",
    "tensor-math",
    "topology",
    "topology-ii",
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
    "convex_optimization": r'''
import numpy as np
import matplotlib.pyplot as plt

def f(point):
    x, y = point
    return (x - 1)**2 + 4*(y + 0.5)**2

def grad(point):
    x, y = point
    return np.array([2*(x - 1), 8*(y + 0.5)])

x = np.array([-2.0, 1.5])
path = [x.copy()]
for _ in range(30):
    x = x - 0.12 * grad(x)
    path.append(x.copy())
path = np.array(path)
print("final point =", np.round(path[-1], 4))
print("final objective =", round(float(f(path[-1])), 6))
fig, ax = plt.subplots(figsize=(5, 4))
xx, yy = np.meshgrid(np.linspace(-2.2, 2.2, 80), np.linspace(-1.8, 1.8, 80))
zz = (xx - 1)**2 + 4*(yy + 0.5)**2
ax.contour(xx, yy, zz, levels=18)
ax.plot(path[:,0], path[:,1], marker="o", ms=2)
ax.set_title("Convex optimization: descent path")
plt.show()
''',
    "reinforcement_learning": r'''
import numpy as np

states = ["s0", "s1"]
actions = ["left", "right"]
Q = np.zeros((2, 2))
alpha, gamma = 0.5, 0.9
transition = (0, 1, 1.0, 1)  # s, a, reward, next_s
s, a, reward, next_s = transition
target = reward + gamma * Q[next_s].max()
Q[s, a] += alpha * (target - Q[s, a])
print("Q-table after one update")
print(Q)
print("Bellman target =", target)
assert Q[0, 1] == 0.5
''',
    "natural_language_processing": r'''
import math
from collections import Counter

docs = [
    "proof search parses syntax",
    "syntax trees support parsing",
    "search ranks parsed documents",
]
tokens = [doc.split() for doc in docs]
df = Counter(term for doc in tokens for term in set(doc))
query = "syntax search".split()
scores = []
for doc_tokens in tokens:
    tf = Counter(doc_tokens)
    score = sum(tf[q] * math.log((1 + len(docs)) / (1 + df[q])) for q in query)
    scores.append(score)
print("document frequencies:", dict(df))
print("query scores:", [round(s, 3) for s in scores])
print("best document:", docs[max(range(len(scores)), key=scores.__getitem__)])
''',
    "information_theory": r'''
import math

def entropy(probs):
    return -sum(p * math.log2(p) for p in probs if p)

px = [0.5, 0.5]
channel = [[0.9, 0.1], [0.2, 0.8]]
py = [sum(px[x] * channel[x][y] for x in range(2)) for y in range(2)]
hy = entropy(py)
hy_given_x = sum(px[x] * entropy(channel[x]) for x in range(2))
mutual_info = hy - hy_given_x
print("H(Y) =", round(hy, 4))
print("H(Y|X) =", round(hy_given_x, 4))
print("I(X;Y) =", round(mutual_info, 4))
assert mutual_info >= 0
''',
    "ml_systems": r'''
import numpy as np

rng = np.random.default_rng(23)
baseline_latency = rng.normal(80, 8, size=200)
candidate_latency = rng.normal(95, 15, size=200)
baseline_p95 = np.percentile(baseline_latency, 95)
candidate_p95 = np.percentile(candidate_latency, 95)
rollback = candidate_p95 > 120
print("baseline p95 latency =", round(float(baseline_p95), 2))
print("candidate p95 latency =", round(float(candidate_p95), 2))
print("rollback triggered:", rollback)
''',
    "computer_vision": r'''
import numpy as np
import matplotlib.pyplot as plt

n = 64
image = np.zeros((n, n))
image[18:46, 24:40] = 1.0
gx = np.zeros_like(image)
gy = np.zeros_like(image)
gx[:, 1:-1] = (image[:, 2:] - image[:, :-2]) / 2
gy[1:-1, :] = (image[2:, :] - image[:-2, :]) / 2
edges = np.hypot(gx, gy)
print("edge pixels above threshold =", int((edges > 0.2).sum()))
fig, axes = plt.subplots(1, 2, figsize=(7, 3.4))
axes[0].imshow(image, cmap="gray")
axes[0].set_title("synthetic image")
axes[1].imshow(edges, cmap="magma")
axes[1].set_title("gradient magnitude")
for ax in axes:
    ax.axis("off")
plt.show()
''',
    "stochastic_process": r'''
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
dt = 0.01
increments = rng.normal(0.0, np.sqrt(dt), size=400)
path = np.r_[0.0, np.cumsum(increments)]
print("increment variance target =", dt)
print("sample increment variance =", round(float(np.var(increments, ddof=1)), 5))
print("B_4 - B_1 variance target in chapter units: 3")
fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(np.arange(path.size) * dt, path)
ax.set_title("Brownian-style Gaussian increments")
ax.set_xlabel("time")
plt.show()
''',
    "game_theory": r'''
import numpy as np

# Matching pennies: row payoff. Row is indifferent when column plays heads with q=1/2.
payoff = np.array([[1, -1], [-1, 1]])
q = 0.5
row_expected = payoff @ np.array([q, 1-q])
print("row expected payoff by action:", row_expected)
print("mixed equilibrium q for column heads:", q)
print("row indifferent:", np.isclose(row_expected[0], row_expected[1]))
assert np.isclose(row_expected[0], row_expected[1])
''',
    "structured_ml": r'''
import numpy as np

tokens = ["can", "fish"]
tags = ["N", "V"]
emission = np.array([[0.7, 0.4], [0.3, 0.6]])  # rows tokens, cols tags
transition = np.array([[0.4, 0.6], [0.7, 0.3]])
score = np.zeros_like(emission)
back = np.zeros_like(emission, dtype=int)
score[0] = emission[0]
for t in range(1, len(tokens)):
    for j in range(len(tags)):
        candidates = score[t-1] * transition[:, j] * emission[t, j]
        back[t, j] = int(np.argmax(candidates))
        score[t, j] = candidates[back[t, j]]
last = int(np.argmax(score[-1]))
sequence = [last]
for t in range(len(tokens)-1, 0, -1):
    sequence.append(int(back[t, sequence[-1]]))
sequence = list(reversed(sequence))
print("Viterbi tag sequence:", [tags[i] for i in sequence])
print("best structured score =", round(float(score[-1, last]), 4))
''',
    "seminumerical_algorithms": r'''
def lcg(seed, a=5, c=1, m=16, count=20):
    x = seed
    out = []
    for _ in range(count):
        x = (a*x + c) % m
        out.append(x)
    return out

seq = lcg(0)
first_repeat = seq.index(seq[0], 1) if seq[0] in seq[1:] else len(seq)
print("LCG sequence:", seq[:16])
print("observed period from seed 0:", first_repeat)
print("full-period modulus:", 16)
assert first_repeat == 16
''',
}


CHAPTER_DEMO_CODE: dict[tuple[str, str], str] = {
    ("algebra-foundations", "13-sequences-and-series"): r'''
import numpy as np

arithmetic = 7 + 4*np.arange(8)
geometric = 3 * 2**np.arange(8)
print("arithmetic terms:", arithmetic)
print("common difference:", np.diff(arithmetic))
print("geometric terms:", geometric)
print("common ratio:", geometric[1:] / geometric[:-1])
assert np.all(np.diff(arithmetic) == 4)
assert np.all(geometric[1:] / geometric[:-1] == 2)
''',
    ("complex-analysis", "03-cauchy-riemann-equations"): r'''
import sympy as sp

x, y = sp.symbols("x y", real=True)
u = x**2 - y**2
v = 2*x*y
ux, uy = sp.diff(u, x), sp.diff(u, y)
vx, vy = sp.diff(v, x), sp.diff(v, y)
print("u_x =", ux, "v_y =", vy)
print("u_y =", uy, "-v_x =", -vx)
print("Cauchy-Riemann holds:", sp.simplify(ux - vy) == 0 and sp.simplify(uy + vx) == 0)
assert sp.simplify(ux - vy) == 0 and sp.simplify(uy + vx) == 0
''',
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
    ("data-science", "03-data-cleaning-and-missingness"): r'''
import numpy as np
import pandas as pd

data = pd.DataFrame({
    "student": ["A", "B", "C", "D", "E"],
    "study_hours": [4.0, np.nan, 6.5, 3.0, np.nan],
    "score": [78, 82, np.nan, 70, 88],
    "group": ["first_year", "first_year", "senior", "senior", "senior"],
})
missing_report = data.isna().mean()
clean = data.copy()
clean["study_hours"] = clean.groupby("group")["study_hours"].transform(lambda s: s.fillna(s.median()))
clean = clean.dropna(subset=["score"])

print("missing fraction by column")
print(missing_report)
print("cleaned analysis table")
print(clean)
print("cleaning certificate: record missingness before imputing or dropping rows")
assert missing_report["study_hours"] == 0.4
assert clean["study_hours"].isna().sum() == 0
''',
    ("data-science", "04-exploratory-data-analysis"): r'''
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "hours": [1, 2, 2.5, 3, 4, 5, 5.5, 6],
    "score": [55, 58, 60, 63, 68, 72, 75, 78],
    "cohort": ["A", "A", "B", "A", "B", "B", "A", "B"],
})
summary = data.groupby("cohort")["score"].agg(["count", "mean", "std"])
correlation = data["hours"].corr(data["score"])
print("grouped EDA summary")
print(summary)
print("hours-score correlation =", round(float(correlation), 3))

fig, axes = plt.subplots(1, 2, figsize=(8, 3.4))
axes[0].hist(data["score"], bins=5, edgecolor="black")
axes[0].set_title("Score distribution")
axes[1].scatter(data["hours"], data["score"], c=(data["cohort"] == "B"))
axes[1].set_title("Hours vs score")
plt.tight_layout()
plt.show()
assert correlation > 0.95
''',
    ("data-science", "05-visualization-workflows"): r'''
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "method": ["baseline", "new"],
    "mean_score": [72, 78],
    "standard_error": [2.5, 3.0],
})
data["lower"] = data["mean_score"] - 2 * data["standard_error"]
data["upper"] = data["mean_score"] + 2 * data["standard_error"]

print(data)
print("visualization certificate: include uncertainty and honest axis context")

fig, axes = plt.subplots(1, 2, figsize=(8, 3.4))
axes[0].bar(data["method"], data["mean_score"], yerr=2 * data["standard_error"], capsize=4)
axes[0].set_ylim(0, 90)
axes[0].set_title("Contextual scale")
axes[1].bar(data["method"], data["mean_score"], yerr=2 * data["standard_error"], capsize=4)
axes[1].set_ylim(70, 82)
axes[1].set_title("Truncated scale: needs warning")
plt.tight_layout()
plt.show()
assert data.loc[1, "lower"] < data.loc[0, "upper"]
''',
    ("data-science", "06-resampling-and-experiments"): r'''
import numpy as np

rng = np.random.default_rng(6)
treatment = np.array([9, 11, 10, 13, 12, 14, 15, 10])
control = np.array([7, 8, 9, 8, 10, 9, 7, 8])
observed_lift = treatment.mean() - control.mean()

combined = np.r_[treatment, control]
permutation_lifts = []
for _ in range(5000):
    shuffled = rng.permutation(combined)
    permutation_lifts.append(shuffled[:len(treatment)].mean() - shuffled[len(treatment):].mean())
permutation_lifts = np.array(permutation_lifts)
p_value = np.mean(np.abs(permutation_lifts) >= abs(observed_lift))

bootstrap_lifts = []
for _ in range(5000):
    t_resample = rng.choice(treatment, len(treatment), replace=True)
    c_resample = rng.choice(control, len(control), replace=True)
    bootstrap_lifts.append(t_resample.mean() - c_resample.mean())
ci = np.quantile(bootstrap_lifts, [0.025, 0.975])

print("observed treatment-control lift =", round(observed_lift, 3))
print("randomization p-value =", round(float(p_value), 4))
print("bootstrap 95% interval =", np.round(ci, 3))
print("experiment check: resampling keeps group sizes fixed under the null")
assert observed_lift > 0
assert ci[0] > 0
''',
    ("data-science", "07-regression-workflow"): r'''
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "study_hours": [1, 2, 3, 4, 5, 6],
    "score": [52, 57, 63, 67, 72, 78],
})
X = np.c_[np.ones(len(data)), data["study_hours"]]
beta = np.linalg.lstsq(X, data["score"], rcond=None)[0]
data["fitted"] = X @ beta
data["residual"] = data["score"] - data["fitted"]

print("regression coefficients intercept/slope =", np.round(beta, 3))
print(data)
print("residual sum =", round(float(data["residual"].sum()), 10))

fig, axes = plt.subplots(1, 2, figsize=(8, 3.4))
axes[0].scatter(data["study_hours"], data["score"], label="observed")
axes[0].plot(data["study_hours"], data["fitted"], color="black", label="least-squares fit")
axes[0].set_title("Regression workflow")
axes[0].legend()
axes[1].axhline(0, color="black", linewidth=1)
axes[1].scatter(data["study_hours"], data["residual"], color="tab:red")
axes[1].set_title("Residual check")
plt.tight_layout()
plt.show()
assert abs(float(data["residual"].sum())) < 1e-10
assert beta[1] > 0
''',
    ("data-science", "08-classification-clustering-and-recommendation"): r'''
import numpy as np
import pandas as pd

points = pd.DataFrame({
    "x": [0.1, 0.2, 0.15, 2.0, 2.2, 1.9],
    "y": [0.0, 0.1, 0.2, 2.1, 1.9, 2.2],
    "label": [0, 0, 0, 1, 1, 1],
})
centroids = points.groupby("label")[["x", "y"]].mean()
new_point = np.array([1.8, 2.0])
distances = np.linalg.norm(centroids.to_numpy() - new_point, axis=1)
predicted_label = int(centroids.index[np.argmin(distances)])

ratings = np.array([
    [5, 4, 0, 0],
    [4, 5, 0, 1],
    [0, 1, 5, 4],
])
target = ratings[0]
candidate = ratings[1]
cosine = np.dot(target, candidate) / (np.linalg.norm(target) * np.linalg.norm(candidate))

print("cluster centroids")
print(centroids)
print("nearest-centroid classification for", new_point, "=", predicted_label)
print("user-user recommendation similarity =", round(float(cosine), 3))
print("workflow check: classification labels, cluster distances, and recommendation similarity answer different questions")
assert predicted_label == 1
assert cosine > 0.7
''',
    ("data-science", "09-time-series-workflow"): r'''
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

dates = pd.date_range("2026-01-01", periods=36, freq="ME")
t = np.arange(len(dates))
trend = 0.18 * t
season = 2.0 * np.sin(2 * np.pi * t / 12)
series = pd.Series(50 + trend + season, index=dates, name="monthly_metric")
features = pd.DataFrame({
    "observed": series,
    "first_difference": series.diff(),
    "seasonal_difference": series.diff(12),
    "six_month_mean": series.rolling(6).mean(),
})

print("first-difference check")
print(features[["observed", "first_difference", "seasonal_difference"]].dropna().head())
print("workflow warning: trend, seasonality, and time order are not interchangeable rows")
fig, ax = plt.subplots(figsize=(8, 3.6))
features["observed"].plot(ax=ax, label="observed")
features["six_month_mean"].plot(ax=ax, label="6-month rolling mean")
ax.set_title("Time-series workflow: trend, seasonality, and differencing")
ax.legend()
plt.show()
assert features["seasonal_difference"].dropna().mean() > 0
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
    ("numerical-analysis", "05-numerical-differentiation"): r'''
import numpy as np

f = np.sin
x0 = 1.0
truth = np.cos(x0)
for h in [1e-1, 1e-2, 1e-3, 1e-4]:
    forward = (f(x0 + h) - f(x0)) / h
    central = (f(x0 + h) - f(x0 - h)) / (2*h)
    print(h, "forward err", abs(forward - truth), "central err", abs(central - truth))
assert abs((f(x0+1e-3)-f(x0-1e-3))/(2e-3) - truth) < 1e-6
''',
    ("numerical-analysis", "08-eigenvalue-computation"): r'''
import numpy as np

A = np.array([[2.0, 1.0], [1.0, 2.0]])
v = np.array([1.0, 0.0])
for step in range(4):
    w = A @ v
    v = w / np.linalg.norm(w)
    rayleigh = float(v @ A @ v)
    residual = np.linalg.norm(A @ v - rayleigh * v)
    print(f"power step {step + 1}: v={np.round(v, 4)}, Rayleigh={rayleigh:.6f}, residual={residual:.6f}")

diagonal = np.diag([3.0, 1.0])
u = np.array([1.0, 1.0])
u = diagonal @ u
u = u / u[0]
print("diag(3,1) one-step direction =", u)
print("eigen residual certifies approximate eigenpair:", residual < 0.1)
assert rayleigh > 2.9
assert residual < 0.1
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
    ("computational-imaging", "07-regularization"): r'''
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(2)
n = 60
x = np.zeros(n)
x[18:42] = 1.0
kernel = np.array([0.2, 0.6, 0.2])
A = np.zeros((n, n))
for i in range(n):
    for offset, value in zip([-1, 0, 1], kernel):
        j = i + offset
        if 0 <= j < n:
            A[i, j] += value
y = A @ x + rng.normal(0, 0.05, n)
for lam in [0.0, 0.1, 1.0]:
    recon = np.linalg.solve(A.T @ A + lam*np.eye(n), A.T @ y)
    plt.plot(recon, label=f"lambda={lam}")
plt.plot(x, "k--", label="truth")
plt.title("Tikhonov deblurring: data fit vs smoothness")
plt.legend()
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
    ("probability-statistics", "08-sampling"): r'''
import pandas as pd

design = pd.DataFrame({
    "stratum": ["first_year", "senior"],
    "population": [600, 400],
    "sampled": [100, 100],
    "responded": [40, 90],
    "support_rate": [0.55, 0.70],
})
design["design_weight"] = design["population"] / design["sampled"]
design["response_rate"] = design["responded"] / design["sampled"]
design["respondent_weight"] = design["population"] / design["responded"]

naive = (design["responded"] * design["support_rate"]).sum() / design["responded"].sum()
weighted = (design["population"] * design["support_rate"]).sum() / design["population"].sum()

print(design)
print("naive respondent estimate =", round(float(naive), 3))
print("stratified population-weighted estimate =", round(float(weighted), 3))
print("sampling warning: low first-year response creates a nonresponse caveat")
assert design.loc[0, "response_rate"] < design.loc[1, "response_rate"]
assert naive != weighted
''',
    ("probability-statistics", "12-regression"): r'''
import numpy as np
import pandas as pd

data = pd.DataFrame({"x": [1, 2, 3, 4], "y": [55, 60, 65, 75]})
X = np.c_[np.ones(len(data)), data["x"]]
beta = np.linalg.lstsq(X, data["y"], rcond=None)[0]
data["fitted"] = X @ beta
data["residual"] = data["y"] - data["fitted"]
sse = float(np.sum(data["residual"] ** 2))
sst = float(np.sum((data["y"] - data["y"].mean()) ** 2))
ssr = sst - sse

print("least-squares line: yhat =", round(beta[0], 3), "+", round(beta[1], 3), "x")
print(data)
print("SSE =", round(sse, 3), "SSR =", round(ssr, 3))
print("extrapolation check at x=10 is a model output, not automatic evidence")
assert np.allclose(beta, [47.5, 6.5])
assert np.allclose(data["residual"], [1.0, -0.5, -2.0, 1.5])
''',
    ("probability-statistics", "14-simulation"): r'''
import numpy as np

rng = np.random.default_rng(14)
rolls = rng.integers(1, 7, size=(10000, 2))
success = rolls.sum(axis=1) == 7
phat = success.mean()
mcse = np.sqrt(phat * (1 - phat) / len(success))

sample = np.array([4, 5, 8, 10, 20])
boot_medians = []
for _ in range(5000):
    boot_medians.append(np.median(rng.choice(sample, len(sample), replace=True)))
boot_medians = np.array(boot_medians)

print("dice P(sum=7) estimate =", round(float(phat), 4))
print("Monte Carlo SE =", round(float(mcse), 4))
print("bootstrap median SE =", round(float(boot_medians.std(ddof=1)), 3))
print("simulation check: report both estimate and simulation uncertainty")
assert abs(phat - 1/6) < 0.02
assert 0.002 < mcse < 0.005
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
    ("differential-equations", "09-series-solutions"): r'''
import sympy as sp

x = sp.symbols("x")
terms = 8
a = [sp.Integer(0)] * terms
a[0] = 1
a[1] = 0
for k in range(terms - 2):
    a[k+2] = -a[k] / ((k+2)*(k+1))
series = sum(a[k] * x**k for k in range(terms))
print("series approximation for y'' + y = 0, y(0)=1, y'(0)=0")
print(series)
print("residual through computed order =", sp.series(sp.diff(series, x, 2) + series, x, 0, terms-2))
''',
    ("differential-equations", "12-differential-equations-synthesis"): r'''
import sympy as sp

x = sp.symbols("x", positive=True)
y = sp.Function("y")
solution = sp.dsolve(sp.diff(y(x), x) + 2*y(x) - sp.exp(-2*x), ics={y(0): 0})
print("route: first-order linear integrating factor")
print("solution =", solution)
print("check y = x*exp(-2x):", sp.simplify(solution.rhs - x*sp.exp(-2*x)) == 0)

ode = x**2 * sp.diff(y(x), x, 2) + x * sp.diff(y(x), x) + (x**2 - 1) * y(x)
print("route: x^2 y'' + x y' + (x^2-1)y = 0 has a regular singular point at x=0")
print("method choice: Frobenius/Bessel route, not constant-coefficient guessing")

t, s = sp.symbols("t s", positive=True)
forcing_route = "Laplace or piecewise convolution for y'' + y = u(t-3) with zero data"
print("route:", forcing_route)
assert sp.simplify(solution.rhs - x*sp.exp(-2*x)) == 0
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
    ("proof-and-sets", "02-sets-and-membership"): r'''
A = {n for n in range(-20, 21) if n % 4 == 1}
membership = {n: n in A for n in [9, 10, 13]}
multiples_of_6 = {6*k for k in range(-5, 6)}
multiples_of_3 = {3*j for j in range(-10, 11)}
small = {0, 1}
power_set = [set(), {0}, {1}, {0, 1}]
cartesian = {(a, b) for a in small for b in {"x", "y"}}
print("membership in {n: n = 4k+1}:", membership)
print("multiples of 6 subset multiples of 3:", multiples_of_6 <= multiples_of_3)
print("P({0,1}) =", power_set)
print("{0,1} x {x,y} =", cartesian)
assert membership == {9: True, 10: False, 13: True}
assert multiples_of_6 <= multiples_of_3 and len(power_set) == len(cartesian) == 4
''',
    ("proof-and-sets", "03-functions-and-relations"): r'''
A = {"red", "blue", "green"}
B = {1, 2, 3}
R = {("red", 2), ("blue", 2), ("green", 3)}
bad_R = {(1, "a"), (1, "b"), (2, "b")}

def function_report(domain, codomain, relation):
    outputs = {a: [] for a in domain}
    outside = []
    for a, b in relation:
        if a in outputs:
            outputs[a].append(b)
        else:
            outside.append((a, b))
    missing_or_repeated = {a: bs for a, bs in outputs.items() if len(bs) != 1}
    outside_codomain = [(a, b) for a, b in relation if b not in codomain]
    return not missing_or_repeated and not outside and not outside_codomain, missing_or_repeated, outside_codomain

ok, input_failures, codomain_failures = function_report(A, B, R)
bad_ok, bad_inputs, _ = function_report({1, 2}, {"a", "b"}, bad_R)
image = {b for a, b in R if a in {"red", "green"}}
preimage = {a for a, b in R if b in {2, 3}}
print("declared function:", ok)
print("input failures in bad relation:", bad_inputs)
print("image of {red, green}:", image)
print("preimage of {2, 3}:", preimage)
assert ok and not bad_ok
''',
    ("topology", "01-topological-spaces"): r'''
X = {"a", "b", "c"}
tau = [set(), {"a"}, {"a", "b"}, X]

def is_topology(open_sets, universe):
    opens = [frozenset(s) for s in open_sets]
    open_set = set(opens)
    return (
        frozenset() in open_set
        and frozenset(universe) in open_set
        and all((u | v) in open_set and (u & v) in open_set for u in opens for v in opens)
    )

print("finite topology:", tau)
print("valid topology:", is_topology(tau, X))
assert is_topology(tau, X)
''',
    ("topology", "05-quotient-spaces"): r'''
import numpy as np

def fiber(t):
    return {0.0, 1.0} if t in {0.0, 1.0} else {t}

def is_saturated(points):
    return all(fiber(t) <= points for t in points)

def circle_map(t):
    return np.round([np.cos(2*np.pi*t), np.sin(2*np.pi*t)], 6)

interval = {0.25, 0.4}
bad_interval = {0.0, 0.25}
same_endpoint_value = np.allclose(circle_map(0.0), circle_map(1.0))
print("(0, 1/2)-style finite sample saturated:", is_saturated(interval))
print("set containing 0 but not 1 saturated:", is_saturated(bad_interval))
print("endpoint representatives have same circle image:", same_endpoint_value)
print("quotient lesson: only saturated data descends cleanly through the quotient map")
assert is_saturated(interval) and not is_saturated(bad_interval) and same_endpoint_value
''',
    ("algebraic-geometry", "04-dimension-and-smoothness"): r'''
import sympy as sp

x, y = sp.symbols("x y")
f = y**2 - x**3
grad = [sp.diff(f, x), sp.diff(f, y)]
singular_at_origin = all(g.subs({x: 0, y: 0}) == 0 for g in grad)
print("curve equation:", f)
print("gradient:", grad)
print("singular at origin:", singular_at_origin)
assert singular_at_origin
''',
    ("homological-algebra", "06-tor-and-ext"): r'''
import sympy as sp

d1 = sp.Matrix([[2]])  # Z --2--> Z, then tensor with Z/2 makes map zero mod 2.
modulus = 2
kernel_mod2 = [v for v in range(modulus) if (2*v) % modulus == 0]
image_mod2 = {0}
homology_size = len(set(kernel_mod2) - image_mod2) + len(image_mod2)
print("kernel of multiplication by 2 mod 2:", kernel_mod2)
print("image:", image_mod2)
print("toy Tor certificate: nonzero kernel after tensoring with Z/2")
assert len(kernel_mod2) == 2
''',
    ("computer-vision", "01-image-formation"): r'''
import numpy as np

X = np.array([0.24, 0.12, 3.0])
fx, fy, cx, cy = 900, 880, 320, 240
k1 = -0.15
x, y = X[:2] / X[2]
r2 = x*x + y*y
radial = 1 + k1*r2
pixel = np.array([fx * x * radial + cx, fy * y * radial + cy])
residuals = np.array([[1, -1], [-7, -4], [7, -4]])
print("normalized coordinates:", np.round([x, y], 4))
print("radial distortion factor:", round(float(radial), 4))
print("distorted pixel:", np.round(pixel, 1))
print("corner residual magnitudes:", np.round(np.linalg.norm(residuals, axis=1), 2))
assert np.allclose(pixel, [391.9, 275.2], atol=0.1)
''',
    ("computer-vision", "05-geometry-and-calibration"): r'''
import numpy as np

H = np.array([[2, 0, 10], [0, 3, 20], [0, 0, 1]], dtype=float)
p = np.array([4, 5, 1], dtype=float)
mapped_h = H @ p
mapped = mapped_h[:2] / mapped_h[2]
source = np.array([1, 0, 1], dtype=float)
u, v = 60, 22
dlt_rows = np.array([
    [0, 0, 0, -source[0], -source[1], -source[2], v*source[0], v*source[1], v*source[2]],
    [source[0], source[1], source[2], 0, 0, 0, -u*source[0], -u*source[1], -u*source[2]],
])
print("homography mapped point:", mapped)
print("DLT rows for one correspondence:")
print(dlt_rows.astype(int))
print("one pair contributes equations, not a full homography")
assert np.allclose(mapped, [18, 35])
''',
    ("computer-vision", "08-segmentation"): r'''
import numpy as np

prediction = np.array([[1,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,0]], dtype=bool)
truth = np.array([[1,1,0,0],[1,1,0,0],[0,0,0,0],[0,0,0,0]], dtype=bool)
intersection = int(np.logical_and(prediction, truth).sum())
union = int(np.logical_or(prediction, truth).sum())
iou = intersection / union
labeling_costs = {"isolated pixels": 7, "center object": 5, "checkerboard": 10}
winner = min(labeling_costs, key=labeling_costs.get)
print("mask intersection:", intersection)
print("mask union:", union)
print("IoU:", round(iou, 2))
print("minimum graph-cut energy labeling:", winner)
assert intersection == 3 and union == 5 and winner == "center object"
''',
    ("computer-vision", "11-detection"): r'''
p3_best_iou = 0.40
threshold = 0.50
is_true_positive = p3_best_iou >= threshold
ap_by_class = {"car": 0.80, "cone": 0.40}
map_score = sum(ap_by_class.values()) / len(ap_by_class)
print("P3 best IoU:", p3_best_iou)
print("true positive at threshold 0.5:", is_true_positive)
print("mAP:", round(map_score, 2), "class AP:", ap_by_class)
assert not is_true_positive and round(map_score, 2) == 0.60
''',
    ("convex-optimization", "04-duality"): r'''
import sympy as sp

x, lam = sp.symbols("x lam", nonnegative=True)
g = 1 - x
L = x**2 + lam*g
dual_function = lam - lam**2 / 4
dual_value = sp.simplify(dual_function.subs(lam, 1))
tight_value = sp.simplify(dual_function.subs(lam, 2))
wrong_L_at_feasible = (x**2 + lam*(x - 1)).subs({x: 2, lam: 1})
print("L(x,1)=x^2+1-x lower bound:", dual_value)
print("L(x,2) tight lower bound:", tight_value)
print("wrong sign raises feasible objective at x=2:", wrong_L_at_feasible)
assert dual_value == sp.Rational(3, 4) and tight_value == 1
''',
    ("convex-optimization", "07-proximal-and-splitting-methods"): r'''
import numpy as np

def project_box(v, lo=0, hi=1):
    return np.clip(v, lo, hi)

def soft_threshold(v, alpha):
    return np.sign(v) * np.maximum(np.abs(v) - alpha, 0)

v = np.array([-1.0, 0.3, 4.0])
projected = project_box(v)
prox_l1 = soft_threshold(np.array([1.2, -0.2, 0.0]), 0.5)
print("box projection:", projected)
print("prox_{0.5 |.|} examples:", prox_l1)
print("proximal lesson: projection and shrinkage solve nearest penalized subproblems")
assert np.allclose(projected, [0, 0.3, 1]) and np.allclose(prox_l1, [0.7, 0, 0])
''',
    ("information-theory", "07-error-correcting-codes"): r'''
import numpy as np

H = np.array([[1, 1, 0], [0, 1, 1]], dtype=int)
r = np.array([1, 0, 1], dtype=int)
syndrome = H @ r % 2
d_min = 5
detect = d_min - 1
correct = (d_min - 1) // 2
print("syndrome H r mod 2:", "".join(map(str, syndrome)))
print("detectable errors:", detect)
print("correctable errors:", correct)
assert syndrome.tolist() == [1, 1] and detect == 4 and correct == 2
''',
    ("information-theory", "08-rate-distortion"): r'''
import math

def h2(p):
    return 0 if p in (0, 1) else -p*math.log2(p) - (1-p)*math.log2(1-p)

D = 0.1
R = 1 - h2(D)
expected_distortion = D
print("binary entropy H2(D):", round(h2(D), 3))
print("R(D) for fair bit with Hamming distortion:", round(R, 3))
print("test-channel expected distortion:", expected_distortion)
assert round(R, 3) == 0.531
''',
    ("machine-learning-systems", "04-distributed-training"): r'''
import numpy as np

workers = 4
gradients = np.array([[1.0, -0.2], [0.9, -0.1], [1.1, -0.3], [1.0, -0.2]])
global_gradient = gradients.mean(axis=0)
straggler_seconds = np.array([1.2, 1.1, 2.4, 1.3])
sync_step_time = straggler_seconds.max()
print("workers:", workers)
print("all-reduce averaged gradient:", global_gradient)
print("synchronous step waits for slowest worker:", sync_step_time)
assert np.allclose(global_gradient, [1.0, -0.2])
''',
    ("machine-learning-systems", "09-privacy-security-and-robustness"): r'''
import numpy as np

train_confidence = np.array([0.98, 0.95, 0.91, 0.88])
holdout_confidence = np.array([0.72, 0.68, 0.63, 0.59])
risk_gap = train_confidence.mean() - holdout_confidence.mean()
adversarial_margin = np.array([0.30, 0.08, 0.12])
needs_review = risk_gap > 0.2 or adversarial_margin.min() < 0.1
print("membership inference confidence gap:", round(float(risk_gap), 3))
print("minimum adversarial margin:", adversarial_margin.min())
print("release needs privacy/robustness review:", needs_review)
assert needs_review
''',
    ("natural-language-processing", "05-tagging"): r'''
import numpy as np

tokens = ["time", "flies"]
tags = ["N", "V"]
emission = np.array([[0.65, 0.35], [0.25, 0.75]])
transition = np.array([[0.2, 0.8], [0.5, 0.5]])
score = np.zeros_like(emission)
back = np.zeros_like(emission, dtype=int)
score[0] = emission[0]
for t in range(1, len(tokens)):
    for j in range(len(tags)):
        candidates = score[t-1] * transition[:, j] * emission[t, j]
        back[t, j] = int(np.argmax(candidates))
        score[t, j] = candidates[back[t, j]]
last = int(np.argmax(score[-1]))
sequence = [last, int(back[1, last])]
sequence = list(reversed(sequence))
print("Viterbi tag sequence:", list(zip(tokens, [tags[i] for i in sequence])))
print("best path score:", round(float(score[-1, last]), 4))
assert [tags[i] for i in sequence] == ["N", "V"]
''',
    ("natural-language-processing", "09-context-free-parsing"): r'''
grammar = {
    "S": [("NP", "VP")],
    "NP": [("Det", "N")],
    "VP": [("V", "NP")],
    "Det": [("the",)],
    "N": [("fish",)],
    "V": [("saw",)],
}
sentence = ["the", "fish", "saw", "the", "fish"]
chart = [[set() for _ in sentence] for _ in sentence]
for i, word in enumerate(sentence):
    for lhs, rhss in grammar.items():
        if (word,) in rhss:
            chart[i][i].add(lhs)
for width in range(2, len(sentence) + 1):
    for i in range(len(sentence) - width + 1):
        j = i + width - 1
        for k in range(i, j):
            pairs = {(a, b) for a in chart[i][k] for b in chart[k+1][j]}
            for lhs, rhss in grammar.items():
                if any(rhs in pairs for rhs in rhss):
                    chart[i][j].add(lhs)
print("top chart cell:", chart[0][-1])
print("sentence parsed by CFG:", "S" in chart[0][-1])
assert "S" in chart[0][-1]
''',
    ("reinforcement-learning", "02-markov-decision-processes"): r'''
import numpy as np

P = {"warm": 0.8, "cold": 0.2}
V = {"warm": 5.0, "cold": 0.0}
reward = -1.0
gamma = 0.9
valid = all(p >= 0 for p in P.values()) and np.isclose(sum(P.values()), 1)
lookahead = reward + gamma * sum(P[s] * V[s] for s in P)
print("transition row valid:", valid)
print("one-step lookahead value:", round(lookahead, 1))
assert valid and round(lookahead, 1) == 2.6
''',
    ("reinforcement-learning", "08-actor-critic-and-policy-gradient"): r'''
prob_action = 0.6
score = 1 - prob_action
G = 5
baseline = 3
alpha = 0.1
without_baseline = alpha * G * score
with_baseline = alpha * (G - baseline) * score
print("score-function term:", score)
print("REINFORCE update without baseline:", without_baseline)
print("REINFORCE update with baseline:", with_baseline)
assert without_baseline == 0.2 and round(with_baseline, 2) == 0.08
''',
    ("advanced-probability", "01-conditional-expectation"): r'''
import numpy as np

omega = np.array(["HH", "HT", "TH", "TT"])
payoff = np.array([2, 0, 0, -1], dtype=float)
first_coin = np.array([w[0] for w in omega])
conditional = {coin: payoff[first_coin == coin].mean() for coin in sorted(set(first_coin))}
projected = np.array([conditional[c] for c in first_coin])
print("E[X | first coin]:", conditional)
print("tower property E(E[X|G]) =", projected.mean(), "E[X] =", payoff.mean())
assert np.isclose(projected.mean(), payoff.mean())
''',
    ("advanced-probability", "02-martingales"): r'''
import numpy as np

capital = 10
increments = np.array([1, -1, 1, -1])
process = capital + np.r_[0, np.cumsum(increments)]
conditional_increment_mean = np.mean([1, -1])
print("fair-game path:", process)
print("conditional expected increment:", conditional_increment_mean)
print("martingale check E[M_{n+1}|F_n]=M_n:", conditional_increment_mean == 0)
assert conditional_increment_mean == 0
''',
    ("advanced-probability", "03-stopping-times"): r'''
path = [0, 1, 2, 1, 3]
threshold = 2
tau = next(i for i, value in enumerate(path) if value >= threshold)
decisions = [max(path[:i+1]) >= threshold for i in range(len(path))]
print("first hitting time tau:", tau)
print("event {tau <= n} from observed prefix:", decisions)
print("stopping-time lesson: no future values were used")
assert tau == 2 and decisions[:2] == [False, False]
''',
    ("advanced-probability", "05-levy-processes"): r'''
import numpy as np

rng = np.random.default_rng(5)
rate = 2.0
dt = 0.5
increments = rng.poisson(rate * dt, size=8)
path = np.r_[0, np.cumsum(increments)]
print("Poisson-process increments:", increments.tolist())
print("independent stationary increment mean target:", rate * dt)
print("path:", path.tolist())
assert np.all(increments >= 0)
''',
    ("advanced-probability", "06-weak-convergence"): r'''
import math

def cdf_standardized_binomial(n, x):
    cutoff = math.floor(n/2 + x*math.sqrt(n/4))
    return sum(math.comb(n, k) for k in range(cutoff + 1)) / 2**n

for n in [20, 100, 400]:
    approx = cdf_standardized_binomial(n, 0.0)
    print("P((S_n-n/2)/sqrt(n/4) <= 0), n=", n, ":", round(approx, 4))
print("normal CDF at 0:", 0.5)
assert abs(cdf_standardized_binomial(400, 0.0) - 0.5) < 0.03
''',
    ("advanced-probability", "07-ito-calculus-introduction"): r'''
dt = 0.01
sample_dB = 0.08
ito_increment = 2 * 1.5 * sample_dB + dt  # d(B_t^2)=2B_t dB_t + dt at B_t=1.5
ordinary_chain_rule = 2 * 1.5 * sample_dB
print("Ito increment for B_t^2:", round(ito_increment, 4))
print("ordinary chain-rule term only:", round(ordinary_chain_rule, 4))
print("quadratic-variation correction:", dt)
assert round(ito_increment - ordinary_chain_rule, 4) == dt
''',
    ("advanced-probability", "08-sdes-and-fokker-planck"): r'''
import numpy as np

rng = np.random.default_rng(8)
theta, sigma, dt = 0.7, 0.3, 0.05
x = 1.0
path = [x]
for _ in range(40):
    x = x + (-theta*x)*dt + sigma*np.sqrt(dt)*rng.normal()
    path.append(x)
print("Euler-Maruyama final value:", round(path[-1], 4))
print("drift pulls toward equilibrium 0; diffusion adds noise")
assert len(path) == 41
''',
    ("advanced-probability", "09-filtering-and-smoothing"): r'''
import numpy as np

prior = np.array([0.6, 0.4])  # hidden state: dry, wet
transition = np.array([[0.8, 0.2], [0.3, 0.7]])
likelihood_rain_seen = np.array([0.2, 0.9])
predicted = prior @ transition
posterior = predicted * likelihood_rain_seen
posterior = posterior / posterior.sum()
print("predicted state distribution:", np.round(predicted, 3))
print("filtered posterior after observation:", np.round(posterior, 3))
assert np.isclose(posterior.sum(), 1)
''',
    ("advanced-probability", "10-advanced-probability-synthesis"): r'''
import numpy as np

martingale_increments = np.array([1, -1, 1, -1])
poisson_increments = np.array([0, 2, 1, 0])
print("martingale mean increment:", martingale_increments.mean())
print("Levy-style nonnegative increments:", poisson_increments.tolist())
print("synthesis check: name the process before choosing the certificate")
assert martingale_increments.mean() == 0 and np.all(poisson_increments >= 0)
''',
    ("game-theory", "06-shapley-value"): r'''
import itertools

players = ["A", "B", "C"]
values = {frozenset(): 0, frozenset({"A"}): 1, frozenset({"B"}): 1, frozenset({"C"}): 0,
          frozenset({"A", "B"}): 4, frozenset({"A", "C"}): 2, frozenset({"B", "C"}): 2,
          frozenset(players): 6}
shapley = {p: 0.0 for p in players}
for order in itertools.permutations(players):
    coalition = frozenset()
    for p in order:
        shapley[p] += values[coalition | {p}] - values[coalition]
        coalition = coalition | {p}
for p in players:
    shapley[p] /= 6
print("Shapley values:", shapley)
print("efficiency sum:", sum(shapley.values()), "grand value:", values[frozenset(players)])
assert sum(shapley.values()) == values[frozenset(players)]
''',
    ("game-theory", "07-bayesian-games"): r'''
types = ["high", "low"]
prior = {"high": 0.3, "low": 0.7}
payoff_enter = {"high": 5, "low": -1}
expected_enter = sum(prior[t] * payoff_enter[t] for t in types)
best_response = "enter" if expected_enter > 0 else "stay out"
print("expected payoff from enter:", round(expected_enter, 2))
print("Bayesian best response before observing type:", best_response)
assert best_response == "enter"
''',
    ("game-theory", "08-auctions-and-mechanism-design"): r'''
values = {"A": 10, "B": 7, "C": 4}
winner = max(values, key=values.get)
second_price = sorted(values.values(), reverse=True)[1]
truthful_surplus = values[winner] - second_price
print("Vickrey auction winner:", winner)
print("payment:", second_price)
print("winner surplus under truthful bid:", truthful_surplus)
assert winner == "A" and second_price == 7
''',
    ("game-theory", "09-repeated-and-evolutionary-games"): r'''
T, R, P, S = 5, 3, 1, 0
delta = 0.75
cooperate_value = R / (1 - delta)
deviate_value = T + delta * P / (1 - delta)
grim_supports_cooperation = cooperate_value >= deviate_value
print("cooperate forever value:", cooperate_value)
print("deviate then punishment value:", deviate_value)
print("grim trigger supports cooperation:", grim_supports_cooperation)
assert grim_supports_cooperation
''',
    ("machine-learning-ii", "04-ranking-and-recommendation"): r'''
import math

relevance = [3, 2, 0, 1]
dcg = sum((2**rel - 1) / math.log2(rank + 2) for rank, rel in enumerate(relevance))
ideal = sorted(relevance, reverse=True)
idcg = sum((2**rel - 1) / math.log2(rank + 2) for rank, rel in enumerate(ideal))
print("DCG:", round(dcg, 3))
print("NDCG:", round(dcg / idcg, 3))
assert 0 <= dcg / idcg <= 1
''',
    ("machine-learning-ii", "05-causal-inference-for-ml"): r'''
treated = [8, 9, 7]
control = [5, 4, 6]
ate = sum(treated)/len(treated) - sum(control)/len(control)
print("estimated treatment mean:", sum(treated)/len(treated))
print("estimated control mean:", sum(control)/len(control))
print("ATE estimate:", ate)
assert ate == 3
''',
    ("machine-learning-ii", "06-decision-focused-learning"): r'''
import numpy as np

predicted_cost = np.array([2.0, 1.0, 3.0])
true_cost = np.array([4.0, 1.5, 2.0])
chosen = int(np.argmin(predicted_cost))
oracle = int(np.argmin(true_cost))
regret = true_cost[chosen] - true_cost[oracle]
print("chosen action from prediction:", chosen)
print("decision regret:", regret)
assert regret >= 0
''',
    ("machine-learning-ii", "07-offline-policy-evaluation"): r'''
logs = [
    {"reward": 1.0, "behavior_p": 0.5, "target_p": 0.8},
    {"reward": 0.0, "behavior_p": 0.5, "target_p": 0.2},
    {"reward": 1.0, "behavior_p": 0.25, "target_p": 0.5},
]
ips = sum(row["reward"] * row["target_p"] / row["behavior_p"] for row in logs) / len(logs)
print("importance-sampling OPE estimate:", round(ips, 3))
print("uses logged behavior probabilities")
assert ips > 0
''',
    ("machine-learning-ii", "08-deployment-boundary-routing"): r'''
offline_auc = 0.91
online_latency_p95 = 145
latency_budget = 120
promote = offline_auc > 0.9 and online_latency_p95 <= latency_budget
print("offline metric passes:", offline_auc > 0.9)
print("serving latency passes:", online_latency_p95 <= latency_budget)
print("deployment decision:", "promote" if promote else "hold")
assert not promote
''',
    ("seminumerical-algorithms", "04-floating-point-algorithms"): r'''
import math

x = 1e16
naive = (x + 1.0) - x
stable = math.fsum([x, 1.0, -x])
print("naive floating result:", naive)
print("compensated summation result:", stable)
print("rounding lesson: operation order matters")
assert naive == 0.0 and stable == 1.0
''',
    ("seminumerical-algorithms", "05-polynomial-arithmetic"): r'''
def convolve(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i+j] += ai * bj
    return out

p = [1, 2, 1]   # 1 + 2x + x^2
q = [1, -1]     # 1 - x
product = convolve(p, q)
print("polynomial product coefficients:", product)
assert product == [1, 1, -1, -1]
''',
    ("seminumerical-algorithms", "07-cryptographic-computation-boundaries"): r'''
public_modulus_bits = 2048
toy_modulus_bits = 32
uses_constant_time = False
toy_is_secure = toy_modulus_bits >= public_modulus_bits and uses_constant_time
print("toy modulus bits:", toy_modulus_bits)
print("constant-time implementation:", uses_constant_time)
print("crypto boundary check passes:", toy_is_secure)
assert not toy_is_secure
''',
    ("stochastic-dynamics", "05-stochastic-differential-equations"): r'''
import numpy as np

# Two-state continuous-time chain: 0 --a--> 1 and 1 --b--> 0.
a, b = 0.4, 0.7
p = np.array([0.6, 0.4])
Q = np.array([[-a, a], [b, -b]])
dpdt = p @ Q
print("generator row sums:", Q.sum(axis=1))
print("master-equation derivative:", np.round(dpdt, 4))
print("total probability derivative:", round(float(dpdt.sum()), 12))
print("stochastic object includes rates/law, not just a noisy deterministic path")
assert np.allclose(Q.sum(axis=1), 0) and np.isclose(dpdt.sum(), 0)
''',
    ("stochastic-dynamics", "10-sde-simulation-and-estimation"): r'''
import numpy as np

rng = np.random.default_rng(21)
theta, sigma, h = 0.6, 0.4, 0.02
x = 1.0
increments = []
for _ in range(500):
    z = rng.normal()
    dx = -theta*x*h + sigma*np.sqrt(h)*z
    x = x + dx
    increments.append(dx)
increments = np.array(increments)
estimated_variance_rate = increments.var(ddof=1) / h
print("Euler-Maruyama update: X_{n+1}=X_n+b(X_n)h+sigma sqrt(h) Z_n")
print("estimated increment variance rate:", round(float(estimated_variance_rate), 3))
print("model sigma^2:", sigma**2)
print("moment check beats visual path matching")
assert estimated_variance_rate > 0
''',
    ("convex-optimization", "01-convex-sets"): r'''
import numpy as np

vertices = np.array([[0, 0], [2, 0], [0, 2]], dtype=float)
weights = np.array([0.0, 0.5, 0.5])
point = weights @ vertices
in_hull = np.all(weights >= 0) and np.isclose(weights.sum(), 1)
cone_segment = np.array([[1, 0], [0, 1]], dtype=float)
scaled_point = 2 * cone_segment[0]
print("convex combination point:", point)
print("(1,1) in hull:", in_hull and np.allclose(point, [1, 1]))
print("cone test: scaled endpoint", scaled_point, "is outside the original segment")
assert in_hull and np.allclose(point, [1, 1])
''',
    ("convex-optimization", "05-kkt-conditions"): r'''
x_star = 1.0
lambda_star = 4.0
stationarity = 2*(x_star - 3) + lambda_star
primal_feasible = x_star <= 1
dual_feasible = lambda_star >= 0
complementarity = lambda_star * (x_star - 1)
print("stationarity residual:", stationarity)
print("primal feasible:", primal_feasible, "dual feasible:", dual_feasible)
print("complementarity:", complementarity)
assert stationarity == 0 and primal_feasible and dual_feasible and complementarity == 0
''',
    ("convex-optimization", "08-newton-and-interior-point-methods"): r'''
import math

def barrier_grad_hess(x, t):
    grad = 2*x - t / (x - 1)
    hess = 2 + t / (x - 1)**2
    return grad, hess

x, t = 2.0, 0.2
grad, hess = barrier_grad_hess(x, t)
newton_step = -grad / hess
print("barrier gradient:", round(grad, 3))
print("barrier Hessian:", round(hess, 3))
print("damped Newton candidate:", round(x + 0.5*newton_step, 3))
assert x + 0.5*newton_step > 1
''',
    ("information-theory", "02-source-coding"): r'''
import heapq

probs = [0.5, 0.25, 0.125, 0.125]
heap = probs[:]
heapq.heapify(heap)
length = 0.0
while len(heap) > 1:
    a = heapq.heappop(heap)
    b = heapq.heappop(heap)
    merged = a + b
    length += merged
    heapq.heappush(heap, merged)
valid_kraft = sum(2**(-l) for l in [1, 2, 3, 3])
invalid_kraft = sum(2**(-l) for l in [1, 2, 2, 3])
print("Huffman average length:", length)
print("Kraft sum for Huffman lengths [1,2,3,3]:", valid_kraft)
print("Kraft sum for chapter test lengths [1,2,2,3]:", invalid_kraft)
print("chapter test lengths valid prefix code:", invalid_kraft <= 1)
assert valid_kraft == 1.0 and invalid_kraft > 1.0
''',
    ("information-theory", "06-typicality"): r'''
import math

p = 0.5
sequence = "01001101"
freq_ones = sequence.count("1") / len(sequence)
self_information_rate = -math.log2((p**sequence.count("1")) * ((1-p)**sequence.count("0"))) / len(sequence)
typical = abs(freq_ones - p) <= 0.25
print("empirical one frequency:", freq_ones)
print("self-information rate:", self_information_rate)
print("typical under fair-bit tolerance:", typical)
assert typical and self_information_rate == 1.0
''',
    ("information-theory", "09-information-geometry"): r'''
import math

p = [0.7, 0.3]
q = [0.5, 0.5]
kl = sum(pi * math.log2(pi/qi) for pi, qi in zip(p, q))
cross_entropy = -sum(pi * math.log2(qi) for pi, qi in zip(p, q))
entropy = -sum(pi * math.log2(pi) for pi in p)
print("KL(P||Q):", round(kl, 4))
print("cross entropy minus entropy:", round(cross_entropy - entropy, 4))
assert round(kl, 4) == round(cross_entropy - entropy, 4)
''',
    ("computer-vision", "06-stereo"): r'''
focal_px = 800
baseline_m = 0.12
disparity_px = 12
depth_m = focal_px * baseline_m / disparity_px
left_x, right_x = 120, 108
measured_disparity = left_x - right_x
print("measured disparity:", measured_disparity)
print("triangulated depth:", depth_m)
assert measured_disparity == disparity_px and depth_m == 8.0
''',
    ("computer-vision", "12-tracking"): r'''
import numpy as np

tracks = np.array([[10, 10], [30, 10]])
detections = np.array([[12, 11], [28, 9]])
cost = np.linalg.norm(tracks[:, None, :] - detections[None, :, :], axis=2)
assignment = [(0, int(np.argmin(cost[0]))), (1, int(np.argmin(cost[1])))]
print("assignment cost matrix:")
print(np.round(cost, 2))
print("nearest-neighbor assignment:", assignment)
assert assignment == [(0, 0), (1, 1)]
''',
    ("computer-vision", "13-reconstruction"): r'''
import numpy as np

f, baseline, disparity = 800, 0.1, 20
Z = f * baseline / disparity
X = (140 - 120) * Z / f
Y = (100 - 100) * Z / f
point = np.array([X, Y, Z])
print("triangulated 3D point:", np.round(point, 3))
print("larger disparity means smaller depth")
assert np.allclose(point, [0.1, 0.0, 4.0])
''',
    ("machine-learning-systems", "03-frameworks-and-computation-graphs"): r'''
x, w, b, y = 2.0, 3.0, 1.0, 10.0
prediction = w*x + b
loss = (prediction - y)**2
d_loss_d_pred = 2 * (prediction - y)
d_loss_d_w = d_loss_d_pred * x
d_loss_d_b = d_loss_d_pred
print("forward prediction:", prediction)
print("loss:", loss)
print("reverse-mode gradients:", {"w": d_loss_d_w, "b": d_loss_d_b})
assert d_loss_d_w == -12.0 and d_loss_d_b == -6.0
''',
    ("machine-learning-systems", "10-sustainable-and-governed-ml-systems"): r'''
energy_kwh = 12.5
carbon_intensity = 0.4
documented_dataset = True
rollback_owner = False
co2e = energy_kwh * carbon_intensity
governance_ready = documented_dataset and rollback_owner
print("training CO2e estimate kg:", co2e)
print("dataset documented:", documented_dataset)
print("rollback owner assigned:", rollback_owner)
print("governance release ready:", governance_ready)
assert co2e == 5.0 and not governance_ready
''',
    ("natural-language-processing", "08-chunking-and-named-entities"): r'''
tokens = ["New", "York", "hosts", "OpenAI"]
tags = ["B-LOC", "I-LOC", "O", "B-ORG"]
chunks = []
current = []
label = None
for token, tag in zip(tokens, tags):
    if tag == "O":
        if current:
            chunks.append((label, " ".join(current)))
            current = []
        label = None
    elif tag.startswith("B-"):
        if current:
            chunks.append((label, " ".join(current)))
        label = tag[2:]
        current = [token]
    elif tag.startswith("I-") and label == tag[2:]:
        current.append(token)
if current:
    chunks.append((label, " ".join(current)))
print("BIO chunks:", chunks)
assert chunks == [("LOC", "New York"), ("ORG", "OpenAI")]
''',
    ("natural-language-processing", "10-feature-grammars-and-semantics"): r'''
lexicon = {"dog": {"num": "sg"}, "dogs": {"num": "pl"}, "runs": {"num": "sg"}, "run": {"num": "pl"}}
sentences = [("dog", "runs"), ("dogs", "runs"), ("dogs", "run")]
def agrees(noun, verb):
    return lexicon[noun]["num"] == lexicon[verb]["num"]
results = {sentence: agrees(*sentence) for sentence in sentences}
print("feature-unification agreement checks:", results)
assert results[("dog", "runs")] and not results[("dogs", "runs")] and results[("dogs", "run")]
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
    ("machine-learning", "08-trees-and-ensembles"): r'''
import numpy as np

left_counts = np.array([8, 2])
right_counts = np.array([3, 7])

def gini(counts):
    p = counts / counts.sum()
    return 1 - np.sum(p**2)

weighted = (left_counts.sum()*gini(left_counts) + right_counts.sum()*gini(right_counts)) / (left_counts.sum() + right_counts.sum())
parent = gini(left_counts + right_counts)
print("parent gini =", round(float(parent), 3))
print("left/right gini =", round(float(gini(left_counts)), 3), round(float(gini(right_counts)), 3))
print("weighted child gini =", round(float(weighted), 3))
print("impurity decrease =", round(float(parent - weighted), 3))
assert parent > weighted
''',
    ("machine-learning", "09-neural-networks"): r'''
x, w, b, y = 2.0, 3.0, -1.0, 4.0
z = w*x + b
yhat = max(0.0, z)
loss = 0.5 * (yhat - y)**2
relu_grad = 1.0 if z > 0 else 0.0
d_loss_dw = (yhat - y) * relu_grad * x
dead_z = -0.4
dead_relu_grad = 1.0 if dead_z > 0 else 0.0
print("ReLU prediction:", yhat)
print("squared loss:", loss)
print("gradient dL/dw:", d_loss_dw)
print("dead ReLU gradient path:", dead_relu_grad)
assert yhat == 5 and loss == 0.5 and d_loss_dw == 2
''',
    ("machine-learning", "10-representation-learning"): r'''
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(8)
z = rng.normal(size=(80, 1))
X = np.hstack([z, 0.5*z + 0.15*rng.normal(size=(80, 1))])
X = X - X.mean(axis=0)
U, S, Vt = np.linalg.svd(X, full_matrices=False)
Z = X @ Vt[:1].T
X_recon = Z @ Vt[:1]
print("singular values =", np.round(S, 3))
print("variance captured by first representation =", round(float(S[0]**2 / np.sum(S**2)), 3))
fig, ax = plt.subplots(figsize=(5, 4))
ax.scatter(X[:,0], X[:,1], s=14, label="data")
ax.scatter(X_recon[:,0], X_recon[:,1], s=14, label="1D representation")
ax.set_title("Representation learning as compression")
ax.legend()
plt.show()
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
    ("machine-learning", "13-generative-models"): r'''
reconstruction_term = -12
kl_term = 3
elbo = reconstruction_term - kl_term
true_noise = 0.8
predicted_noise = 0.5
denoising_loss = (true_noise - predicted_noise)**2
sample_types = ["cat", "cat", "cat"]
mode_collapse = len(set(sample_types)) < 3
print("VAE ELBO:", elbo)
print("scalar denoising loss:", round(denoising_loss, 3))
print("GAN mode collapse detected:", mode_collapse)
print("evaluation axis: likelihood, fidelity, and diversity are separate")
assert elbo == -15 and round(denoising_loss, 3) == 0.09 and mode_collapse
''',
    ("machine-learning", "14-evaluation"): r'''
import math

correct, n = 84, 100
accuracy = correct / n
se = math.sqrt(accuracy * (1 - accuracy) / n)
interval = (accuracy - 2*se, accuracy + 2*se)
features = ["age", "prior_visits", "billing_code_after_readmission"]
leakage = [feature for feature in features if "after" in feature]
folds = [0.78, 0.80, 0.79, 0.83, 0.75]
print("accuracy:", accuracy)
print("rough two-SE interval:", tuple(round(x, 3) for x in interval))
print("leakage features:", leakage)
print("cross-validation mean:", round(sum(folds)/len(folds), 3), "range:", (min(folds), max(folds)))
assert round(accuracy, 2) == 0.84 and leakage
''',
    ("probability-statistics", "03-random-variables"): r'''
import numpy as np

rng = np.random.default_rng(10)
rolls = rng.integers(1, 7, size=6000)
indicator = (rolls >= 5).astype(int)
print("E[die roll] approx =", round(float(rolls.mean()), 3))
print("P(roll >= 5) approx =", round(float(indicator.mean()), 3))
assert abs(rolls.mean() - 3.5) < 0.1
''',
    ("probability-statistics", "05-common-distributions"): r'''
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(11)
samples = rng.binomial(n=20, p=0.35, size=5000)
print("sample mean =", round(float(samples.mean()), 3), "theory =", 20*0.35)
print("sample variance =", round(float(samples.var()), 3), "theory =", 20*0.35*0.65)
plt.hist(samples, bins=np.arange(-0.5, 21.5), density=True, alpha=0.7)
plt.title("Binomial distribution by simulation")
plt.show()
''',
    ("probability-statistics", "06-joint-distributions"): r'''
import numpy as np

joint = np.array([[0.10, 0.20], [0.30, 0.40]])
px = joint.sum(axis=1)
py = joint.sum(axis=0)
independent_table = px[:, None] * py[None, :]
print("P_X =", px)
print("P_Y =", py)
print("joint equals product marginals:", np.allclose(joint, independent_table))
assert abs(joint.sum() - 1) < 1e-12
''',
    ("probability-statistics", "07-limit-theorems"): r'''
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(12)
n = 50
means = rng.exponential(scale=1.0, size=(6000, n)).mean(axis=1)
z = np.sqrt(n) * (means - 1)
print("standardized mean approx mean/std =", round(float(z.mean()), 3), round(float(z.std()), 3))
plt.hist(z, bins=50, density=True, alpha=0.7)
plt.title("Limit theorem: standardized sample means")
plt.show()
''',
    ("probability-statistics", "13-bayesian-updating"): r'''
alpha, beta = 2, 3
successes, failures = 7, 3
posterior_alpha = alpha + successes
posterior_beta = beta + failures
posterior_mean = posterior_alpha / (posterior_alpha + posterior_beta)
print("prior Beta parameters =", (alpha, beta))
print("posterior Beta parameters =", (posterior_alpha, posterior_beta))
print("posterior mean =", round(posterior_mean, 3))
assert (posterior_alpha, posterior_beta) == (9, 6)
''',
    ("signal-processing", "05-z-transform"): r'''
import sympy as sp

z = sp.symbols("z")
partial = sum(sp.Rational(1, 2)**n * z**(-n) for n in range(8))
closed = 1 / (1 - sp.Rational(1, 2) * z**-1)
print("partial Z-transform =", sp.simplify(partial))
print("closed form =", closed)
print("ROC: |z| > 1/2 for right-sided geometric sequence")
''',
    ("signal-processing", "07-fir-and-iir-filter-design"): r'''
import numpy as np
import matplotlib.pyplot as plt

h = np.array([1/3, 1/3, 1/3])
omega = np.linspace(0, np.pi, 400)
H = sum(h[k] * np.exp(-1j * omega * k) for k in range(len(h)))
print("DC gain =", abs(H[0]))
print("gain at pi =", abs(H[-1]))
fig, ax = plt.subplots(figsize=(7, 3.5))
ax.plot(omega, np.abs(H))
ax.set_title("Three-tap moving-average FIR response")
ax.set_xlabel("omega")
ax.set_ylabel("|H(e^{j omega})|")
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
    "convex_optimization": ["Change step size or objective curvature.", "Compare convergence speed and final objective."],
    "reinforcement_learning": ["Change reward, discount, or learning rate.", "Track how the Bellman target changes."],
    "natural_language_processing": ["Change documents, query terms, or tokenization.", "Compare rank changes."],
    "information_theory": ["Change channel probabilities.", "Compare entropy and mutual information."],
    "ml_systems": ["Change latency distribution or rollback threshold.", "Compare offline metric with operational guardrail."],
    "computer_vision": ["Change image shape or edge threshold.", "Compare gradient magnitude response."],
    "stochastic_process": ["Change time step, horizon, or random seed.", "Compare increment variance with the model statement."],
    "game_theory": ["Change payoff entries.", "Recompute best responses or indifference equations."],
    "structured_ml": ["Change emission or transition scores.", "Compare local labels with structured decoding."],
    "seminumerical_algorithms": ["Change recurrence parameters.", "Check period, residue behavior, or numerical error."],
}


EXACT_DEMO_VARY_PROMPTS: dict[tuple[str, str], list[str]] = {
    ("proof-and-sets", "02-sets-and-membership"): [
        "Change the modulus and residue class in the membership test.",
        "Compare set-builder membership with explicit set operations.",
    ],
    ("proof-and-sets", "03-functions-and-relations"): [
        "Remove one declared-domain input or repeat one input with two outputs.",
        "Change the codomain and check whether outputs still land inside it.",
    ],
    ("topology", "01-topological-spaces"): [
        "Add or remove a proposed open set.",
        "Check finite unions and finite intersections again.",
    ],
    ("topology", "05-quotient-spaces"): [
        "Change which points are identified.",
        "Check saturation and representative independence before using quotient data.",
    ],
    ("computational-imaging", "02-radon-transform-and-sinograms"): [
        "Change the phantom radius, point location, or projection angle count.",
        "Compare how the sinogram changes when projection geometry changes.",
    ],
    ("computational-imaging", "07-regularization"): [
        "Change lambda or the blur kernel and compare the reconstruction.",
        "Compare data fit, smoothness, and visible edge preservation.",
    ],
}


GENERIC_TEMPLATE_ALLOWED_TOKENS: dict[str, tuple[str, ...]] = {
    "linear_algebra": ("linear", "matrix", "matrices", "eigen", "rank", "spectral", "tensor", "operator"),
    "calculus": (
        "limit",
        "limits",
        "change-and-limits",
        "continuity",
        "derivative",
        "derivatives",
        "differentiation",
        "integral",
        "integrals",
        "integration",
        "series",
        "power-series",
        "riemann",
        "numerical-differentiation",
    ),
    "ode_pde": ("ode", "odes", "differential-equations", "ordinary-differential-equations", "modeling-with-odes"),
    "probability": (
        "random-variables",
        "common-distributions",
        "distributions",
        "sampling",
        "simulation",
        "limit-theorems",
        "bayesian",
    ),
    "signal_complex": ("signal", "fourier", "fft", "spectral", "z-transform", "complex"),
    "machine_learning": ("regression", "supervised-learning", "linear-models", "loss-and-risk"),
    "graph_combinatorics": ("graph", "graphs", "tree", "trees", "automata", "combinatorics"),
    "algebra_number_crypto": (
        "group",
        "groups",
        "ring",
        "field",
        "polynomial",
        "modular",
        "number-theory",
        "cryptography",
    ),
    "geometry_topology": ("topology", "topological", "geometry", "metric-topology", "homotopy"),
    "numerical_image": ("image", "imaging", "finite-difference", "diffusion", "heat", "numerical-pde"),
    "logic_finite_model": ("logic", "sets", "relations", "truth", "finite"),
    "convex_optimization": ("convex-optimization", "optimization", "gradient", "dual", "kkt", "newton"),
    "reinforcement_learning": ("reinforcement-learning", "policy", "bellman", "q-learning", "bandit", "mdp"),
    "natural_language_processing": ("natural-language-processing", "nlp", "token", "text", "parsing", "classification"),
    "information_theory": ("information-theory", "entropy", "channel", "mutual", "coding", "capacity"),
    "ml_systems": ("machine-learning-systems", "pipeline", "serving", "deployment", "monitoring", "systems"),
    "computer_vision": ("computer-vision", "vision", "image", "stereo", "tracking", "feature"),
    "stochastic_process": ("advanced-probability", "martingale", "brownian", "stopping", "levy", "sde", "ito", "filtering"),
    "game_theory": ("game-theory", "game", "games", "equilibrium", "strategy", "auction", "bargaining"),
    "structured_ml": ("machine-learning-ii", "structured", "sequence", "ranking", "causal", "policy", "decision"),
    "seminumerical_algorithms": ("seminumerical", "random", "arithmetic", "floating", "polynomial", "modular", "residue"),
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
        return default_template, "notebook-required", "Chapter-specific computational demonstration."
    if book_slug in EXACT_ONLY_BOOKS:
        return None, "skip-proof-only", "No exact computational companion demo is registered for this chapter."
    if book_slug in APPLIED_DEFAULT_BOOKS:
        default_template = BOOK_DEFAULT_TEMPLATE[book_slug]
        return default_template, "notebook-required", "Applied-domain computational demonstration."
    examples = load_examples(chapter_dir / "examples.json")
    example_text = " ".join(
        " ".join(example.get(key, "") for key in ("id", "problem", "setup", "answer", "check"))
        for example in examples[:3]
    )
    question = section_text((chapter_dir / "chapter.md").read_text(encoding="utf-8"), "Question") if (chapter_dir / "chapter.md").exists() else ""
    bits = [chapter_id, title, example_text, question]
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
        allowed = GENERIC_TEMPLATE_ALLOWED_TOKENS.get(best[0], ())
        path_text = slug_text(book_slug, chapter_id, title)
        if allowed and not any(token in path_text for token in allowed):
            return None, "skip-proof-only", "Generic fallback demo did not fit this chapter closely enough."
        return best[0], best[1], best[2]
    return None, "skip-proof-only", "No strong computational keyword matched."


def demo_code_for(book_slug: str, chapter_id: str, template: str) -> str:
    return CHAPTER_DEMO_CODE.get((book_slug, chapter_id), TEMPLATE_CODE[template])


def vary_prompt_for(book_slug: str, chapter_id: str, template: str) -> str:
    prompts = EXACT_DEMO_VARY_PROMPTS.get((book_slug, chapter_id))
    if prompts is None and (book_slug, chapter_id) in CHAPTER_DEMO_CODE:
        prompts = [
            "Change one numeric value or finite object in the demonstration.",
            "Re-run the chapter's check and compare it with the sidecar example.",
        ]
    if prompts is None:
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
            f"{vary_prompt_for(book_slug, chapter_id, template)}\n"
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
    seen: set[str] = set()
    for book_json in sorted(ROOT.glob("*/book.json")):
        book_dir = book_json.parent
        if book_dir.name == "_template":
            continue
        seen.add(book_dir.name)
        if selected and book_dir.name not in selected:
            continue
        try:
            data = json.loads(book_json.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise SystemExit(f"Invalid JSON in {book_json}: {exc}") from exc
        books.append((book_dir, data))
    if selected:
        missing = sorted(selected - seen)
        if missing:
            raise SystemExit(f"Unknown book slug(s): {', '.join(missing)}")
    return books


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def refresh_totals(manifest: dict[str, Any]) -> None:
    manifest["totals"] = {
        "books": len(manifest["books"]),
        "chapters": sum(len(book["chapters"]) for book in manifest["books"]),
        "notebooks": sum(
            1 for book in manifest["books"] for chapter in book["chapters"] if chapter["notebook"]
        ),
    }
    manifest["totals"]["skipped"] = manifest["totals"]["chapters"] - manifest["totals"]["notebooks"]


def merge_root_manifest(partial: dict[str, Any], selected: set[str]) -> dict[str, Any]:
    root_path = ROOT / "notebook-manifest.json"
    if root_path.exists():
        merged = json.loads(root_path.read_text(encoding="utf-8"))
    else:
        merged = {
            "version": partial["version"],
            "generated_at": partial["generated_at"],
            "generator": partial["generator"],
            "books": [],
            "totals": {},
        }
    kept = [book for book in merged.get("books", []) if book.get("slug") not in selected]
    existing_slugs = {book.get("slug") for book in kept}
    added = [book for book in partial["books"] if book["slug"] not in existing_slugs]
    merged["version"] = partial["version"]
    merged["generated_at"] = partial["generated_at"]
    merged["generator"] = partial["generator"]
    merged["books"] = sorted(kept + added, key=lambda book: book["slug"])
    refresh_totals(merged)
    return merged


def write_root_manifest(manifest: dict[str, Any]) -> None:
    write_json(ROOT / "notebook-manifest.json", manifest)
    summary = [
        "# Notebook Manifest",
        "",
        f"Generated by `{GENERATOR}` at `{manifest['generated_at']}`.",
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

    refresh_totals(manifest)
    if not dry_run:
        for book in manifest["books"]:
            write_json(ROOT / book["slug"] / "notebooks" / "manifest.json", book)
        root_manifest = manifest if selected is None else merge_root_manifest(manifest, selected)
        write_root_manifest(root_manifest)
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
