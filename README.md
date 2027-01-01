# Nonexistence of Closed-Form Formulas for Pickands and Piterbarg Constants

**Adrien Portier** · Master's student in Actuarial Science, UCLouvain, Belgium

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/pickands-nonexistence.pdf)
[![Hexagon](https://img.shields.io/badge/Hexagon-2612.09844v1-0d7a72.svg)](https://hexagonmath.org/2612.09844v1)
[![Zenodo](https://zenodo.org/badge/DOI/10.5281/zenodo.25869604.svg)](https://doi.org/10.5281/zenodo.25869604)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0008--5975--0419-A6CE39.svg)](https://orcid.org/0009-0008-5975-0419)
[![Code license: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-blue.svg)](LICENSE)
[![Paper license: CC BY 4.0](https://img.shields.io/badge/Paper_license-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

Pickands and Piterbarg constants are the exact leading tail coefficients of high-level excursions for stationary and non-stationary Gaussian processes, discrete-time Gaussian monitoring, and Gaussian queues. Closed-form evaluations are known only in the Brownian ($`\alpha = 1`$) and quadratic ($`\alpha = 2`$) cases. The [manuscript](paper/pickands-nonexistence.pdf) proves nonexistence theorems for these constants across both differential-algebraic classes (D-finite functions, order-1 algebraic differential equations, the explicit special-function class $`\mathcal{E}`$, and all algebraic differential equations $`\mathcal{DA}`$) and o-minimal classes ($`\mathbb{R}_{\mathrm{an},\exp}`$ and $`\mathbb{R}_{\mathrm{an}^*,\exp}`$), showing in particular that discrete-time monitoring breaks all differential algebraicity even for standard Brownian motion ($`\alpha = 1`$) and for every rational Hurst index $`H = \alpha/2 \in (0, 1)\cap\mathbb{Q}`$.

## Results

| Function | Index | D&#8209;finite | ADE, order&nbsp;1 | ADE, any order | O&#8209;minimal | Theorem |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| $`\delta\mapsto\mathcal{H}_\alpha^\delta`$ | $`\alpha=2`$ | Yes | Yes | Yes | No | 1.3(i) |
| $`\delta\mapsto\mathcal{H}_\alpha^\delta`$ | $`\alpha=1`$ | No | No | No | No | 1.3(ii) |
| $`\delta\mapsto\mathcal{H}_\alpha^\delta`$ | $`\alpha\in\mathbb{Q}`$, $`\alpha\ne1,2`$ | No | No | No | No | 1.3(iii) |
| $`\delta\mapsto\mathcal{H}_\alpha^\delta`$ | $`\alpha\notin\mathbb{Q}`$ | No | No <sup>a</sup> | No <sup>a</sup> | No | 1.3(iii),&nbsp;(iv) |
| $`\delta\mapsto\mathcal{P}_\alpha^{b,\delta}`$ | $`\alpha=1`$ | No | No | No | No | 1.4(ii) |
| $`\delta\mapsto\mathcal{P}_\alpha^{b,\delta}`$ | $`\alpha\in\mathbb{Q}`$, $`\alpha\lt1`$ | No | No | No | No <sup>b</sup> | 1.4(i),&nbsp;(iii) |
| $`b\mapsto\mathcal{P}_\alpha^{b,\delta}`$ | all | Open | Open | Open | No | 1.4(iii) |
| $`b\mapsto\mathcal{P}_\alpha^{b,\mathbb{R}}`$, $`\mathcal{P}_\alpha^b`$ | $`\alpha=1,2`$ | Yes | Yes | Yes | Yes <sup>c</sup> | 1.4(iii) |
| $`b\mapsto\mathcal{P}_\alpha^{b,\mathbb{R}}`$, $`\mathcal{P}_\alpha^b`$ | other | Open | Open | Open | Yes <sup>c</sup> | 1.4(iii) |
| $`T\mapsto\mathcal{H}_\alpha(T)`$ | $`\alpha=2`$ | Yes | Yes | Yes | Yes | 1.5(ii) |
| $`T\mapsto\mathcal{H}_\alpha(T)`$ | $`\alpha=1`$ | Yes | Open | Yes | No | 1.5(ii) |
| $`T\mapsto\mathcal{H}_\alpha(T)`$ | $`\alpha\notin\mathbb{Q}`$ | No | Open | Open | Open | 1.5(ii) |
| $`\alpha\mapsto\mathcal{H}_\alpha`$, $`\mathcal{H}_\alpha^\delta`$ | near 0 | No | No | Open | Open | 1.5(i) |

An entry tells whether the function belongs to the class. ADE: solution of an algebraic differential equation of order 1, or of any order (class $`\mathcal{DA}`$, which contains the class $`\mathcal{E}`$ of explicit special functions). O-minimal: definable in $`\mathbb{R}_{\mathrm{an},\exp}`$ or in $`\mathbb{R}_{\mathrm{an}^*,\exp}`$. “No” is proved on every half-line $`]M,\infty[`$, and near 0 for the last row. The results for $`\mathcal{P}`$ hold for every $`b\gt0`$, and those for $`b\mapsto\mathcal{P}_\alpha^{b,\delta}`$ for every $`\delta\gt0`$, except as follows.

- <sup>a</sup> For $`\alpha`$ outside the exceptional set $`\mathcal{E}_{\mathrm{exc}}`$ of the theorem.
- <sup>b</sup> For $`b\gt1`$.
- <sup>c</sup> On a half-line $`[b_0,\infty[`$.

![Classes of closed-form functions: known functions on the left, results of this paper on the right](assets/function-classes.png)

> Figure 1 of the manuscript. The two families of classes of closed-form functions (Definitions 1.1–1.2): differential-algebraic classes (D-finite functions, $`\mathcal{E}`$, and $`\mathcal{DA}`$, each contained in the next) and o-minimal structures ($`\mathbb{R}_{\mathrm{an}} \subset \mathbb{R}_{\mathrm{an},\exp} \subset \mathbb{R}_{\mathrm{an}^*,\exp}`$), showing known functions on the left and all proved results and open questions of this paper on the right.

![Classification across all roughness indices alpha and constant families](assets/regime-map.png)

> Additional illustration, not in the manuscript. Classification across all indices $`\alpha \in (0, 2]`$ and Pickands–Piterbarg constant families, separating known closed forms ($`\alpha \in \{1, 2\}`$), proved nonexistence in both families, partial obstructions, and open questions.

![Structure of the proofs](assets/proof-structure.png)

![RKHS rate separation for alpha in (1, 2)](assets/rkhs-separation.png)

> Figure 2 of the manuscript. Decay rates $`L_k(\alpha) = \lambda_k(\alpha)/k^\alpha`$ with their limits $`L_\infty(\alpha)`$, and the bound proved in Lemma 3.4.

## Reproduce the results

```sh
cd verification
python -m pip install -r requirements.txt
python function_classes.py
python regime_map.py
python verify_and_plot.py
```

The proofs do not depend on any numerical computation.

## Build the paper

```sh
cd paper
latexmk -pdf pickands-nonexistence.tex
```

## Related papers

- [implied-volatility-gig-nonexistence](https://github.com/AdrienPortier/implied-volatility-gig-nonexistence): nonexistence of explicit formulas for the Black–Scholes implied volatility and generalized inverse Gaussian quantiles ([Hexagon](https://hexagonmath.org/2612.08905v1)).
- [spread-basket-options-nonexistence](https://github.com/AdrienPortier/spread-basket-options-nonexistence): nonexistence of closed-form formulas for spread and basket options ([Hexagon](https://hexagonmath.org/2612.08918v1)).
- [stable-densities-definability](https://github.com/AdrienPortier/stable-densities-definability): nonexistence of closed-form densities for stable distributions ([Hexagon](https://hexagonmath.org/2612.09826v1)).
- [pickands-logarithmic-asymptotics](https://github.com/AdrienPortier/pickands-logarithmic-asymptotics): exact logarithmic asymptotics as $`\alpha \uparrow 2`$ ([Hexagon](https://hexagonmath.org/2612.09830v1)).
- [pickands-explicit-bounds](https://github.com/AdrienPortier/pickands-explicit-bounds): certified non-asymptotic two-sided bounds on $`\mathcal{H}_\alpha`$ and computer-assisted disproof of $`\mathcal{H}_\alpha = 1/\Gamma(1/\alpha)`$ on $`[1.76, 2)`$ ([Hexagon](https://hexagonmath.org/2612.09837v1)).
- [pickands-small-alpha-asymptotics](https://github.com/AdrienPortier/pickands-small-alpha-asymptotics): exact rough-limit asymptotics and freezing transitions as $`\alpha \downarrow 0`$ ([Hexagon](https://hexagonmath.org/2612.09840v1)).

## Use of AI

This paper was written with extensive help from Claude Opus (Anthropic), an AI tool. It assisted with the proofs, the programs and the text. The author directed the work and is responsible for its content. The author has checked and understood some parts of the paper, but not all of them. The paper has not been peer reviewed, and corrections are welcome as issues in this repository.

## Citation

```bibtex
@misc{portier2026pickandsnonexistence,
  title  = {Nonexistence of Closed-Form Formulas for {P}ickands and {P}iterbarg Constants},
  author = {Portier, Adrien},
  year   = {2026},
  note   = {Preprint, Hexagon 2612.09844v1},
  doi    = {10.5281/zenodo.25869604},
  url    = {https://hexagonmath.org/2612.09844v1}
}
```

## License

The paper is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the code under the [Apache License 2.0](LICENSE).
