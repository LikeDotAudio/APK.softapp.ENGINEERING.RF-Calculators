# Reflection Coefficient ($\Gamma$) Calculator

A comprehensive engineering reference for calculating complex voltage reflection coefficient ($\Gamma$), complex load impedance conversions, Voltage Standing Wave Ratio (VSWR), Return Loss ($RL$), and Smith Chart mapping.

---

## 1. Overview & Physical Principles

The **voltage reflection coefficient** ($\Gamma$, often denoted as $S_{11}$ or $\rho$) is a fundamental complex parameter in RF and microwave transmission line theory. It defines the ratio of the complex reflected voltage wave to the complex incident voltage wave at an impedance discontinuity between a transmission line of characteristic impedance $Z_0$ and a termination or load impedance $Z_L$.

Because load impedances are in general complex ($Z_L = R_L + j X_L$), the reflection coefficient is a complex quantity with both magnitude ($|\Gamma|$) and phase angle ($\theta$):
$$\Gamma = |\Gamma| e^{j \theta} = \Gamma_r + j \Gamma_i$$

- The **magnitude** ($|\Gamma| \in [0, 1]$ for passive loads) indicates the proportion of voltage wave reflected.
- The **phase** ($\theta \in [-180^\circ, +180^\circ]$) dictates the relative phase shift between incident and reflected waves at the reference plane.

---

## 2. Mathematical Formulas & Derivations

### Reflection Coefficient from Complex Impedance
Given a reference characteristic impedance $Z_0 = R_0 + j X_0$ (typically purely real, $Z_0 = 50\,\Omega$ or $75\,\Omega$) and load impedance $Z_L = R_L + j X_L$:

$$\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0} = \frac{(R_L - Z_0) + j X_L}{(R_L + Z_0) + j X_L}$$

#### Real and Imaginary Components:
$$\Gamma_r = \frac{R_L^2 - Z_0^2 + X_L^2}{(R_L + Z_0)^2 + X_L^2}$$

$$\Gamma_i = \frac{2 Z_0 X_L}{(R_L + Z_0)^2 + X_L^2}$$

#### Magnitude and Phase:
$$|\Gamma| = \sqrt{\Gamma_r^2 + \Gamma_i^2} = \sqrt{\frac{(R_L - Z_0)^2 + X_L^2}{(R_L + Z_0)^2 + X_L^2}}$$

$$\theta = \arg(\Gamma) = \operatorname{atan2}(\Gamma_i, \Gamma_r) = \operatorname{atan2}\left(2 Z_0 X_L, \, R_L^2 - Z_0^2 + X_L^2\right)$$

### Inverse Calculation: Impedance from Reflection Coefficient
$$Z_L = Z_0 \left(\frac{1 + \Gamma}{1 - \Gamma}\right) = Z_0 \left(\frac{1 + \Gamma_r + j\Gamma_i}{1 - \Gamma_r - j\Gamma_i}\right)$$

$$R_L = Z_0 \left(\frac{1 - |\Gamma|^2}{(1 - \Gamma_r)^2 + \Gamma_i^2}\right)$$

$$X_L = Z_0 \left(\frac{2 \Gamma_i}{(1 - \Gamma_r)^2 + \Gamma_i^2}\right)$$

### Normalized Impedance ($z_L$) & Smith Chart
$$z_L = \frac{Z_L}{Z_0} = r + j x = \frac{1 + \Gamma}{1 - \Gamma}$$

$$\Gamma = \frac{z_L - 1}{z_L + 1}$$

### Relations to Scalar RF Metrics
$$\text{VSWR} = \frac{1 + |\Gamma|}{1 - |\Gamma|}$$

$$RL\text{ (dB)} = -20 \log_{10}(|\Gamma|)$$

$$\text{Mismatch Loss (dB)} = -10 \log_{10}(1 - |\Gamma|^2)$$

---

## 3. Parameter Specifications

### Input Parameters

| Parameter | Symbol | Unit | Default | Description | Valid Range |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **System Impedance** | $Z_0$ | $\Omega$ | $50.0$ | Characteristic impedance of transmission line | $> 0$ |
| **Load Resistance** | $R_L$ | $\Omega$ | $75.0$ | Real part of load impedance | $\ge 0$ |
| **Load Reactance** | $X_L$ | $\Omega$ | $25.0$ | Reactive part of load impedance ($+j$ ind, $-j$ cap) | $(-\infty, +\infty)$ |
| *or* **Reflection Magnitude** | $|\Gamma|$ | dimensionless | $0.20$ | Scalar magnitude of reflection | $[0.0, 1.0]$ |
| *or* **Reflection Phase** | $\theta$ | degrees ($^\circ$) | $45.0$ | Phase angle of reflection | $[-180^\circ, +180^\circ]$ |

### Output Parameters

