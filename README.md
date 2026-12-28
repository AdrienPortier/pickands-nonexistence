# Nonexistence of Closed-Form Formulas for Pickands and Piterbarg Constants

**Adrien Portier**

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/pickands-nonexistence.pdf)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)

Pickands and Piterbarg constants are the exact leading tail coefficients of high-level excursions for stationary and non-stationary Gaussian processes, discrete-time Gaussian monitoring, and Gaussian queues. Closed-form evaluations are known only in the Brownian ($`\alpha = 1`$) and quadratic ($`\alpha = 2`$) cases. The [manuscript](paper/pickands-nonexistence.pdf) proves nonexistence theorems for these constants across both differential-algebraic classes (D-finite functions, order-1 algebraic differential equations, the explicit special-function class $`\mathcal{E}`$, and all algebraic differential equations $`\mathcal{DA}`$) and o-minimal classes ($`\mathbb{R}_{\mathrm{an},\exp}`$ and $`\mathbb{R}_{\mathrm{an}^*,\exp}`$), showing in particular that discrete-time monitoring breaks all differential algebraicity even for standard Brownian motion ($`\alpha = 1`$) and for every rational Hurst index $`H = \alpha/2 \in (0, 1)\cap\mathbb{Q}`$.

## Main results

| Function | D-finite | Order-1 ADE | $`\mathcal{E}`$ & $`\mathcal{DA}`$ (any ADE) | $`\mathbb{R}_{\mathrm{an},\exp}`$ & $`\mathbb{R}_{\mathrm{an}^*,\exp}`$ | Reference |
| :--- | :---: | :---: | :---: | :---: | :--- |
| $`\delta \mapsto \mathcal{H}_2^\delta = \frac{1}{\delta}\operatorname{erf}(\frac{\delta}{2})`$ | Yes | Yes | Yes | No | Theorem&nbsp;1.3(i) |
| $`\delta \mapsto \mathcal{H}_1^\delta`$ | No | No | No (every open $`I`$) | No | Theorem&nbsp;1.3(ii) |
| $`\delta \mapsto \mathcal{H}_\alpha^\delta`$, $`\alpha \in\left]0,2\right[\cap\mathbb{Q}\setminus\{1\}`$ | No | No | No | No | Theorem&nbsp;1.3(iii) |
| $`\delta \mapsto \mathcal{H}_\alpha^\delta`$, $`\alpha \in\left]0,2\right[\setminus\mathbb{Q}`$ | No (all $`\alpha`$) | No $`(\alpha\notin\mathcal{E}_{\mathrm{exc}})`$ | No $`(\alpha\notin\mathcal{E}_{\mathrm{exc}})`$ | No (all $`\alpha`$) | Theorem&nbsp;1.3(iii)–(iv) |
| $`\delta \mapsto \mathcal{P}_1^{b,\delta}`$ (all $`b \gt 0`$) | No | No | No (every open $`I`$) | No | Theorem&nbsp;1.4(ii) |
| $`\delta \mapsto \mathcal{P}_\alpha^{b,\delta}`$ ($`\alpha \in\left]0,1\right[\cap\mathbb{Q}`$, all $`b \gt 0`$) | No | No | No | No ($`b \gt 1`$) | Theorem&nbsp;1.4(i)–(iii) |
| $`b \mapsto \mathcal{P}_\alpha^{b,\delta}`$ ($`\delta \gt 0`$, all $`\alpha \in\left]0,2\right]`$) | Open | Open | Open | No | Theorem&nbsp;1.4(iii) |
| $`b \mapsto \mathcal{P}_\alpha^{b,\mathbb{R}},\, \mathcal{P}_\alpha^b`$ (continuous) | $`\alpha=1,2`$: Yes | $`\alpha=1,2`$: Yes | $`\alpha=1,2`$: Yes | Yes on $`[b_0,\infty[`$ | Theorem&nbsp;1.4(iii) |
| $`\alpha \mapsto \mathcal{H}_\alpha,\, \mathcal{H}_\alpha^\delta`$ on $`]0,\alpha_0[`$ | No | No | Open $`(\text{order}\ge2)`$ | Open | Theorem&nbsp;1.5(i) |
| $`T \mapsto \mathcal{H}_\alpha(T)`$ ($`\alpha = 2`$ / $`\alpha = 1`$ / $`\alpha \notin \mathbb{Q}`$) | Yes / Yes / No | Yes / Open / Open | Yes / Yes / Open | Yes / No / Open | Theorem&nbsp;1.5(ii) |

