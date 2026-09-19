# Antenna Near-Field Distance Calculator

## Overview

The **Antenna Near-Field Distance Calculator** determines the physical boundary transitions that define the three classical electromagnetic (EM) radiation regions surrounding an antenna:
1. **Reactive Near-Field Region**
2. **Radiating Near-Field (Fresnel) Region**
3. **Radiating Far-Field (Fraunhofer) Region**

Understanding these boundaries is essential for antenna pattern measurements, anechoic chamber design, electromagnetic compatibility (EMC/EMI) compliance, and evaluating radiofrequency radiation hazard (RADHAZ) safety zones.

---

## Electromagnetic Field Regions

```
    +-------------------------------------------------------------------------+
    |                     Electromagnetic Field Regions                       |
    +-------------------------------------------------------------------------+
    | Antenna |  Reactive Near-Field  |  Radiating Near-Field   |   Far-Field   |
    | Aperture|        Region         |    (Fresnel) Region     |  (Fraunhofer) |
    |   (D)   |  (Inductive/Capacitive|  (Diffraction / Varying |  (Plane Waves |
    |         |        Energy)        |        Pattern)         |   Z_0 = 377Ω) |
    +---------+-----------------------+-------------------------+---------------+
    0         |<--------- R_1 ------->|<--------- R_ff -------->| ----> ∞
              |    0.62 * √(D³/λ)     |         2D²/λ           |
```

### 1. Fundamental Relations

The free-space wavelength $\lambda$ is given by:

$$\lambda = \frac{c}{f}$$

Where:
- $c \approx 2.99792458 \times 10^8\text{ m/s}$ (speed of light in vacuum)
- $f$: Operating frequency (Hz)
- $D$: Maximum overall physical dimension of the antenna aperture (m)

---

### 2. Reactive Near-Field Boundary ($R_1$)

The reactive near-field is the region immediately surrounding the antenna structure where non-propagating reactive (stored) energy dominates over radiated energy. The electric and magnetic fields are out of phase by $90^\circ$, exhibiting high wave impedance ($E/H$) variations.

- **For Electrically Large Antennas ($D > \lambda$):**
  $$R_1 = 0.62 \sqrt{\frac{D^3}{\lambda}}$$

- **For Electrically Small Antennas ($D \ll \lambda$, e.g., short dipoles, small loops):**
  $$R_1 = \frac{\lambda}{2\pi} \approx 0.159 \lambda$$

---

### 3. Radiating Near-Field (Fresnel) Region

This intermediate region exists between $R_1$ and the far-field boundary $R_{ff}$ ($R_1 < R < R_{ff}$). Here, radiating fields dominate over reactive fields, but the angular distribution of radiation is strongly distance-dependent. The wavefronts are spherical or cylindrical, and destructive/constructive interference across the aperture produces ripples in the radiation pattern without well-defined nulls.

---

### 4. Far-Field (Fraunhofer) Boundary ($R_{ff}$ or $R_2$)

The far-field region is where the radiation pattern becomes independent of distance and wavefronts can be treated locally as transverse electromagnetic (TEM) planar waves with a characteristic free-space wave impedance:

$$\eta_0 = \sqrt{\frac{\mu_0}{\varepsilon_0}} \approx 376.73\,\Omega \approx 120\pi\,\Omega$$

For an antenna of maximum linear dimension $D$, the boundary $R_{ff}$ is defined based on a maximum path-length difference of $\lambda/16$ across the aperture, corresponding to a maximum allowable phase error of $\Delta \phi = \frac{2\pi}{\lambda} \cdot \frac{\lambda}{16} = \frac{\pi}{8}\text{ rad} = 22.5^\circ$:

$$R_{ff} = \frac{2 D^2}{\lambda}$$

To strictly reside in the Fraunhofer far-field region, all three conditions must be satisfied:
1. $R \ge \frac{2 D^2}{\lambda}$
2. $R \gg D$
3. $R \gg \lambda$

---

## Input Parameters

| Parameter | Symbol | Units | Description | Typical Value Range |
| :--- | :--- | :--- | :--- | :--- |
| **Antenna Largest Dimension** | $D$ | Meters ($\text{m}$), Millimeters ($\text{mm}$), Inches | Maximum physical aperture diameter or tip-to-tip length | $0.01\text{ m} - 30\text{ m}$ |
| **Operating Frequency** | $f$ | Megahertz ($\text{MHz}$), Gigahertz ($\text{GHz}$) | Radio transmission frequency | $1\text{ MHz} - 100\text{ GHz}$ |

