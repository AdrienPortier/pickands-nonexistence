"""Draws assets/regime-map.png (illustration of the README):
classification of Pickands and Piterbarg constants across alpha in ]0, 2].

Usage: python regime_map.py
Needs matplotlib and LaTeX.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.size": 8.6,
    "text.latex.preamble": r"\usepackage[T1]{fontenc}\usepackage{lmodern,amsmath,amssymb}",
})

# Palette harmonized with the series
STYLES = {
    "closed": dict(fc="#fde9d9", ec="#c8590b", lw=1.1, ls="-", tc="#8a3800"),
    "none":   dict(fc="#dce8f6", ec="#1f4e8c", lw=1.0, ls="-", tc="#143766"),
    "part":   dict(fc="#e6f2f0", ec="#28706e", lw=0.95, ls="-", tc="#174d4b"),
    "open":   dict(fc="#f5f5f5", ec="#9a9a9a", lw=0.85, ls=(0, (3, 2)), tc="#555555"),
}


def cell(ax, x, y, w, h, kind, lines):
    st = STYLES[kind]
    pad = 0.045
    box = FancyBboxPatch(
        (x + pad, y + pad), w - 2 * pad, h - 2 * pad,
        boxstyle="round,pad=0.02,rounding_size=0.07",
        facecolor=st["fc"], edgecolor=st["ec"],
        linewidth=st["lw"], linestyle=st["ls"], zorder=2
    )
    ax.add_patch(box)
    text = "\n".join(lines)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            color=st["tc"], linespacing=1.24, zorder=3)


def main():
    fig_w, fig_h = 10.6, 5.85
    fig = plt.figure(figsize=(fig_w, fig_h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, fig_w)
    ax.set_ylim(0, fig_h)
    ax.axis("off")

    left_w = 2.08
    col_ws = [1.46, 1.56, 1.24, 1.46, 1.56, 1.12]
    xs = [left_w]
    for w in col_ws[:-1]:
        xs.append(xs[-1] + w)
    right_x = xs[-1] + col_ws[-1]

    # Top title & alpha-axis strip
    ax.text(left_w + (right_x - left_w) / 2, 5.62,
            r"\textbf{Classification across all roughness indices $\boldsymbol{\alpha \in\,]0,2]}$ and constant families}",
            ha="center", va="center", fontsize=10.5)

    # Continuum bar for alpha in ]0, 2]
    bar_y = 5.25
    ax.annotate("", xy=(right_x - 0.12, bar_y), xytext=(left_w + 0.08, bar_y),
                arrowprops=dict(arrowstyle="-|>", color="#333333", lw=1.0))
    ax.text(right_x - 0.02, bar_y, r"$\alpha$", va="center", ha="left", fontsize=9.5)
    # Mark alpha = 0, 1, 2
    x_zero = left_w + 0.10
    x_one = xs[2] + col_ws[2] / 2
    x_two = xs[5] + col_ws[5] / 2
    ax.plot(x_zero, bar_y, "o", ms=4.5, mec="#333333", mfc="white", zorder=4)
    ax.text(x_zero, bar_y + 0.14, r"$0$", ha="center", va="bottom", fontsize=8.3)
    for xm, lbl in [(x_one, r"$\alpha=1$ (Brownian)"), (x_two, r"$\alpha=2$ (quadratic)")]:
        ax.plot(xm, bar_y, "D", ms=5.5, color="#c8590b", zorder=5)
        ax.text(xm, bar_y + 0.13, lbl, ha="center", va="bottom", fontsize=8.2, color="#8a3800")

    # Column headers
    col_headers = [
        r"$\alpha \in\,]0,1[\,\cap\,\mathbb{Q}$" + "\n" + r"{\scriptsize(e.g.\ $\alpha=\frac12$)}",
        r"$\alpha \in\,]0,1[\,\setminus\,\mathbb{Q}$" + "\n" + r"{\scriptsize(irrational)}",
        r"$\alpha = 1$" + "\n" + r"{\scriptsize(Brownian)}",
        r"$\alpha \in\,]1,2[\,\cap\,\mathbb{Q}$" + "\n" + r"{\scriptsize(e.g.\ $\alpha=\frac32$)}",
        r"$\alpha \in\,]1,2[\,\setminus\,\mathbb{Q}$" + "\n" + r"{\scriptsize(irrational)}",
        r"$\alpha = 2$" + "\n" + r"{\scriptsize(quadratic)}",
    ]
    hdr_y = 4.82
    for x, w, txt in zip(xs, col_ws, col_headers):
        ax.text(x + w / 2, hdr_y, txt, ha="center", va="center", fontsize=8.5, linespacing=1.15)
    ax.plot([0.12, right_x], [4.54, 4.54], color="#444444", lw=0.8)

    # Row specifications (5 rows + bottom full-width row for alpha -> H_alpha)
    row_h = 0.67
    row_ys = [3.84, 3.14, 2.44, 1.74, 1.04]
    row_labels = [
        (r"$\boldsymbol{\delta \mapsto \mathcal{H}_\alpha^\delta}$", r"{\scriptsize Discrete Pickands}"),
        (r"$\boldsymbol{\delta \mapsto \mathcal{P}_\alpha^{b,\delta}}$", r"{\scriptsize Discrete Piterbarg ($\delta$)}"),
        (r"$\boldsymbol{b \mapsto \mathcal{P}_\alpha^{b,\delta}}$", r"{\scriptsize Discrete Piterbarg ($b$)}"),
        (r"$\boldsymbol{b \mapsto \mathcal{P}_\alpha^{b,\mathbb{R}},\ \mathcal{P}_\alpha^b}$", r"{\scriptsize Continuous Piterbarg}"),
        (r"$\boldsymbol{T \mapsto \mathcal{H}_\alpha(T)}$", r"{\scriptsize Finite-horizon Pickands}"),
    ]

    for y, (main_l, sub_l) in zip(row_ys, row_labels):
        ax.text(0.14, y + row_h / 2 + 0.08, main_l, va="center", ha="left", fontsize=9.1)
        ax.text(0.14, y + row_h / 2 - 0.13, sub_l, va="center", ha="left", color="#555555")

    # Row 0: delta -> H_alpha^delta (Theorem 1.3)
    y = row_ys[0]
    cell(ax, xs[0], y, col_ws[0], row_h, "none",
         [r"\textbf{No closed form}", r"$\notin\mathcal{DA}$, $\notin\mathbb{R}_{\mathrm{an}^*,\exp}$"])
    cell(ax, xs[1], y, col_ws[1], row_h, "none",
         [r"\textbf{No closed form}", r"$\notin\mathcal{DA}$ ($\notin\mathcal{E}_{\mathrm{exc}}$), $\notin\mathrm{D\text{-}fin}$",
          r"$\notin\mathbb{R}_{\mathrm{an}^*,\exp}$ (all $\alpha$)"])
    cell(ax, xs[2], y, col_ws[2], row_h, "none",
         [r"\textbf{No closed form}", r"$\notin\mathcal{DA}$ (every $I$)", r"$\notin\mathbb{R}_{\mathrm{an}^*,\exp}$"])
    cell(ax, xs[3], y, col_ws[3], row_h, "none",
         [r"\textbf{No closed form}", r"$\notin\mathcal{DA}$, $\notin\mathbb{R}_{\mathrm{an}^*,\exp}$"])
    cell(ax, xs[4], y, col_ws[4], row_h, "none",
         [r"\textbf{No closed form}", r"$\notin\mathcal{DA}$ ($\notin\mathcal{E}_{\mathrm{exc}}$), $\notin\mathrm{D\text{-}fin}$",
          r"$\notin\mathbb{R}_{\mathrm{an}^*,\exp}$ (all $\alpha$)"])
    cell(ax, xs[5], y, col_ws[5], row_h, "closed",
         [r"\textbf{D-finite}", r"$\frac{1}{\delta}\operatorname{erf}(\frac{\delta}{2})$", r"{\scriptsize($\notin\mathbb{R}_{\mathrm{an}^*,\exp}$)}"])

    # Row 1: delta -> P_alpha^{b,delta} (Theorem 1.4)
    y = row_ys[1]
    cell(ax, xs[0], y, col_ws[0], row_h, "none",
         [r"\textbf{No closed form}", r"$\notin\mathcal{DA}$ (all $b>0$)", r"$\notin\mathbb{R}_{\mathrm{an}^*,\exp}$ ($b>1$)"])
    cell(ax, xs[1], y, col_ws[1], row_h, "none",
         [r"\textbf{No closed form}", r"$\notin\mathcal{DA}$ ($\notin\mathcal{E}_{\mathrm{exc}}(b)$)", r"$\notin\mathbb{R}_{\mathrm{an}^*,\exp}$ ($b>1$)"])
    cell(ax, xs[2], y, col_ws[2], row_h, "none",
         [r"\textbf{No closed form}", r"$\notin\mathcal{DA}$ (every $I$)", r"$\notin\mathbb{R}_{\mathrm{an}^*,\exp}$ (all $b>0$)"])
    cell(ax, xs[3], y, col_ws[3] + col_ws[4] + col_ws[5], row_h, "part",
         [r"\textbf{Not definable in $\boldsymbol{\mathbb{R}_{\mathrm{an}^*,\exp}}$} for $b>1$ (all $\alpha\in\,]1,2]$)",
          r"$\mathcal{DA}$ / D-finite: open (Thm.\ 1.4(iii))"])

    # Row 2: b -> P_alpha^{b,delta} (Theorem 1.4(iii))
    y = row_ys[2]
    cell(ax, xs[0], y, right_x - xs[0], row_h, "part",
         [r"\textbf{Not definable in $\boldsymbol{\mathbb{R}_{\mathrm{an}^*,\exp}}$ on $\boldsymbol{]M,\infty[}$} for \emph{every} $\alpha\in\,]0,2]$ and $\delta>0$ (Thm.\ 1.4(iii)); $\mathcal{DA}$ open"])

    # Row 3: b -> P_alpha^{b,R}, P_alpha^b (Theorem 1.4(iii))
    y = row_ys[3]
    cell(ax, xs[0], y, col_ws[0] + col_ws[1], row_h, "part",
         [r"\textbf{Analytic at $\boldsymbol{b=\infty}$ ($\boldsymbol{\in\mathbb{R}_{\mathrm{an}}}$)} on $[b_0,\infty[$", r"$\mathcal{DA}$ / D-finite: open"])
    cell(ax, xs[2], y, col_ws[2], row_h, "closed",
         [r"\textbf{Rational}", r"$1+\frac{2}{b}-\frac{1}{2b+1}$", r"{\scriptsize $\in\mathrm{D\text{-}fin}\cap\mathbb{R}_{\mathrm{an}}$}"])
    cell(ax, xs[3], y, col_ws[3] + col_ws[4], row_h, "part",
         [r"\textbf{Analytic at $\boldsymbol{b=\infty}$ ($\boldsymbol{\in\mathbb{R}_{\mathrm{an}}}$)} on $[b_0,\infty[$", r"$\mathcal{DA}$ / D-finite: open"])
    cell(ax, xs[5], y, col_ws[5], row_h, "closed",
         [r"\textbf{Algebraic}", r"$\sqrt{1+1/b}$", r"{\scriptsize $\in\mathrm{D\text{-}fin}\cap\mathbb{R}_{\mathrm{an}}$}"])

    # Row 4: T -> H_alpha(T) (Theorem 1.5(ii))
    y = row_ys[4]
    cell(ax, xs[0], y, col_ws[0], row_h, "open",
         [r"\textbf{Open}", r"{\scriptsize D-fin, $\mathcal{DA}$, $\mathbb{R}_{\mathrm{an}^*,\exp}$}"])
    cell(ax, xs[1], y, col_ws[1], row_h, "part",
         [r"\textbf{Not D-finite}", r"on $]M,\infty[$ (Thm.\ 1.5)", r"{\scriptsize $\mathcal{DA}$, $\mathbb{R}_{\mathrm{an}^*,\exp}$ open}"])
    cell(ax, xs[2], y, col_ws[2], row_h, "closed",
         [r"\textbf{D-finite}", r"{\scriptsize explicit via $\Phi, e^{-T/4}$}", r"{\scriptsize($\notin\mathbb{R}_{\mathrm{an}^*,\exp}$)}"])
    cell(ax, xs[3], y, col_ws[3], row_h, "open",
         [r"\textbf{Open}", r"{\scriptsize D-fin, $\mathcal{DA}$, $\mathbb{R}_{\mathrm{an}^*,\exp}$}"])
    cell(ax, xs[4], y, col_ws[4], row_h, "part",
         [r"\textbf{Not D-finite}", r"on $]M,\infty[$ (Thm.\ 1.5)", r"{\scriptsize $\mathcal{DA}$, $\mathbb{R}_{\mathrm{an}^*,\exp}$ open}"])
    cell(ax, xs[5], y, col_ws[5], row_h, "closed",
         [r"\textbf{Affine}", r"$1 + T/\sqrt{\pi}$", r"{\scriptsize $\in\mathrm{D\text{-}fin}\cap\mathbb{R}_{\mathrm{an}}$}"])

    # Bottom row: alpha -> H_alpha, H_alpha^delta (Theorem 1.5(i))
    y_bot = 0.42
    bot_h = 0.54
    ax.plot([0.12, right_x], [1.00, 1.00], color="#888888", lw=0.6, ls=":")
    ax.text(0.14, y_bot + bot_h / 2 + 0.08, r"$\boldsymbol{\alpha \mapsto \mathcal{H}_\alpha,\ \mathcal{H}_\alpha^\delta}$",
            va="center", ha="left", fontsize=9.1)
    ax.text(0.14, y_bot + bot_h / 2 - 0.12, r"{\scriptsize Roughness index on $]0,\alpha_0[$}",
            va="center", ha="left", color="#555555")
    cell(ax, xs[0], y_bot, right_x - xs[0], bot_h, "part",
         [r"\textbf{Not D-finite and no order-1 ADE} on any $]0,\alpha_0[$ (Thm.\ 1.5(i)); order $\ge 2$ ADEs and $\mathbb{R}_{\mathrm{an}^*,\exp}$ open (Sec.\ 6)"])

    # Legend at very bottom
    ly = 0.16
    leg = [
        (0.14, "closed", r"Classical closed form ($\alpha=1,2$)"),
        (2.60, "none",   r"No closed form ($\notin\mathcal{DA},\,\notin\mathbb{R}_{\mathrm{an}^*,\exp}$)"),
        (5.68, "part",   r"Partial classification (one class resolved)"),
        (8.78, "open",   r"Open in both classes"),
    ]
    for lx, kind, txt in leg:
        st = STYLES[kind]
        ax.add_patch(FancyBboxPatch((lx, ly - 0.08), 0.24, 0.16,
                                    boxstyle="round,pad=0.01,rounding_size=0.04",
                                    fc=st["fc"], ec=st["ec"], lw=st["lw"], ls=st["ls"]))
        ax.text(lx + 0.31, ly, txt, va="center", ha="left", fontsize=8.3)

    here = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(here)
    png_out = os.path.join(repo_root, "assets", "regime-map.png")
    os.makedirs(os.path.dirname(png_out), exist_ok=True)
    fig.savefig(png_out, dpi=220)
    plt.close(fig)
    print("Saved:", png_out)


if __name__ == "__main__":
    main()
