# Target Gain Factor Calculator

## Overview

The **Target Gain Factor** (denoted $G_\sigma$ or $g_t$) quantifies the scattering directivity or backscattering gain of a radar target relative to an idealized isotropic scatterer.

In electromagnetic scattering theory, an antenna's directive gain is defined by its effective collecting aperture:

$$G = \frac{4\pi \cdot A_e}{\lambda^2}$$

By treating a radar target as an equivalent receiving-and-reradiating aperture, the **Radar Cross Section** ($\text{RCS}$, $\sigma$) represents the equivalent projected area that intercepts incident power and re-radiates it isotropically. The ratio of the backscattered power density in the direction of the radar to that which would have been scattered by an isotropic reflector defines the **Target Gain Factor**:

$$G_\sigma = \frac{4\pi \cdot \sigma}{\lambda^2}$$

This formulation reveals a symmetric beauty in the radar range equation: the target acts as an active retrodirective "antenna" with gain $G_\sigma$.

---

## Mathematical Formulations

### 1. Primary Target Gain Formulation

$$G_\sigma = \frac{4\pi \cdot \sigma}{\lambda^2}$$

Where:
- $G_\sigma$ = Target gain factor (linear dimensionless power ratio)
- $\sigma$ = Radar Cross Section of the target ($\text{m}^2$)
- $\lambda$ = Free-space wavelength ($\text{m}$)
- $\pi \approx 3.14159265359$

### 2. Formulation in Terms of Frequency ($f$)

Substituting $\lambda = \frac{c}{f}$:

$$G_\sigma = \frac{4\pi \cdot \sigma \cdot f^2}{c^2}$$

Where:
- $f$ = Radar carrier frequency ($\text{Hz}$)
- $c$ = Speed of light in vacuum ($\approx 2.99792458 \times 10^8\text{ m/s}$)

### 3. Logarithmic (Decibel) Formulation

Expressed in decibels:

$$G_{\sigma\text{ (dB)}} = 10 \log_{10}(G_\sigma) = 10 \log_{10}\left(\frac{4\pi \cdot \sigma}{\lambda^2}\right)$$

Separating into RCS in decibels relative to one square meter ($\text{dBsm}$) and a wavelength-dependent factor:

$$G_{\sigma\text{ (dB)}} = \sigma_{\text{dBsm}} + 10 \log_{10}(4\pi) - 20 \log_{10}(\lambda)$$

$$G_{\sigma\text{ (dB)}} = \sigma_{\text{dBsm}} + 10.992 - 20 \log_{10}(\lambda)$$

Where:
- $\sigma_{\text{dBsm}} = 10 \log_{10}\left(\frac{\sigma}{1\text{ m}^2}\right)$

### 4. Symmetric Radar Range Equation Formulation

Using $G_\sigma$, the monostatic radar range equation can be re-expressed in terms of three antenna-like gains:

$$P_r = P_t \cdot G_t \cdot G_r \cdot G_\sigma \cdot \left(\frac{\lambda}{4\pi R}\right)^4$$

Where:
- $G_t$ = Transmit antenna gain
- $G_r$ = Receive antenna gain ($G_r = G_t$ for monostatic radar)
- $G_\sigma$ = Target gain factor
- $\left(\frac{\lambda}{4\pi R}\right)^2$ = One-way free-space path loss (Friis factor)

---

## Input Parameters

| Parameter | Symbol | Standard Unit | Alternative Units | Description | Typical Value Range |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Radar Cross Section (RCS)** | $\sigma$ | $\text{m}^2$ | $\text{dBsm}$, $\text{cm}^2$, $\text{ft}^2$ | Backscattering cross-sectional area of target | $0.0001\text{ to }10\,000\text{ m}^2$ |
| **Operating Frequency** | $f$ | $\text{GHz}$ | $\text{MHz}$, $\text{Hz}$ | Radar RF carrier frequency | $100\text{ MHz to }100\text{ GHz}$ |
| **Wavelength** *(alternative)* | $\lambda$ | $\text{m}$ | $\text{cm}$, $\text{mm}$ | Free-space carrier wavelength ($\lambda = c / f$) | $0.003\text{ to }3.0\text{ m}$ |

---

## Output Parameters

| Parameter | Symbol | Standard Unit | Alternative Units | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Target Gain Factor** | $G_\sigma$ | Linear ratio | - | Ratio of backscattered intensity to isotropic reradiation |
| **Target Gain Factor (dB)** | $G_{\sigma\text{ (dB)}}$ | $\text{dB}$ | - | Target gain expressed in decibels ($10 \log_{10} G_\sigma$) |
| **Wavelength** | $\lambda$ | $\text{m}$ | $\text{cm}$, $\text{mm}$ | Free-space wavelength for the specified frequency |
| **Target RCS (dBsm)** | $\sigma_{\text{dBsm}}$ | $\text{dBsm}$ | - | Target RCS expressed in decibel square meters |

---

## Example Calculation

