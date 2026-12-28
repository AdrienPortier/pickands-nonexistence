"""Draws paper/figures/fig_function_classes.pdf and assets/function-classes.png:
the two orthogonal closed-form hierarchies and the results of the paper.

Usage: python function_classes.py
Needs matplotlib and LaTeX.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.size": 9.3,
    "text.latex.preamble": r"\usepackage[T1]{fontenc}\usepackage{lmodern,amsmath,amssymb}",
})

BLUE = "#1f4e8c"
OPEN_C = "#666666"
WIDTH, STEP, LINE, GAP, PAD = 8.45, 0.16, 0.175, 0.07, 0.125
GREYS_DA = ["1.0", "0.96", "0.91", "0.85"]
GREYS_OM = ["1.0", "0.95", "0.88"]

NOT = "not in the class"
OPEN = "open status"

# Hierarchy (a): Differential-algebraic classes (Definition 1.1)
CLASSES_DA = [
    (
        "All analytic / smooth functions",
        "listed here: differentially transcendental (no ADE of any order)",
        [
            [r"$\Gamma(x)$: H\"older (1886)"],
            [r"$\operatorname{Li}_{1/2}(z) = \sum_{k\ge 1} k^{-1/2} z^k$ (Lemma 2.3)"],
        ],
        [
            [r"\textbf{discrete Brownian} $\boldsymbol{\delta\mapsto\mathcal{H}_1^\delta}$\textbf{:} on every open $I$ (Thm.\ 1.3(ii))"],
            [r"\textbf{discrete} $\boldsymbol{\delta\mapsto\mathcal{H}_\alpha^\delta}$\textbf{:} all $\alpha\in\,]0,2[\,\cap\,\mathbb{Q}$ and",
             r"a.e.\ irrational $\alpha\notin\mathcal{E}_{\mathrm{exc}}$ on $]M,\infty[$ (Thm.\ 1.3(iii))"],
            [r"\textbf{discrete Piterbarg} $\boldsymbol{\delta\mapsto\mathcal{P}_\alpha^{b,\delta}}$\textbf{:} $\alpha\in\,]0,1[\,\cap\,\mathbb{Q}$,",
             r"a.e.\ $\alpha\in\,]0,1[$, and $\alpha=1$, all $b>0$ (Thm.\ 1.4(i)--(ii))"],
        ],
    ),
    (
        r"Differentially algebraic ($\boldsymbol{\mathcal{DA}}$)",
        "algebraic differential equation of any order",
        [
            [r"Painlev\'e transcendents, Weierstrass $\wp$, $\Phi_d$"],
        ],
        [
            [OPEN, r"$\alpha\mapsto\mathcal{H}_\alpha,\mathcal{H}_\alpha^\delta$: open for order $\ge 2$ (Sec.\ 6)"],
            [OPEN, r"$T\mapsto\mathcal{H}_\alpha(T)$ ($\alpha\notin\{1,2\}$), $b\mapsto\mathcal{P}_\alpha^{b,\mathbb{R}}$: open"],
        ],
    ),
    (
        r"Explicit functions ($\boldsymbol{\mathcal{E}}$)",
        r"Def.\ 1.1(iii): algebraic, order-1 ADE, linear ODE, $\Phi$, $\Phi^{-1}$",
        [
            [r"elementary functions, $\tan x$, Lambert $W$, $\Phi^{-1}$"],
        ],
        [
            [NOT, r"\textbf{index} $\boldsymbol{\alpha\mapsto\mathcal{H}_\alpha,\mathcal{H}_\alpha^\delta}$\textbf{:} no order-1 ADE",
             r"on $]0,\alpha_0[$ (Thm.\ 1.5(i)); multi-step $\mathcal{E}$ open"],
        ],
    ),
    (
        "D-finite functions",
        "linear ODE with polynomial coefficients",
        [
            [r"$e^x$, $\log x$, $\Phi$, Bessel, Airy, hypergeometric"],
            [r"$\mathcal{H}_2^\delta=\frac{1}{\delta}\operatorname{erf}(\frac{\delta}{2})$, $\mathcal{H}_1(T)$, $\mathcal{H}_2(T)$, $\mathcal{P}_{1,2}^{b,\mathbb{R}}$"],
        ],
        [
            [NOT, r"$\delta\mapsto\mathcal{H}_\alpha^\delta$ and $T\mapsto\mathcal{H}_\alpha(T)$: never D-finite for",
             r"any irrational $\alpha\in\,]0,2[$ (Thms.\ 1.3(iv), 1.5(ii))"],
            [NOT, r"$\alpha\mapsto\mathcal{H}_\alpha,\mathcal{H}_\alpha^\delta$: never D-finite on $]0,\alpha_0[$ (Thm.\ 1.5(i))"],
        ],
    ),
]

# Hierarchy (b): O-minimal classes on half-lines ]M, \infty[ (Definition 1.2)
CLASSES_OM = [
    (
        r"All functions on $\boldsymbol{]M,\infty[}$",
        r"listed here: not definable in $\mathbb{R}_{\mathrm{an}^*,\exp}$",
        [
            [r"$\bar\Phi(x)$ at $\infty$: divergent series (DMM 1997)"],
        ],
        [
            [r"\textbf{all discrete} $\boldsymbol{\delta\mapsto\mathcal{H}_\alpha^\delta}$\textbf{:} every $\alpha\in\,]0,2]$, incl.\ $\alpha=2$ (Thm.\ 1.3)"],
            [r"\textbf{discrete Piterbarg:} $b\mapsto\mathcal{P}_\alpha^{b,\delta}$ (all $\alpha,\delta$),",
             r"$\delta\mapsto\mathcal{P}_\alpha^{b,\delta}$ ($b>1$ or $\alpha=1$), $T\mapsto\mathcal{H}_1(T)$ (Thms.\ 1.4, 1.5)"],
        ],
    ),
    (
        r"Definable in $\boldsymbol{\mathbb{R}_{\mathrm{an}^*,\exp}}$ (contains $\boldsymbol{\mathbb{R}_{\mathrm{an},\exp}}$)",
        "exp and convergent generalized power series",
        [
            [r"$\zeta(x)$ on $]2,\infty[$, $\Gamma(x)$ on bounded $I$, Lambert $W$"],
        ],
        [
            [OPEN, r"$\alpha\mapsto\mathcal{H}_\alpha$ on $]0,\alpha_0[$ and $T\mapsto\mathcal{H}_\alpha(T)$ ($\alpha\notin\{1,2\}$): open"],
        ],
    ),
    (
        r"Analytic at $\boldsymbol{\infty}$ ($\boldsymbol{\subset\mathbb{R}_{\mathrm{an}}}$)",
        "convergent power series in $1/x$",
        [
            [r"rational functions at $\infty$; $\mathcal{P}_1^{b,\mathbb{R}}$, $\mathcal{P}_2^{b,\mathbb{R}}$"],
        ],
        [
            [r"\textbf{continuous Piterbarg} $\boldsymbol{b\mapsto\mathcal{P}_\alpha^{b,\mathbb{R}},\mathcal{P}_\alpha^b}$\textbf{:} analytic",
             r"at $b=\infty$ for \emph{every} $\alpha\in\,]0,2]$ (Thm.\ 1.4(iii))"],
        ],
    ),
]


def strip_tag(lines):
    if lines and lines[0] in (NOT, OPEN):
        return lines[0], lines[1:]
    return None, lines


def column_height(items):
    return sum(LINE * len(strip_tag(lines)[1]) + GAP for lines in items)


def block_height(classes):
    heights = [0.31 + max(column_height(c[2]), column_height(c[3])) + 0.04 for c in classes]
    return heights, PAD * (len(classes) - 1) + sum(heights)


def draw_items(ax, x, y, items, new):
    for raw in items:
        tag, lines = strip_tag(raw)
        colour = OPEN_C if tag == OPEN else (BLUE if new else "black")
        if tag == NOT:
            ax.plot(x, y - LINE / 2, "x", ms=5.2, mew=1.45, color=colour)
        elif tag == OPEN:
            ax.plot(x, y - LINE / 2, "D", ms=4.1, mew=0.9, mec=OPEN_C, mfc="white")
        else:
            ax.plot(x, y - LINE / 2, "s" if new else "o", ms=4.4, mew=0.9, mec=colour,
                    mfc=BLUE if new else "white")
        for i, line in enumerate(lines):
            ax.text(x + 0.115, y - LINE * (i + 0.5), line, va="center_baseline", color=colour)
        y -= LINE * len(lines) + GAP


def draw_panel(ax, classes, greys, top_y, middle, banner):
    heights, total_h = block_height(classes)
    n = len(classes)
    bottom_y = top_y - total_h
    ax.text(0.08, top_y + 0.16, banner, va="center", fontsize=10.2)
    cur_top = top_y
    for k, (title, text, known, new) in enumerate(classes):
        x = 0.06 + STEP * k
        y0 = bottom_y + PAD * k
        ax.add_patch(Rectangle((x, y0), WIDTH - 2 * x, cur_top - y0,
                               fc=greys[k], ec="black", lw=0.85, zorder=k - 10))
        label = r"\textbf{%s}" % title + (r"\quad{\small(%s)}" % text if text else "")
        ax.text(x + 0.11, cur_top - 0.155, label, va="center")
        y = cur_top - 0.31
        draw_items(ax, x + 0.19, y, known, False)
        draw_items(ax, middle + 0.19, y, new, True)
        ax.plot([middle, middle], [cur_top - heights[k] + 0.06, y - 0.01],
                color="0.45", lw=0.75, ls=(0, (4, 3)))
        cur_top -= heights[k]
    return bottom_y


def main():
    _, h_da = block_height(CLASSES_DA)
    _, h_om = block_height(CLASSES_OM)
    legend_h = 0.36
    header_h = 0.34
    banner_gap = 0.36
    inter_gap = 0.44
    total_height = legend_h + h_om + inter_gap + h_da + banner_gap + header_h + 0.12

    fig = plt.figure(figsize=(WIDTH, total_height))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, WIDTH)
    ax.set_ylim(0, total_height)
    ax.axis("off")

    middle = 3.88
    ax.text(0.20, total_height - 0.18, r"\textbf{Known functions and results}", va="center", fontsize=10)
    ax.text(middle + 0.12, total_height - 0.18, r"\textbf{Results of this paper}", va="center", fontsize=10, color=BLUE)

    top_da = total_height - header_h - banner_gap
    bot_da = draw_panel(ax, CLASSES_DA, GREYS_DA, top_da, middle,
                        r"\textbf{(a) Differential-algebraic classes} {\small(Definition 1.1)}")

    top_om = bot_da - inter_gap
    bot_om = draw_panel(ax, CLASSES_OM, GREYS_OM, top_om, middle,
                        r"\textbf{(b) O-minimal classes on half-lines} $\boldsymbol{]M,\infty[}$ {\small(Definition 1.2)}")

    # Compact legend at bottom
    ly = bot_om - 0.20
    entries = [
        ("o", "black", "white", r"Known function / result"),
        ("s", BLUE, BLUE, r"Proved location in this paper"),
        ("x", BLUE, BLUE, r"Proved excluded from this class"),
        ("D", OPEN_C, "white", r"Open question (Sec.\ 6)"),
    ]
    xs = [0.18, 2.22, 4.52, 6.80]
    for x0, (mk, ec, fc, txt) in zip(xs, entries):
        if mk == "x":
            ax.plot(x0, ly, "x", ms=5.2, mew=1.45, color=ec)
        else:
            ax.plot(x0, ly, mk, ms=4.5, mew=0.9, mec=ec, mfc=fc)
        ax.text(x0 + 0.12, ly, txt, va="center", fontsize=8.8, color=ec if ec != "black" else "black")

    here = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(here)
    pdf_out = os.path.join(repo_root, "paper", "figures", "fig_function_classes.pdf")
    png_out = os.path.join(repo_root, "assets", "function-classes.png")
    os.makedirs(os.path.dirname(pdf_out), exist_ok=True)
    os.makedirs(os.path.dirname(png_out), exist_ok=True)
    fig.savefig(pdf_out)
    fig.savefig(png_out, dpi=220)
    plt.close(fig)
    print("Saved:", pdf_out, png_out)


if __name__ == "__main__":
    main()
