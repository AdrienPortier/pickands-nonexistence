"""Verification script and figure generator for Paper 14 (nonexistence of closed forms)."""
import math
import os
import numpy as np
from scipy.special import gamma
from scipy.stats import norm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ----------------------------------------------------------------------
# 1. Analytical and numerical verification of all key identities in Paper 14
# ----------------------------------------------------------------------

# (a) Check h'(delta) = -Li_{1/2}(e^{-delta/4}) / (2*sqrt(pi*delta)) for H_1^delta
def log_delta_H1(delta, M=400):
    return -sum((2.0 / k) * norm.sf(math.sqrt(k * delta / 2.0)) for k in range(1, M + 1))

def li_half(z, M=400):
    return sum((z ** k) / math.sqrt(k) for k in range(1, M + 1))

d0, eps = 1.8, 1e-6
num_h = (log_delta_H1(d0 + eps) - log_delta_H1(d0 - eps)) / (2 * eps)
ana_h = li_half(math.exp(-d0 / 4.0)) / (2.0 * math.sqrt(math.pi * d0))
assert abs(num_h - ana_h) < 1e-9, f"H1 derivative mismatch: {num_h} vs {ana_h}"

# (b) Check d/ddelta log P_1^{1,delta} = -0.5*e^{-delta}/(1-e^{-delta}) + Li_{1/2}(e^{-delta})/(2*sqrt(pi*delta))
def log_P1_b1(delta, M=400):
    return sum((0.5 * math.exp(-k * delta) - norm.sf(math.sqrt(2.0 * k * delta))) / k for k in range(1, M + 1))

num_p = (log_P1_b1(d0 + eps) - log_P1_b1(d0 - eps)) / (2 * eps)
ana_p = -0.5 * math.exp(-d0) / (1.0 - math.exp(-d0)) + li_half(math.exp(-d0)) / (2.0 * math.sqrt(math.pi * d0))
assert abs(num_p - ana_p) < 1e-9, f"P1 derivative mismatch: {num_p} vs {ana_p}"

# (c) Check elementary polynomial identities behind 16/27 + pi^2/36 < 0.87 < 1
xs = np.linspace(0.0, 1.0, 2001)
p1_lhs = 2 * (1 + xs) * (2 + xs) * (4 - xs) ** 2 - 27 * (xs ** 2) * (2 + xs + xs ** 2)
p1_rhs = (1 - xs) * (25 * xs ** 3 + 62 * xs ** 2 + 128 * xs + 64)
assert np.max(np.abs(p1_lhs - p1_rhs)) < 1e-11 and np.min(p1_rhs) >= 0.0

p2_lhs = (1 + xs) * (4 - xs) ** 2 - 6 * (xs ** 2) * (2 + xs) * (2 - xs) ** 2
p2_rhs = (1 - xs) * (16 * (1 - xs ** 2) + 15 * xs * (1 - xs) + 6 * xs * (1 - xs ** 2) + 3 * xs + 6 * xs ** 4)
assert np.max(np.abs(p2_lhs - p2_rhs)) < 1e-11 and np.min(p2_rhs) >= 0.0
assert 16.0 / 27.0 + (math.pi ** 2) / 36.0 < 0.87

# (d) Check Galois conjugate sign D(-p^{3/2}) < 0 < D(p^{3/2}) for alpha = 3/2
def fbm_cov(k, alpha):
    idx = np.arange(1, k + 1, dtype=float)
    I, J = np.meshgrid(idx, idx, indexing="ij")
    return 0.5 * (I ** alpha + J ** alpha - np.abs(I - J) ** alpha)

for p in [3, 5, 7, 11]:
    S = fbm_cov(p - 1, 1.5)
    Minv = np.linalg.inv(S)
    ones = np.ones(p - 1)
    a_prev = np.arange(1, p, dtype=float) ** 1.5
    d_vec = 0.5 * (a_prev - a_prev[::-1])
    X = p ** 1.5
    c_pos = 0.5 * X * ones + d_vec
    c_neg = -0.5 * X * ones + d_vec
    D_pos = X - float(c_pos @ Minv @ c_pos)
    D_neg = -X - float(c_neg @ Minv @ c_neg)
    assert D_pos > 0.0 and D_neg < 0.0

print("All analytical and numerical checks for Paper 14 PASSED.")

