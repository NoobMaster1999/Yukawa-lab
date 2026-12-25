# Anthropic Bounds on the Electron Yukawa Coupling & Yukawa Lab

**Authors:** Soumen Basak and Deepseek *(Independent Research)*

This repository hosts the research paper **"Anthropic Bounds on the Electron Yukawa Coupling and the Geometry of the Viable Parameter Space"** alongside **Yukawa Lab**, a self-contained interactive 3D web application for exploring the 6D-to-3D projection of the Standard Model parameter space.

---

## Live Demo & Paper

* **Interactive Explorer:** [Launch Yukawa Lab](https://YOUR-USERNAME.github.io/YOUR-REPO-NAME/Yukawa-Lab.html) *(or `index.html` if renamed)*
* **Research Paper:** [Read the Full Paper (PDF/DOCX)](./Document.docx) *(update link if converted to PDF)*

> **Note:** Replace `YOUR-USERNAME` and `YOUR-REPO-NAME` with your actual GitHub username and repository name once GitHub Pages is enabled.

---

## Research Overview

We derive anthropic viability bounds on the electron Yukawa coupling $y_e$ and map the chemically viable region of the Standard Model parameter space in logarithmic coordinates $(\ln \alpha, \ln y_e, \ln(m_p/m_e))$ using established nuclear, atomic, and stellar physics.

### Key Findings

1. **Four Hard Anthropic Walls:**
   * **Wall 1 (Upper $y_e$ — pp-chain $Q$-value limit):** $y_e \lesssim 5.35 \times 10^{-6}$ (tighter than the free-proton electron-capture bound by a factor of $1.4$).
   * **Wall 2 (Lower $y_e$ — Radiation wall):** $y_e \gtrsim 2 \times 10^{-8}$ from starlight photon ionization (with an absolute CMB floor near $y_e \gtrsim 10^{-10}$).
   * **Wall 3 (Upper $\alpha$ — Nuclear stability limit):** $\alpha \lesssim 2\alpha_0$.
   * **Wall 4 (Lower $\alpha$ — Structure-formation limit):** $\alpha \gtrsim \alpha_0 / 5$.
   * **Proton-to-Electron Mass Ratio Bounds:** $137 \lesssim m_p/m_e \lesssim 3.8 \times 10^6$.

2. **Viable Region Geometry:**
   * The chemically viable box spans $x \in [-1.61, 0.69]$, $y \in [-5.67, 0.61]$, and $z \in [-2.60, 7.63]$, yielding a dimensionless log-volume of $V_{\text{viable}} \simeq 148$.
   * Under a scale-invariant Yukawa prior (flat in log space), the geometric center lies at:
     $$\alpha_\star \simeq 1/217, \quad y_{e\star} \simeq 2.3 \times 10^{-7}, \quad (m_p/m_e)_\star \simeq 2.3 \times 10^4$$

3. **Off-Center Observed Universe:**
   * Our universe $(0,0,0)$ is viable but displaced from the geometric center, sitting pressed against the upper $\alpha$ and $y_e$ walls while residing below center in $m_p/m_e$.

---

## Yukawa Lab — Interactive 3D Explorer

`Yukawa-Lab.html` is a zero-dependency, single-file HTML5 canvas application that visualizes synthetic draws from a 6-dimensional log-uniform parameter space:

* **6 Simulated Parameters:** $\ln(\alpha/\alpha_0)$, $\ln(y_e/y_{e0})$, $\ln(y_u/y_{u0})$, $\ln(y_t/y_{t0})$, $\ln(\mu/\mu_0)$, and $\ln(\Lambda_{\text{QCD}}/\Lambda_0)$.
* **Interactive 3D Viewport:** Drag to rotate, scroll to zoom, right-drag to pan, and click any sampled point to inspect its exact coordinates and classification.
* **Customizable Controls:**
  * Swap any 3 of the 6 parameters onto the $X$, $Y$, and $Z$ projection axes.
  * Adjust sample size ($500$ to $20,000$ points) and set a deterministic 32-bit random seed (Mulberry32 PRNG) for exact reproducibility.
  * Toggle **Slice hidden dimensions**, **Flux discretization** (rounding to nearest $0.5$), and an illustrative **Reference sphere**.
* **Classification Breakdown & Data Table:** Live breakdown across *Recognizable chemistry*, *Viable chemistry*, *Marginal*, and *Outside* classes, plus a filterable data table.
* **Export & Restore:** Download datasets as **CSV**, save high-resolution **PNG** figures, or export/restore full session snapshots via **JSON**.

---

## Repository Structure

```text
.
├── README.md          # Project documentation
├── Yukawa-Lab.html    # Interactive 3D parameter-space explorer (rename to index.html for root GitHub Pages)
└── Document.docx      # Research paper manuscript (convert to .pdf for direct browser viewing)
```

---

## Running Locally

No build tools or servers are required:

1. Clone or download this repository.
2. Open `Yukawa-Lab.html` directly in any modern web browser.

---

## Limitations & Disclaimer

As detailed in the paper and the in-app *Methods* tab, **Yukawa Lab** generates synthetic draws for illustrative and exploratory purposes. All anthropic walls are order-of-magnitude estimates, and this work does not claim a dynamical derivation of Yukawa couplings or a resolution to the flavor puzzle.

---

## Citation

If you reference this work or use the explorer, please cite:

```bibtex
@misc{basak_yukawa_bounds,
  author = {Basak, Soumen and Deepseek},
  title  = {Anthropic Bounds on the Electron Yukawa Coupling and the Geometry of the Viable Parameter Space},
  note   = {Independent Research}
}
```
