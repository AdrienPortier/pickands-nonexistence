# Nonexistence of Closed-Form Formulas for Pickands and Piterbarg Constants

**Adrien Portier**

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/pickands-nonexistence.pdf)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)

Pickands and Piterbarg constants are the exact leading tail coefficients of high-level excursions for stationary and non-stationary Gaussian processes, discrete-time Gaussian monitoring, and Gaussian queues. Closed-form evaluations are known only in the Brownian ($\alpha = 1$) and quadratic ($\alpha = 2$) cases. The [manuscript](paper/pickands-nonexistence.pdf) proves the first class-wide nonexistence theorems for these constants across both differential-algebraic classes (D-finite functions, order-1 algebraic differential equations, the explicit special-function class $\mathcal{E}$, and all algebraic differential equations $\mathcal{DA}$) and o-minimal classes ($\mathbb{R}_{\mathrm{an},\exp}$ and $\mathbb{R}_{\mathrm{an}^*,\exp}$), showing in particular that discrete-time monitoring breaks all differential algebraicity even for standard Brownian motion ($\alpha = 1$) and for every rational Hurst index $H = \alpha/2 \in (0, 1)\cap\mathbb{Q}$.

## Main results

| Function | D-finite | Order-1 ADE | $\mathcal{E}$ & $\mathcal{DA}$ (any ADE) | $\mathbb{R}_{\mathrm{an},\exp}$ & $\mathbb{R}_{\mathrm{an}^*,\exp}$ | Reference |
| :--- | :---: | :---: | :---: | :---: | :--- |
| $\delta \mapsto \mathcal{H}_2^\delta = \frac{1}{\delta}\operatorname{erf}(\frac{\delta}{2})$ | Yes | Yes | Yes | No | Theorem 1.1(i) |
| $\delta \mapsto \mathcal{H}_1^\delta$ | No | No | No (every open $I$) | No | Theorem 1.1(ii) |
| $\delta \mapsto \mathcal{H}_\alpha^\delta$, $\alpha \in ]0,2[\cap\mathbb{Q}\setminus\{1\}$ | No | No | No | No | Theorem 1.1(iii) |
| $\delta \mapsto \mathcal{H}_\alpha^\delta$, $\alpha \in ]0,2[\setminus\mathbb{Q}$ | No (all $\alpha$) | No ($\alpha \notin \mathcal{E}_{\mathrm{exc}}$) | No ($\alpha \notin \mathcal{E}_{\mathrm{exc}}$) | No (all $\alpha$) | Theorem 1.1(iii)--(iv) |
| $\delta \mapsto \mathcal{P}_\alpha^{b,\delta}$ ($\alpha \in ]0,1[\cap\mathbb{Q}$, $b > 0$; or $\alpha = b = 1$) | No | No | No | No ($b > 1$) | Theorem 1.2(i)--(iii) |
| $b \mapsto \mathcal{P}_\alpha^{b,\delta}$ ($\delta > 0$, all $\alpha \in ]0,2]$) | Open | Open | Open | No | Theorem 1.2(iii) |
| $b \mapsto \mathcal{P}_\alpha^{b,\mathbb{R}},\, \mathcal{P}_\alpha^b$ (continuous) | $\alpha=1,2$: Yes | $\alpha=1,2$: Yes | $\alpha=1,2$: Yes | Yes on $[b_0,\infty[$ | Theorem 1.2(iii) |
| $\alpha \mapsto \mathcal{H}_\alpha,\, \mathcal{H}_\alpha^\delta$ on $]0,\alpha_0[$ | No | No | Open (order $\ge 2$) | Open | Theorem 1.3(i) |
| $T \mapsto \mathcal{H}_\alpha(T)$ ($\alpha = 2$ / $\alpha = 1$ / $\alpha \notin \mathbb{Q}$) | Yes / Yes / No | Yes / Open / Open | Yes / Yes / Open | Yes / No / Open | Theorem 1.3(ii) |

![RKHS rate separation for alpha in (1, 2)](assets/rkhs-separation.png)

## Reproduce the verification checks and figure

```sh
cd verification
python -m pip install -r requirements.txt
python verify_and_plot.py
```

The proofs do not depend on any numerical computation.

## Build the manuscript

```sh
cd paper
latexmk -pdf pickands-nonexistence.tex
```

## Companion repositories

- [pickands-logarithmic-asymptotics](https://github.com/AdrienPortier/pickands-logarithmic-asymptotics): exact logarithmic asymptotics as $\alpha \uparrow 2$.
- [pickands-explicit-bounds](https://github.com/AdrienPortier/pickands-explicit-bounds): certified non-asymptotic two-sided bounds on $\mathcal{H}_\alpha$ and computer-assisted disproof of $\mathcal{H}_\alpha = 1/\Gamma(1/\alpha)$ on $[1.76, 2)$.
- [pickands-small-alpha-asymptotics](https://github.com/AdrienPortier/pickands-small-alpha-asymptotics): exact rough-limit asymptotics and freezing transitions as $\alpha \downarrow 0$.

## Citation

```bibtex
@misc{portier2026pickandsnonexistence,
  title  = {Nonexistence of Closed-Form Formulas for {P}ickands and {P}iterbarg Constants},
  author = {Portier, Adrien},
  year   = {2026},
  note   = {Preprint}
}
```