# ----------------------------------------------------------------------
# 2. Generate publication-quality two-panel figure (PDF + PNG for README)
# ----------------------------------------------------------------------
script_dir = os.path.dirname(os.path.abspath(__file__))
repo_root = os.path.dirname(script_dir)
fig_dir = os.path.join(repo_root, "paper", "figures")
assets_dir = os.path.join(repo_root, "assets")
os.makedirs(fig_dir, exist_ok=True)
os.makedirs(assets_dir, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.labelsize": 10.5,
    "axes.titlesize": 11,
    "legend.fontsize": 8.8,
    "xtick.labelsize": 9.5,
    "ytick.labelsize": 9.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

fig, axes = plt.subplots(1, 2, figsize=(10.6, 4.1), dpi=200)

# Panel (a): Normalized decay rates L_k(alpha) = lambda_k / k^alpha and continuous RKHS limit L_inf(alpha)
ax = axes[0]
ks = np.arange(1, 26)
palette = {0.5: "#2e7d32", 1.0: "#555555", 1.25: "#1f5a99", 1.5: "#d97706", 1.75: "#b83227"}
for alpha in [0.5, 1.0, 1.25, 1.5, 1.75]:
    if alpha <= 1.0:
        Lks = np.ones_like(ks, dtype=float)
        Linf = 1.0
    else:
        Lks = []
        for k in ks:
            C = fbm_cov(k, alpha)
            a = np.arange(1, k + 1, dtype=float) ** alpha
            Lks.append(float(a @ np.linalg.solve(C, a)) / (k ** alpha))
        Lks = np.array(Lks)
        Linf = gamma(2.0 - alpha) * gamma((alpha + 1.0) / 2.0) / gamma((3.0 - alpha) / 2.0)
    lbl = rf"$\alpha = {alpha}$" + (rf" ($L_\infty = {Linf:.3f}$)" if alpha > 1 else r" ($L_k \equiv 1$)")
    ax.plot(ks, Lks, marker="o", ms=3.2, lw=1.8, color=palette[alpha], label=lbl)
    if alpha > 1.0:
        ax.axhline(Linf, color=palette[alpha], lw=0.9, ls="--", alpha=0.65)

ax.set_xlabel(r"Lattice index $k$")
ax.set_ylabel(r"Normalized rate $L_k(\alpha) = \lambda_k(\alpha)/k^\alpha$")
ax.set_title(r"(a) Exact rates $L_k(\alpha)$ vs.\ continuous RKHS limit $L_\infty(\alpha)$")
ax.set_xlim(1, 25)
ax.set_ylim(0.92, 2.38)
ax.grid(alpha=0.25, lw=0.6)
ax.legend(loc="upper left", frameon=True, framealpha=0.92)

# Panel (b): Cell-average dual error bound vs threshold 1 across alpha in (1, 2)
ax = axes[1]
alphas_grid = np.linspace(1.02, 1.98, 120)
x_grid = alphas_grid - 1.0
t1 = (x_grid ** 2) * (2 + x_grid + x_grid ** 2) / (4 * (1 + x_grid) * (1 + x_grid / 2) * (1 - x_grid / 4) ** 2)
t2 = (np.pi ** 2 / 24.0) * (x_grid ** 2) * (2 + x_grid) * (1 - x_grid / 2) ** 2 / ((1 + x_grid) * (1 - x_grid / 4) ** 2)
elem_ub = t1 + t2

# Exact numerical k*(1 - L_k/L_inf)/alpha at k=160 for sample alpha values
sample_alphas = [1.05, 1.15, 1.25, 1.4, 1.5, 1.65, 1.75, 1.85, 1.95]
exact_vals = []
for al in sample_alphas:
    k = 160
    C = fbm_cov(k, al)
    a = np.arange(1, k + 1, dtype=float) ** al
    Lk = float(a @ np.linalg.solve(C, a)) / (k ** al)
    Linf = gamma(2.0 - al) * gamma((al + 1.0) / 2.0) / gamma((3.0 - al) / 2.0)
    exact_vals.append(k * (1.0 - Lk / Linf) / al)

ax.plot(alphas_grid, elem_ub, color="#1f5a99", lw=2.2, label=r"Analytic bound (Lemma 3.4, $\leq 0.867$)")
ax.plot(sample_alphas, exact_vals, "o-", color="#b83227", ms=4.5, lw=1.6, label=r"Exact $k(1 - L_k/L_\infty)/\alpha$ ($k=160$)")
ax.axhline(1.0, color="#222222", lw=1.2, ls="--", label=r"Strict separation threshold ($< 1$)")
ax.set_xlabel(r"Index $\alpha \in ]1, 2[$")
ax.set_ylabel(r"Relative discretization loss $k(1 - L_k/L_\infty)/\alpha$")
ax.set_title(r"(b) Uniform separation bound for $\lambda_k > \lambda_p$ ($k > p$)")
ax.set_xlim(1.0, 2.0)
ax.set_ylim(0.0, 1.12)
ax.grid(alpha=0.25, lw=0.6)
ax.legend(loc="upper left", frameon=True, framealpha=0.92)

fig.tight_layout(w_pad=2.2)
pdf_path = os.path.join(fig_dir, "fig_rkhs_separation.pdf")
png_path = os.path.join(assets_dir, "rkhs-separation.png")
fig.savefig(pdf_path, bbox_inches="tight")
fig.savefig(png_path, bbox_inches="tight", dpi=200)
plt.close(fig)
print("Saved figure:", pdf_path)
