# Skin Depth Calculator

A comprehensive RF engineering guide and calculator reference for determining the skin depth ($\delta$), surface resistance ($R_s$), surface impedance ($Z_s$), and conductor attenuation in high-frequency transmission lines, microstrip tracks, and waveguide structures.

---

## 1. Overview & Physical Principles

At direct current (DC), current distribution is uniform across the entire cross-sectional area of a conductor. In alternating current (AC) regimes, changing electromagnetic fields induce eddy currents within the conductor body that oppose current flow in the center and reinforce it near the outer surface.

This phenomenon, known as the **skin effect**, forces high-frequency currents to flow in a thin outer layer. 

The **skin depth** ($\delta$), or standard penetration depth, is defined mathematically as the depth below the surface of the conductor where the current density ($J$) decays to $1/e$ ($\approx 36.8\%$) of its surface value ($J_0$):
$$J(y) = J_0 e^{-y / \delta} e^{-j y / \delta}$$

Where $y$ is the inward normal distance from the conductor surface. At a depth of $3\delta$, the current density drops to under $5\%$, and at $5\delta$, less than $1\%$ of the current flows.

---

## 2. Mathematical Formulas & Derivations

### Skin Depth ($\delta$)
Derived from Maxwell's equations for a good conductor ($\sigma \gg \omega \varepsilon$):

$$\delta = \sqrt{\frac{2}{\omega \mu \sigma}} = \frac{1}{\sqrt{\pi f \mu \sigma}} = \sqrt{\frac{\rho}{\pi f \mu}}$$

Where:
- $f$ = Operating frequency ($\text{Hz}$)
- $\omega = 2\pi f$ = Radian frequency ($\text{rad/s}$)
- $\sigma$ = Electrical conductivity ($\text{S/m}$)
- $\rho = \frac{1}{\sigma}$ = Electrical resistivity ($\Omega\cdot\text{m}$)
- $\mu = \mu_0 \mu_r$ = Magnetic permeability ($\text{H/m}$)
- $\mu_0 = 4\pi \times 10^{-7}\text{ H/m} \approx 1.25664 \times 10^{-6}\text{ H/m}$ (Permeability of free space)
- $\mu_r$ = Relative magnetic permeability of the conductor (dimensionless, $\mu_r \approx 1.0$ for non-ferromagnetic metals)

### Surface Resistance ($R_s$)
The surface resistance (sheet resistance for conductor thickness $t \gg \delta$) represents the real resistive component of high-frequency surface impedance:

$$R_s = \frac{1}{\sigma \delta} = \sqrt{\frac{\pi f \mu}{\sigma}} = \sqrt{\pi f \mu \rho} = \frac{\rho}{\delta} \quad [\Omega/\square]$$

### Surface Impedance ($Z_s$)
Because the induced phase shift in the conductor equals the exponential decay rate, the internal reactive impedance equals the resistive impedance:

$$Z_s = R_s + j X_s = R_s (1 + j) = \frac{1 + j}{\sigma \delta} \quad [\Omega/\square]$$

Internal inductive reactance per unit square:
$$X_s = R_s = \omega L_{\text{int}} \implies L_{\text{int}} = \frac{\mu \delta}{2} \quad [\text{H}/\square]$$

### Surface Roughness Correction (Hammerstad-Bekkadal Model)
Real PCB copper foil possesses microscopic RMS surface roughness ($R_q$ or $R_{\text{RMS}}$). When $\delta \le R_{\text{RMS}}$, the current must travel a longer path following the contours, increasing effective RF resistance:

$$R_{s,\text{rough}} = R_s \left[1 + \frac{2}{\pi} \arctan\left(1.4\left(\frac{R_{\text{RMS}}}{\delta}\right)^2\right)\right]$$

For very rough surfaces at millimeter-wave frequencies, RF resistance can increase by a factor of up to $2.0$ ($+100\%$).

---

## 3. Parameter Specifications

### Input Parameters

| Parameter | Symbol | Unit Options | Typical Values | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Frequency** | $f$ | $\text{Hz, kHz, MHz, GHz}$ | $10\text{ MHz} \dots 100\text{ GHz}$ | Operating frequency of the RF signal |
| **Conductivity** | $\sigma$ | $\text{S/m}$ or $\% \text{IACS}$ | $5.8 \times 10^7\text{ S/m}$ | Bulk electrical conductivity |
| *or* **Resistivity** | $\rho$ | $\Omega\cdot\text{m}$ or $\mu\Omega\cdot\text{cm}$ | $1.724 \times 10^{-8}\,\Omega\cdot\text{m}$ | Conductor bulk volume resistivity |
| **Rel. Permeability** | $\mu_r$ | dimensionless | $1.0$ (Copper, Gold, Al) | Relative magnetic permeability |
| **RMS Roughness** | $R_{\text{RMS}}$ | $\mu\text{m}$ or $\mu\text{in}$ | $0.2 \dots 3.0\,\mu\text{m}$ | Root-mean-square tooth surface profile |

### Output Parameters