| Parameter | Symbol | Unit | Description | Derivation / Formula |
| :--- | :--- | :--- | :--- | :--- |
| **Complex Reflection Coeff.** | $\Gamma$ | complex | Complex reflection coefficient | $\Gamma_r + j \Gamma_i$ |
| **Magnitude** | $\|\Gamma\|$ | dimensionless | Fraction of voltage reflected | $\sqrt{\Gamma_r^2 + \Gamma_i^2}$ |
| **Phase Angle** | $\theta$ | degrees ($^\circ$) | Phase shift of reflected wave | $\operatorname{atan2}(\Gamma_i, \Gamma_r) \times \frac{180}{\pi}$ |
| **Return Loss** | $RL$ | $\text{dB}$ | Power reflected expressed in decibels | $-20 \log_{10}(\|\Gamma\|)$ |
| **VSWR** | $\text{VSWR}$ | dimensionless | Voltage Standing Wave Ratio | $(1 + \|\Gamma\|)/(1 - \|\Gamma\|)$ |
| **Mismatch Loss** | $ML$ | $\text{dB}$ | Dissipated transmission loss from reflection | $-10 \log_{10}(1 - \|\Gamma\|^2)$ |
| **Normalized Load** | $z_L$ | dimensionless | Load impedance normalized to $Z_0$ | $Z_L / Z_0$ |

---

## 4. Canonical Termination Cases

| Termination Type | $Z_L$ | Normalized $z_L$ | $\Gamma$ (Complex) | $|\Gamma|$ | Phase $\theta$ | VSWR | Return Loss |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Matched Load** | $Z_0$ | $1 + j0$ | $0 + j0$ | $0.000$ | Undefined / $0^\circ$ | $1.00:1$ | $\infty\text{ dB}$ |
| **Short Circuit** | $0\,\Omega$ | $0 + j0$ | $-1 + j0$ | $1.000$ | $180^\circ$ | $\infty:1$ | $0\text{ dB}$ |
| **Open Circuit** | $\infty\,\Omega$ | $\infty$ | $+1 + j0$ | $1.000$ | $0^\circ$ | $\infty:1$ | $0\text{ dB}$ |
| **Pure Inductive** | $+j Z_0$ | $0 + j1$ | $0 + j1$ | $1.000$ | $+90^\circ$ | $\infty:1$ | $0\text{ dB}$ |
| **Pure Capacitive** | $-j Z_0$ | $0 - j1$ | $0 - j1$ | $1.000$ | $-90^\circ$ | $\infty:1$ | $0\text{ dB}$ |
| **$2 \times Z_0$ Resistive** | $2 Z_0$ ($100\,\Omega$) | $2 + j0$ | $+1/3 + j0$ | $0.333$ | $0^\circ$ | $2.00:1$ | $9.54\text{ dB}$ |
| **$0.5 \times Z_0$ Resistive** | $0.5 Z_0$ ($25\,\Omega$) | $0.5 + j0$ | $-1/3 + j0$ | $0.333$ | $180^\circ$ | $2.00:1$ | $9.54\text{ dB}$ |

---

## 5. Application & Engineering Notes

### Vector Network Analyzer (VNA) Calibration
Vector Network Analyzers evaluate $\Gamma$ as the scattering parameter $S_{11}$. Measurement accuracy hinges on establishing the measurement reference plane:
- **SOLT (Short-Open-Load-Thru)** calibration standardizes the phase reference plane right at the connector interface.
- Phase errors arise from electrical length offsets between the calibration reference plane and the device under test (DUT). A phase shift $\Delta\theta = -2 \beta \ell = -4\pi \ell / \lambda_g$ rotates the reflection coefficient clockwise along a circle of constant $|\Gamma|$ on the Smith Chart.

### Smith Chart Direct Mapping
The conformal mapping $z \mapsto \Gamma = (z - 1)/(z + 1)$ maps:
- The entire right-half complex impedance plane ($\operatorname{Re}(z) \ge 0$) onto the unit disk in the complex $\Gamma$-plane ($|\Gamma| \le 1$).
- Active circuits (negative resistance, such as reflection amplifiers or Gunn diodes) map outside the unit circle ($|\Gamma| > 1$).

### Transmission Line Impedance Transformation
When moving a distance $\ell$ away from the load toward the generator on a lossless transmission line with wave number $\beta = 2\pi/\lambda$:
$$\Gamma(\ell) = \Gamma_L e^{-j 2\beta \ell}$$
$$Z_{\text{in}}(\ell) = Z_0 \frac{Z_L + j Z_0 \tan(\beta \ell)}{Z_0 + j Z_L \tan(\beta \ell)}$$

---

## 6. Reference

- **everything RF Calculator**: [everythingrf.com/rf-calculators/reflection-coefficient-calculator](https://www.everythingrf.com/rf-calculators/reflection-coefficient-calculator)