### Scenario: Marine Target Tracked by X-Band Navigational Radar
- **Operating Frequency ($f$)**: $9.41\text{ GHz}$ ($9.41 \times 10^9\text{ Hz}$)
- **Target Radar Cross Section ($\sigma$)**: $10.0\text{ m}^2$ ($+10.0\text{ dBsm}$, e.g., small fishing vessel or buoy)

#### Step 1: Calculate Wavelength ($\lambda$)
$$\lambda = \frac{c}{f} = \frac{2.99792458 \times 10^8\text{ m/s}}{9.41 \times 10^9\text{ Hz}} \approx 0.031859\text{ m} \approx 3.186\text{ cm}$$

$$\lambda^2 = (0.031859\text{ m})^2 \approx 0.001015\text{ m}^2$$

#### Step 2: Compute Linear Target Gain Factor ($G_\sigma$)
$$G_\sigma = \frac{4\pi \cdot \sigma}{\lambda^2} = \frac{4 \times \pi \times 10.0\text{ m}^2}{0.001015\text{ m}^2} = \frac{125.6637}{0.001015} \approx 123\,807$$

#### Step 3: Convert to Decibels ($G_{\sigma\text{ (dB)}}$)
$$G_{\sigma\text{ (dB)}} = 10 \log_{10}(123\,807) \approx +50.93\text{ dB}$$

This indicates that due to directional backscattering at X-band, the target focuses backscattered energy towards the radar receiver with an intensity over $50\text{ dB}$ ($>120\,000\times$) stronger than an isotropic radiator re-radiating the same total power.

---

## Application & Engineering Notes

1. **Scattering Regimes & Frequency Dependence**:
   The behavior of $G_\sigma$ across frequencies depends fundamentally on the electrical size parameter $ka = \frac{2\pi a}{\lambda}$ (where $a$ is target characteristic dimension):
   - **Rayleigh Region ($ka \ll 1$, target much smaller than $\lambda$)**:
     In this regime, dipole polarization dominates. The RCS scales as $\sigma \propto f^4$ ($\sigma \propto \lambda^{-4}$). Therefore:
     $$G_\sigma = \frac{4\pi \sigma}{\lambda^2} \propto \frac{f^4}{f^{-2}} \propto f^6$$
     Target gain surges rapidly with the 6th power of frequency (e.g., rain clutter in weather radars).
   - **Resonance / Mie Region ($ka \approx 1$)**:
     Interference between direct specular reflections and creeping waves circumnavigating the target body produces cyclic peaks and nulls in $\sigma$ and $G_\sigma$.
   - **Optical Region ($ka \gg 1$, target much larger than $\lambda$)**:
     Geometric optics dominate. For smooth, doubly curved convex shapes (such as a metallic sphere of radius $a$), the physical RCS approaches its geometric optical limit $\sigma \approx \pi a^2$, independent of frequency:
     $$G_{\sigma\text{ (sphere)}} = \frac{4\pi (\pi a^2)}{\lambda^2} = \left(\frac{2\pi a}{\lambda}\right)^2 = (ka)^2$$
     Here, $G_\sigma$ increases proportionally to $f^2$.

2. **Canonical Calibration Targets**:
   - **Flat Plate (Area $A$)**: At normal incidence, a flat plate acts as a planar aperture:
     $$\sigma = \frac{4\pi A^2}{\lambda^2} \implies G_\sigma = \left(\frac{4\pi A}{\lambda^2}\right)^2 = G_{\text{antenna}}^2$$
     Backscattering gain is exceptionally high, but the angular beamwidth is extremely narrow ($\approx \lambda / D$).
   - **Trihedral Corner Reflector**: Corner reflectors use three mutually perpendicular flat plates to achieve retroreflection over wide incident aspect angles ($> 40^\circ$ beamwidth), with maximum RCS $\sigma_{\text{max}} = \frac{4\pi a^4}{3\lambda^2}$ (where $a$ is the edge length). They are the universal standard for radar calibration and testing target gain factors.

3. **Stealth and Radar Cross Section Reduction (RCSR)**:
   Stealth airframes manipulate $G_\sigma$ through:
   - **Faceted Shaping**: Angling flat surfaces away from the radar line-of-sight so that the high-gain scattering lobes ($G_\sigma$) are directed into empty space rather than returning to the monostatic radar.
   - **Radar Absorbing Materials (RAM)**: Converting incident electromagnetic wave energy into heat via magnetic and dielectric losses before re-radiation can occur, drastically suppressing both $\sigma$ and $G_\sigma$.

---

## References

- Everything RF Calculator: [Target Gain Factor Calculator](https://www.everythingrf.com/rf-calculators/target-gain-factor-calculator)
- Knott, E. F., Shaeffer, J. F., & Tuley, M. T. (2004). *Radar Cross Section* (2nd ed.). SciTech Publishing.
- Ruck, G. T., Barrick, D. E., Stuart, W. D., & Krichbaum, C. K. (1970). *Radar Cross Section Handbook*. Plenum Press.
- Skolnik, M. I. (2008). *Radar Handbook* (3rd ed., Chapter 11: Radar Cross Section). McGraw-Hill.
