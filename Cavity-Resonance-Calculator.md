# Cavity Resonance Calculator

## Overview

A microwave cavity resonator is a closed metallic volume that confines electromagnetic fields and stores electric and magnetic energy at specific discrete resonant frequencies. In contrast to low-frequency lumped-element $LC$ resonant circuits, cavity resonators operate with distributed electromagnetic fields that exhibit very low conductive and radiation losses, resulting in extremely high quality factors ($Q > 10{,}000$ to over $100{,}000$ for superconducting or silver-plated structures).

Resonant cavities are fundamental building blocks in microwave and RF engineering, used in narrowband bandpass filters, high-stability oscillators (such as klystrons, magnetrons, and dielectric resonator oscillators / DROs), electron particle accelerators, frequency meters (wavemeters), and precision material characterization systems. The two most widely used configurations are the **Rectangular Cavity Resonator** and the **Cylindrical (Circular) Cavity Resonator**.

---

## Theory and Governing Equations

A cavity resonator can be conceptualized as a section of waveguide short-circuited at both longitudinal ends by conducting walls. Standing waves form along all three spatial dimensions $(x, y, z)$ or $(r, \phi, z)$, satisfying boundary conditions where the tangential electric field $E_\tau$ vanishes along every interior wall.

```
       Rectangular Cavity                       Cylindrical Cavity
       
           ┌──────────────┐                            .--------.
          /│             /│                           /    a     \
        b/ │            / │                          |   +----->  |
        ┌──┴───────────┐  │ d (length)               |     r      |
        │  │           │  │                          |            |  d (length)
        │  └───────────┼──┘                           \          /
      y │ /            │ /                             '--------'
        │/             │/                             /          \
        └──────────────┘                             '------------'
               a                                            2a
```

---

### 1. Rectangular Cavity Resonator

Consider a closed rectangular metallic enclosure with inner dimensions:
- $a$ along the $x$-axis
- $b$ along the $y$-axis
- $d$ along the $z$-axis

The resonant frequencies for $\text{TE}_{mnp}$ and $\text{TM}_{mnp}$ modes are governed by:

$$f_{mnp} = \frac{c}{2 \pi \sqrt{\mu_r \epsilon_r}} k_{mnp} = \frac{c}{2 \sqrt{\mu_r \epsilon_r}} \sqrt{\left(\frac{m}{a}\right)^2 + \left(\frac{n}{b}\right)^2 + \left(\frac{p}{d}\right)^2}$$

where:
- $c \approx 2.99792 \times 10^8\text{ m/s}$ is the speed of light in vacuum.
- $\epsilon_r$ and $\mu_r$ are the relative permittivity and permeability of the dielectric medium filling the cavity.
- $m, n, p$ are integers indicating the number of half-wavelength standing wave variations along $x, y, z$.

#### Allowed Mode Indices
- For **$\text{TE}_{mnp}$ modes**: $m, n = 0, 1, 2, \dots$ (with at most one of $m$ or $n$ equal to zero) and $p = 1, 2, 3, \dots$ ($p \ne 0$).
- For **$\text{TM}_{mnp}$ modes**: $m, n = 1, 2, 3, \dots$ ($m \ne 0, n \ne 0$) and $p = 0, 1, 2, \dots$.

#### Dominant Mode ($\text{TE}_{101}$)
When the cavity dimensions satisfy $b < a \le d$ (standard convention):
- The fundamental (dominant) mode with the lowest resonant frequency is the **$\text{TE}_{101}$** mode:

$$f_{101} = \frac{c}{2 \sqrt{\mu_r \epsilon_r}} \sqrt{\left(\frac{1}{a}\right)^2 + \left(\frac{1}{d}\right)^2}$$

Notice that for the dominant $\text{TE}_{101}$ mode, the resonant frequency is independent of the narrow wall height $b$.

---

### 2. Cylindrical Cavity Resonator

A circular cylindrical cavity consists of a circular waveguide of radius $a$ (diameter $D = 2a$) closed by conducting end plates separated by length $d$ along the $z$-axis.

Resonant frequencies are determined by the roots of Bessel functions and their derivatives:

#### Transverse Electric ($\text{TE}_{nml}$) Modes
For $\text{TE}_{nml}$ modes ($E_z = 0$), the electric field boundary condition at $r = a$ requires $J'_n(k_c a) = 0$:

$$f_{nml}^{(\text{TE})} = \frac{c}{2 \pi \sqrt{\mu_r \epsilon_r}} \sqrt{\left(\frac{p'_{nm}}{a}\right)^2 + \left(\frac{l \pi}{d}\right)^2}$$

where $p'_{nm}$ is the $m$-th zero of the derivative Bessel function $J'_n(x)$, and $l = 1, 2, 3, \dots$ is the number of half-wavelength variations along $z$.

#### Transverse Magnetic ($\text{TM}_{nml}$) Modes
For $\text{TM}_{nml}$ modes ($H_z = 0$), the electric field boundary condition at $r = a$ requires $J_n(k_c a) = 0$:

$$f_{nml}^{(\text{TM})} = \frac{c}{2 \pi \sqrt{\mu_r \epsilon_r}} \sqrt{\left(\frac{p_{nm}}{a}\right)^2 + \left(\frac{l \pi}{d}\right)^2}$$

where $p_{nm}$ is the $m$-th zero of the Bessel function $J_n(x)$, and $l = 0, 1, 2, \dots$.

#### Key Cylindrical Resonator Modes
1. **$\text{TM}_{010}$ Mode (Dominant for $d < 2.03\,a$):**
   When $l = 0$, the resonant frequency is completely **independent of cavity length $d$**:
   $$f_{010} = \frac{p_{01} c}{2 \pi a \sqrt{\mu_r \epsilon_r}} = \frac{2.40483 \cdot c}{2 \pi a \sqrt{\mu_r \epsilon_r}} \approx \frac{0.38274 \cdot c}{a \sqrt{\mu_r \epsilon_r}}$$
2. **$\text{TE}_{111}$ Mode (Dominant for $d > 2.03\,a$):**
   $$f_{111}^{(\text{TE})} = \frac{c}{2 \pi \sqrt{\mu_r \epsilon_r}} \sqrt{\left(\frac{1.8412}{a}\right)^2 + \left(\frac{\pi}{d}\right)^2}$$
3. **$\text{TE}_{011}$ Circular Mode (Ultra-High $Q$):**
   $$f_{011}^{(\text{TE})} = \frac{c}{2 \pi \sqrt{\mu_r \epsilon_r}} \sqrt{\left(\frac{3.8317}{a}\right)^2 + \left(\frac{\pi}{d}\right)^2}$$
   Because wall currents are entirely azimuthal, end-wall gaps cause negligible leakage, enabling record-high $Q$ factors.

---

### 3. Bessel Function Roots Table

| Mode | Type | Bessel Root | Value | Dominant Geometry Regime |
| :--- | :--- | :--- | :--- | :--- |
| **$\text{TE}_{11}$** | TE | $p'_{11}$ | **1.8412** | Lowest TE root; forms $\text{TE}_{111}$ mode for $d > 2.03a$ |
| **$\text{TM}_{01}$** | TM | $p_{01}$ | **2.4048** | Lowest TM root; forms $\text{TM}_{010}$ mode for $d < 2.03a$ |
| **$\text{TE}_{21}$** | TE | $p'_{21}$ | **3.0542** | Intermediate higher-order mode |
| **$\text{TM}_{11}$** | TM | $p_{11}$ | **3.8317** | Degenerate root with $\text{TE}_{01}$ |
| **$\text{TE}_{01}$** | TE | $p'_{01}$ | **3.8317** | Forms ultra-high-$Q$ $\text{TE}_{011}$ mode |

---

### 4. Quality Factor ($Q$) Formulas

The total quality factor $Q$ measures energy storage relative to power dissipation per cycle:

$$Q = \omega \frac{W_{\text{stored}}}{P_{\text{loss}}} = 2 \pi f \frac{W_e + W_m}{P_c + P_d + P_{\text{ext}}}$$

#### A. Conductor Quality Factor ($Q_c$)
Conductor losses arise from surface currents inducing $I^2 R$ heating across the metallic walls:

$$R_s = \sqrt{\frac{\pi f \mu_0}{\sigma}} = \frac{1}{\sigma \delta_s}$$

where $R_s$ is the surface resistance ($\Omega/\Box$), $\sigma$ is the wall conductivity ($\text{S/m}$), and $\delta_s = \sqrt{\frac{1}{\pi f \mu \sigma}}$ is the skin depth.

- **Rectangular Cavity ($\text{TE}_{101}$ Mode):**
  $$Q_{c,\text{TE}_{101}} = \frac{(k_{101} a d)^3 b \eta}{2 \pi^2 R_s \left[ 2b(a^3 + d^3) + ad(a^2 + d^2) \right]}$$
  where $k_{101} = \pi \sqrt{(1/a)^2 + (1/d)^2}$ and $\eta = \sqrt{\mu/\epsilon} \approx 376.73\,\Omega/\sqrt{\epsilon_r}$.
  
  For a cubic cavity ($a = b = d$):
  $$Q_{c,\text{cube}} = \frac{\pi \eta}{3 \sqrt{2} R_s} \approx 0.7405 \frac{\eta}{R_s}$$

- **Cylindrical Cavity ($\text{TM}_{010}$ Mode):**
  $$Q_{c,\text{TM}_{010}} = \frac{\eta}{2 R_s} \frac{1}{1 + \frac{a}{d}} = \frac{a}{\delta_s \left(1 + \frac{a}{d}\right)}$$

- **Cylindrical Cavity ($\text{TE}_{011}$ High-$Q$ Mode):**
  $$Q_{c,\text{TE}_{011}} = \frac{\eta}{2 R_s} \frac{\left[ (p'_{01})^2 + (\pi a / d)^2 \right]^{3/2}}{(p'_{01})^2 + \frac{2a}{d} (\pi a / d)^2}$$
  Maximum $Q$ is achieved when $d = 2a$ (length equals diameter).

#### B. Dielectric Quality Factor ($Q_d$)
If the cavity contains a lossy dielectric material with loss tangent $\tan \delta$:

$$Q_d = \frac{1}{\tan \delta}$$

Note that $Q_d$ depends solely on the material loss tangent and is independent of cavity geometry.

#### C. Unloaded Quality Factor ($Q_0$)
Combining conductor and dielectric losses:

$$\frac{1}{Q_0} = \frac{1}{Q_c} + \frac{1}{Q_d} \implies Q_0 = \frac{Q_c Q_d}{Q_c + Q_d}$$

For an air-filled cavity ($\tan \delta = 0$), $Q_d \to \infty$ and $Q_0 \approx Q_c$.

#### D. Loaded Quality Factor ($Q_L$) and Bandwidth
When coupled to external generator and load networks with coupling coefficient $\beta_{\text{cpl}} = Q_0 / Q_{\text{ext}}$:

$$\frac{1}{Q_L} = \frac{1}{Q_0} + \frac{1}{Q_{\text{ext}}} = \frac{1 + \beta_{\text{cpl}}}{Q_0}$$

At **critical coupling** ($\beta_{\text{cpl}} = 1$): $Q_L = \frac{Q_0}{2}$.

The loaded 3-dB bandwidth ($\Delta f$) is:

$$\Delta f = \frac{f_r}{Q_L}$$

---

## Input Parameters

| Parameter | Symbol | Units | Default / Typical | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Cavity Geometry** | Type | — | Rectangular / Cylindrical | Structural shape of the resonant volume. |
| **Width / Diameter** | $a$ or $D$ | $\text{mm}$, $\text{cm}$, $\text{in}$ | $30.0\text{ mm}$ | Rectangular broad dimension $a$, or cylinder diameter $D = 2a$. |
| **Height** | $b$ | $\text{mm}$, $\text{cm}$, $\text{in}$ | $15.0\text{ mm}$ | Rectangular narrow dimension $b$ (omitted for cylindrical). |
| **Length (Depth)** | $d$ | $\text{mm}$, $\text{cm}$, $\text{in}$ | $40.0\text{ mm}$ | Cavity longitudinal dimension along $z$-axis. |
| **Mode Indices** | $(m, n, p)$ or $(n, m, l)$ | integers | $(1, 0, 1)$ or $(0, 1, 0)$ | Standing wave variation numbers along orthogonal coordinates. |
| **Relative Permittivity** | $\epsilon_r$ | dimensionless | $1.000$ | Dielectric constant of filling medium ($1.0$ for air/vacuum). |
| **Relative Permeability** | $\mu_r$ | dimensionless | $1.000$ | Magnetic permeability of filling medium. |
| **Dielectric Loss Tangent** | $\tan \delta$ | dimensionless | $0.0000$ | Loss factor of dielectric medium ($\approx 0.0002$ for PTFE). |
| **Wall Conductivity** | $\sigma$ | $\text{S/m}$ | $5.8 \times 10^7$ | Electrical conductivity of walls (e.g. Copper $5.8 \times 10^7$, Silver $6.1 \times 10^7$). |
| **Coupling Coefficient** | $\beta_{\text{cpl}}$ | dimensionless | $1.00$ | External port coupling ($1.0$ = critical coupling, $<1$ = undercoupled, $>1$ = overcoupled). |

---

## Output Parameters

| Parameter | Symbol | Units | Description |
| :--- | :--- | :--- | :--- |
| **Resonant Frequency** | $f_{r}$ | $\text{GHz}$, $\text{MHz}$ | Eigenmode resonant frequency of the selected cavity mode. |
| **Resonant Wavelength** | $\lambda_r$ | $\text{mm}$ | Unbounded wavelength at resonance ($\lambda_r = c / f_r$). |
| **Skin Depth** | $\delta_s$ | $\mu\text{m}$ | Conductor skin depth in wall metal at resonant frequency. |
| **Surface Resistance** | $R_s$ | $\text{m}\Omega/\Box$ | Wall conductor RF surface resistance at resonant frequency. |
| **Conductor Quality Factor** | $Q_c$ | dimensionless | Quality factor limited purely by metallic wall ohmic dissipation. |
| **Dielectric Quality Factor** | $Q_d$ | dimensionless | Quality factor limited purely by dielectric loss ($1 / \tan \delta$). |
| **Unloaded Quality Factor** | $Q_0$ | dimensionless | Intrinsic cavity resonator quality factor ($Q_c \parallel Q_d$). |
| **Loaded Quality Factor** | $Q_L$ | dimensionless | Operating quality factor including external circuit loading. |
| **Loaded Bandwidth** | $\Delta f$ | $\text{MHz}$, $\text{kHz}$ | 3-dB half-power transmission/reflection bandwidth ($\Delta f = f_r / Q_L$). |

---

## Application and Engineering Notes

### 1. Cavity Resonator Filters
- Multiple cavity resonators can be coupled via small irises, apertures, or probe loops to construct high-selectivity bandpass microwave filters (Chebyshev, elliptic, or quasi-elliptic responses).
- High unloaded $Q_0$ (typically $5{,}000 - 25{,}000$) provides extremely low insertion loss in the passband and steep skirts for radar, satellite, and base-station diplexers.

### 2. Frequency Pulling and Tuning
- Cavities are commonly tuned mechanically by inserting a conducting metallic or dielectric tuning screw/plunger into the cavity volume:
  - Inserting a metal rod into a region of **high electric field** (capacitive loading) **decreases** the resonant frequency:
    $$\frac{\Delta f}{f_0} \approx -\frac{\int_{\Delta V} (\epsilon |E|^2 - \mu |H|^2) dV}{2 \int_V (\epsilon |E|^2 + \mu |H|^2) dV}$$
  - Inserting a metal rod into a region of **high magnetic field** (inductive loading) **increases** the resonant frequency.

### 3. Temperature Compensation
- As temperature changes, thermal expansion alters cavity dimensions ($\Delta L / L = \alpha_T \Delta T$), shifting $f_r$ downwards.
- For high-stability applications, cavities are fabricated from low-thermal-expansion alloys like **Invar** ($\alpha_T \approx 1.2 \times 10^{-6}\text{ /K}$) or incorporate bimetallic tuning mechanisms that push a plunger deeper as temperature rises to counteract dimensional expansion.

### 4. Spurious Mode Control and Mode Degeneracy
- Because higher-order modes populate closely at frequencies above the dominant resonance, cavity aspect ratios must be selected carefully using **mode charts** (plotting $(f D)^2$ versus $(D/d)^2$) to keep spurious resonances far from the operating passband.
- Mode-suppressing grooves, resistive pins, or selective coupling orientations are applied to damp unwanted degenerate modes.

---

## Worked Example

**Problem:**
Calculate the resonant frequency and conductor quality factor $Q_c$ of an air-filled rectangular cavity with dimensions:
- Width $a = 50.0\text{ mm} = 0.050\text{ m}$
- Height $b = 25.0\text{ mm} = 0.025\text{ m}$
- Length $d = 60.0\text{ mm} = 0.060\text{ m}$
- Wall material: Copper ($\sigma = 5.8 \times 10^7\text{ S/m}$)
- Mode: Dominant $\text{TE}_{101}$

**Step 1: Calculate Resonant Frequency ($f_{101}$):**
$$f_{101} = \frac{c}{2} \sqrt{\left(\frac{1}{a}\right)^2 + \left(\frac{1}{d}\right)^2}$$

$$\left(\frac{1}{a}\right)^2 = \left(\frac{1}{0.050}\right)^2 = 20^2 = 400\text{ m}^{-2}$$
$$\left(\frac{1}{d}\right)^2 = \left(\frac{1}{0.060}\right)^2 = 16.667^2 = 277.78\text{ m}^{-2}$$
$$\sqrt{400 + 277.78} = \sqrt{677.78} = 26.034\text{ m}^{-1}$$

$$f_{101} = \frac{2.99792 \times 10^8}{2} \times 26.034 = 3.9025 \times 10^9\text{ Hz} \approx 3.903\text{ GHz}$$

**Step 2: Calculate Surface Resistance ($R_s$):**
$$R_s = \sqrt{\frac{\pi f \mu_0}{\sigma}} = \sqrt{\frac{\pi \times (3.9025 \times 10^9) \times (4\pi \times 10^{-7})}{5.8 \times 10^7}} = \sqrt{\frac{15408.8}{5.8 \times 10^7}} = \sqrt{2.6567 \times 10^{-4}} \approx 0.01630\,\Omega = 16.30\text{ m}\Omega$$

**Step 3: Calculate $Q_c$ for $\text{TE}_{101}$:**
$$k_{101} = \frac{2\pi f}{c} = 26.034 \times \pi \approx 81.79\text{ rad/m}$$
$$k_{101} a d = 81.79 \times 0.050 \times 0.060 = 0.24537$$
$$(k_{101} a d)^3 = 0.01477$$

Numerator:
$$\text{Num} = (0.01477) \times (0.025) \times 376.73 = 0.1391$$

Denominator:
$$\text{Den} = 2 \pi^2 R_s \left[ 2b(a^3 + d^3) + ad(a^2 + d^2) \right]$$
$$a^3 + d^3 = 0.05^3 + 0.06^3 = 1.25 \times 10^{-4} + 2.16 \times 10^{-4} = 3.41 \times 10^{-4}\text{ m}^3$$
$$2b(a^3 + d^3) = 2 \times 0.025 \times 3.41 \times 10^{-4} = 1.705 \times 10^{-5}\text{ m}^4$$

$$a^2 + d^2 = 0.05^2 + 0.06^2 = 0.0025 + 0.0036 = 0.0061\text{ m}^2$$
$$ad(a^2 + d^2) = (0.05 \times 0.06) \times 0.0061 = 0.003 \times 0.0061 = 1.83 \times 10^{-5}\text{ m}^4$$

Bracket sum:
$$1.705 \times 10^{-5} + 1.83 \times 10^{-5} = 3.535 \times 10^{-5}\text{ m}^4$$

$$\text{Den} = 2 \times \pi^2 \times 0.01630 \times 3.535 \times 10^{-5} = 1.1373 \times 10^{-5}$$

$$Q_c = \frac{0.1391}{1.1373 \times 10^{-5}} \approx 12{,}230$$

Unloaded quality factor is approximately **$12{,}230$**, confirming the exceptionally low losses achieved in metallic cavity resonators.

---

## Reference

- [everything RF Cavity Resonance Calculator](https://www.everythingrf.com/rf-calculators/cavity-resonance-calculator)
- Pozar, D. M., *Microwave Engineering*, 4th Edition, John Wiley & Sons, Section 6.1: "Microwave Resonators - Rectangular Waveguide Cavity" & Section 6.2: "Circular Waveguide Cavity".
- Collin, R. E., *Foundations for Microwave Engineering*, 2nd Edition, IEEE Press.