| Parameter | Symbol | Unit | Description | Derivation / Formula |
| :--- | :--- | :--- | :--- | :--- |
| **Skin Depth** | $\delta$ | $\mu\text{m, nm, mil}$ | Depth where current decays to $1/e$ | $1/\sqrt{\pi f \mu \sigma}$ |
| **Surface Resistance** | $R_s$ | $\text{m}\Omega/\square$ | Sheet resistance per square | $1/(\sigma \delta)$ |
| **Surface Reactance** | $X_s$ | $\text{m}\Omega/\square$ | Internal inductive reactance per square | Equal to $R_s$ |
| **Surface Impedance** | $Z_s$ | $\Omega/\square$ | Complex surface impedance | $R_s + j R_s$ |
| **Roughness Factor** | $K_{\text{rough}}$ | dimensionless | Multiplier due to profile roughness | Hammerstad equation |

---

## 4. Material Properties & Skin Depth Reference Table

| Material | Conductivity $\sigma$ ($\text{S/m}$) | Resistivity $\rho$ ($\mu\Omega\cdot\text{cm}$) | $\mu_r$ | $\delta$ @ $10\text{ MHz}$ | $\delta$ @ $1\text{ GHz}$ | $\delta$ @ $10\text{ GHz}$ | $R_s$ @ $1\text{ GHz}$ ($\text{m}\Omega/\square$) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Silver (Ag)** | $6.30 \times 10^7$ | $1.59$ | $1.0$ | $20.0\,\mu\text{m}$ | $2.00\,\mu\text{m}$ | $0.63\,\mu\text{m}$ | $7.9\,\text{m}\Omega$ |
| **Copper (Cu)** | $5.80 \times 10^7$ | $1.72$ | $1.0$ | $20.9\,\mu\text{m}$ | $2.09\,\mu\text{m}$ | $0.66\,\mu\text{m}$ | $8.3\,\text{m}\Omega$ |
| **Gold (Au)** | $4.10 \times 10^7$ | $2.44$ | $1.0$ | $24.8\,\mu\text{m}$ | $2.48\,\mu\text{m}$ | $0.79\,\mu\text{m}$ | $9.8\,\text{m}\Omega$ |
| **Aluminum (Al)** | $3.50 \times 10^7$ | $2.82$ | $1.0$ | $26.9\,\mu\text{m}$ | $2.69\,\mu\text{m}$ | $0.85\,\mu\text{m}$ | $10.6\,\text{m}\Omega$ |
| **Brass (70/30)** | $1.57 \times 10^7$ | $6.37$ | $1.0$ | $40.2\,\mu\text{m}$ | $4.02\,\mu\text{m}$ | $1.27\,\mu\text{m}$ | $15.9\,\text{m}\Omega$ |
| **Nickel (Ni)** | $1.43 \times 10^7$ | $6.99$ | $100.0$ | $4.2\,\mu\text{m}$ | $0.42\,\mu\text{m}$ | $0.13\,\mu\text{m}$ | $166\,\text{m}\Omega$ |
| **Stainless Steel** | $1.39 \times 10^6$ | $72.0$ | $1.0$ | $135\,\mu\text{m}$ | $13.5\,\mu\text{m}$ | $4.27\,\mu\text{m}$ | $53.3\,\text{m}\Omega$ |

---

## 5. Application & Engineering Notes

### PCB Copper Foil Thickness vs. Skin Depth
Standard PCB copper foils are measured in ounces per square foot ($\text{oz/ft}^2$):
- $0.5\text{ oz} \approx 17.5\,\mu\text{m}$
- $1.0\text{ oz} \approx 35.0\,\mu\text{m}$
- $2.0\text{ oz} \approx 70.0\,\mu\text{m}$

At $1\text{ GHz}$, copper skin depth is $\delta \approx 2.09\,\mu\text{m}$. A $1\text{ oz}$ foil trace is almost $17$ skin depths thick. Increasing trace copper thickness beyond $2\delta \approx 4\,\mu\text{m}$ yields virtually **zero reduction** in RF conductor loss; only increasing trace width lowers RF resistance.

### ENIG vs. ENEPIG Surface Finishes
- **ENIG** (Electroless Nickel Immersion Gold) uses a nickel diffusion barrier ($\approx 3\text{--}6\,\mu\text{m}$) underneath a thin flash of gold ($0.05\,\mu\text{m}$).
- Because nickel is ferromagnetic ($\mu_r \approx 100\dots 600$) and has relatively low conductivity, its skin depth is minuscule ($\delta \approx 0.4\,\mu\text{m}$ at $1\text{ GHz}$). At frequencies above $1\text{ GHz}$, RF currents concentrate heavily in the lossy nickel layer, resulting in significantly higher transmission line insertion loss compared to bare copper or Silver immersion finishes.

### Silver Plating on Waveguides and Cavities
High-Q cavity filters (e.g., in cellular base station duplexers) and rigid microwave waveguides are frequently electroplated with high-purity silver. Plating thickness must equal at least $4\delta$ to $5\delta$ at the minimum operating frequency to ensure $>99\%$ of circulating RF wall currents travel within the silver rather than the base aluminum or brass.

---

## 6. Reference

- **everything RF Calculator**: [everythingrf.com/rf-calculators/skin-depth-calculator](https://www.everythingrf.com/rf-calculators/skin-depth-calculator)