---

## Output Parameters

| Parameter | Symbol | Units | Description |
| :--- | :--- | :--- | :--- |
| **Wavelength** | $\lambda$ | Meters ($\text{m}$), Millimeters ($\text{mm}$) | Free-space wavelength ($\lambda = c/f$) |
| **Reactive Near-Field Boundary** | $R_1$ | Meters ($\text{m}$), Centimeters ($\text{cm}$) | Outer limit of non-propagating reactive storage fields |
| **Far-Field Boundary (Fraunhofer)** | $R_{ff}$ | Meters ($\text{m}$), Kilometers ($\text{km}$) | Minimum distance required for valid far-field pattern measurement |

---

## Worked Calculation Example

### Scenario:
A parabolic dish antenna with a diameter of $D = 1.2\text{ m}$ operates at an X-band satellite uplink frequency of $f = 10.0\text{ GHz}$.

### Step-by-Step Calculation:
1. **Free-Space Wavelength ($\lambda$):**
   $$\lambda = \frac{2.99792 \times 10^8\text{ m/s}}{10.0 \times 10^9\text{ Hz}} = 0.02998\text{ m} \approx 0.030\text{ m} = 30.0\text{ mm}$$

2. **Electrical Size Check:**
   $$\frac{D}{\lambda} = \frac{1.2}{0.030} = 40 \gg 1 \implies \text{Electrically large aperture}$$

3. **Reactive Near-Field Boundary ($R_1$):**
   $$R_1 = 0.62 \sqrt{\frac{D^3}{\lambda}} = 0.62 \sqrt{\frac{(1.2)^3}{0.030}} = 0.62 \sqrt{\frac{1.728}{0.030}} = 0.62 \sqrt{57.6} \approx 0.62 \times 7.589 \approx 4.71\text{ m}$$

4. **Far-Field Boundary ($R_{ff}$):**
   $$R_{ff} = \frac{2 D^2}{\lambda} = \frac{2 \times (1.2)^2}{0.030} = \frac{2 \times 1.44}{0.030} = \frac{2.88}{0.030} = 96.0\text{ m}$$

*Conclusion:* Valid far-field measurements of this antenna require a test range of at least $96.0\text{ meters}$.

---

## Application Notes & RF Engineering Guidelines

> [!NOTE]
> **Anechoic Chamber Measurement Implications:**
> Measuring the radiation pattern of an electrically large antenna in a direct far-field chamber requires huge chamber dimensions. For example, a $2\text{ m}$ reflector at $30\text{ GHz}$ ($\lambda = 10\text{ mm}$) requires $R_{ff} = 2(2)^2 / 0.01 = 800\text{ meters}$. When indoor range size is constrained:
> - **Near-Field Scanning (Planar, Cylindrical, Spherical):** Measure amplitude and phase in the near-field region and use 2D Fast Fourier Transform (FFT) Near-Field-to-Far-Field (NF-FF) modal expansions.
> - **Compact Antenna Test Range (CATR):** Uses a precision parabolic collimating reflector to generate a quiet zone with planar wavefronts in a short chamber distance.

> [!WARNING]
> **RF Human Exposure & Radiation Hazard (RADHAZ):**
> Safety standards (FCC OET Bulletin 65, ICNIRP, IEEE C95.1) mandate power density evaluations. In the far-field, power density obeys the inverse-square law:
> $$S = \frac{\text{EIRP}}{4\pi R^2}$$
> In the near-field, this formula **severely underestimates or overestimates local field intensity**. Power density does not decay as $1/R^2$; energy is concentrated in a collimated cylinder with maximum power density:
> $$S_{nf, max} \approx \frac{4 P_t}{\pi D^2}$$
> where $P_t$ is transmitter power delivered to the antenna.

> [!TIP]
> **Wave Impedance in EMC/EMI Shielding:**
> In the reactive near field:
> - Electric dipoles generate high-impedance fields ($E \gg H$), where capacitive shielding and reflection losses dominate.
> - Magnetic loop antennas generate low-impedance fields ($H \gg E$), where magnetic shielding (eddy current absorption and permeability) is required.

---

## Reference

- [everything RF Antenna Near-Field Distance Calculator](https://www.everythingrf.com/rf-calculators/antenna-near-field-distance-calculator)