![Classes of closed-form functions: known functions on the left, results of this paper on the right](assets/function-classes.png)

> Figure 1 of the manuscript. The two families of classes of closed-form functions (Definitions 1.1–1.2): differential-algebraic classes ($`\text{D-finite} \subset \mathcal{E} \subset \mathcal{DA}`$) and o-minimal structures ($`\mathbb{R}_{\mathrm{an}} \subset \mathbb{R}_{\mathrm{an},\exp} \subset \mathbb{R}_{\mathrm{an}^*,\exp}`$), showing known functions on the left and all proved results and open questions of this paper on the right.

![Classification across all roughness indices alpha and constant families](assets/regime-map.png)

> Additional illustration, not in the manuscript. Classification across all indices $`\alpha \in (0, 2]`$ and Pickands–Piterbarg constant families, separating known closed forms ($`\alpha \in \{1, 2\}`$), proved nonexistence in both families, partial obstructions, and open questions.

![Structure of the proofs](assets/proof-structure.png)

![RKHS rate separation for alpha in (1, 2)](assets/rkhs-separation.png)

> Figure 2 of the manuscript. Decay rates $`L_k(\alpha) = \lambda_k(\alpha)/k^\alpha`$ with their limits $`L_\infty(\alpha)`$, and the bound proved in Lemma 3.4.

## Reproduce the verification checks and figures

```sh
cd verification
python -m pip install -r requirements.txt
python function_classes.py
python regime_map.py
python verify_and_plot.py
```

The proofs do not depend on any numerical computation.

## Build the manuscript

```sh
cd paper
latexmk -pdf pickands-nonexistence.tex
```

## Companion repositories

- [implied-volatility-gig-nonexistence](https://github.com/AdrienPortier/implied-volatility-gig-nonexistence): nonexistence of explicit formulas for the Black–Scholes implied volatility and generalized inverse Gaussian quantiles ([Hexagon](https://hexagonmath.org/2612.08905v1), [alphaXiv](https://www.alphaxiv.org/abs/2612.implied-volatility-generalized-inverse-gaussian-quantiles)).
- [spread-basket-options-nonexistence](https://github.com/AdrienPortier/spread-basket-options-nonexistence): nonexistence of closed-form formulas for spread and basket options ([Hexagon](https://hexagonmath.org/2612.08918v1), [alphaXiv](https://www.alphaxiv.org/abs/2612.lognormal-mixtures-spread-basket-options)).
- [stable-densities-definability](https://github.com/AdrienPortier/stable-densities-definability): nonexistence of closed-form densities for stable distributions.
- [pickands-logarithmic-asymptotics](https://github.com/AdrienPortier/pickands-logarithmic-asymptotics): exact logarithmic asymptotics as $`\alpha \uparrow 2`$.
- [pickands-explicit-bounds](https://github.com/AdrienPortier/pickands-explicit-bounds): certified non-asymptotic two-sided bounds on $`\mathcal{H}_\alpha`$ and computer-assisted disproof of $`\mathcal{H}_\alpha = 1/\Gamma(1/\alpha)`$ on $`[1.76, 2)`$.
- [pickands-small-alpha-asymptotics](https://github.com/AdrienPortier/pickands-small-alpha-asymptotics): exact rough-limit asymptotics and freezing transitions as $`\alpha \downarrow 0`$.

## Citation

```bibtex
@misc{portier2026pickandsnonexistence,
  title  = {Nonexistence of Closed-Form Formulas for {P}ickands and {P}iterbarg Constants},
  author = {Portier, Adrien},
  year   = {2026},
  note   = {Preprint}
}
```
