# Parabolic Antenna Gain Calculator

## Overview

The **Parabolic Antenna Gain Calculator** determines the power gain, effective aperture area, half-power beamwidth ($\text{HPBW}$), and first-null beamwidth ($\text{FNBW}$) of a parabolic reflector (dish) antenna. Parabolic antennas are the standard choice for high-gain, narrow-beamwidth wireless applications across the microwave, millimeter-wave, and satellite communication spectrums (C, X, Ku, Ka, and V bands), as well as radar systems and radio astronomy.

The geometric shape of a paraboloid has the unique property that all electromagnetic rays originating from a feed antenna located at its focal point reflect off the curved metallic surface and emerge parallel to the axis of symmetry, creating a collimated plane wave with very high directivity.

---

## Formulas and Mathematical Derivations

```
                                  Parabolic Reflector Dish (Diameter D)
                                       .-'''''-.
                                     .'         `.
                                    /     .---.   \
                                   |     /  F  \   | <--- Parallel Reflected Plane Wave
                                   |    ( Feed  )  |      (Boresight Axis)
                                   |     \  *  /   |
                                    \     `---'   /
                                     `.         .'
                                       `-.....-'
                                   |<----- D ----->|
```

### 1. Free-Space Wavelength and Physical Aperture

- **Free-Space Wavelength ($\lambda$):**
  $$\lambda = \frac{c}{f}$$

- **Physical Aperture Area ($A$):**
  For a circular aperture with diameter $D$:
  $$A = \frac{\pi D^2}{4}$$

---

### 2. Parabolic Gain Equations

The gain of any aperture antenna is fundamentally related to its effective aperture area $A_{eff}$:

$$G = \frac{4\pi}{\lambda^2} A_{eff} = \frac{4\pi}{\lambda^2} (\eta \cdot A)$$

Substituting the circular aperture area $A = \frac{\pi D^2}{4}$:

$$G_{linear} = \eta \left( \frac{\pi D}{\lambda} \right)^2$$

Where:
- $D$: Physical diameter of the parabolic reflector ($\text{m}$)
- $\lambda$: Free-space wavelength ($\text{m}$)
- $\eta$: Total aperture illumination efficiency ($0 < \eta < 1$, typically $0.55 - 0.70$)

In logarithmic units ($\text{dBi}$):

$$G_{(\text{dBi})} = 10 \log_{10}\left[ \eta \left( \frac{\pi D}{\lambda} \right)^2 \right]$$

$$G_{(\text{dBi})} = 20 \log_{10}(D) + 20 \log_{10}(f) + 10 \log_{10}(\eta) + 20.4 \quad [D\text{ in m, } f\text{ in GHz}]$$

---

### 3. Half-Power Beamwidth (HPBW / $\theta_{3\text{dB}}$)

The $-3\text{ dB}$ beamwidth depends on the aperture diameter, wavelength, and the feed illumination taper across the dish edge:

$$\theta_{3\text{dB}} \approx k_\theta \frac{\lambda}{D} \quad [\text{degrees}]$$

Where $k_\theta$ is the beamwidth factor:
- Uniform illumination: $k_\theta \approx 58.4^\circ$
- Typical $-10\text{ dB}$ to $-12\text{ dB}$ edge taper: $k_\theta \approx 70^\circ$ (standard industry rule of thumb)
- Strong taper (low sidelobes): $k_\theta \approx 75^\circ - 80^\circ$

---

### 4. First Null Beamwidth (FNBW)

The angular separation between the first radiation nulls on either side of the main beam:

$$\theta_{\text{null}} \approx 2 \times \theta_{3\text{dB}} \approx 140^\circ \frac{\lambda}{D} \quad [\text{degrees}]$$

---

### 5. Ruze Surface Tolerance Equation

Reflector surface imperfections and manufacturing tolerances degrade aperture efficiency, especially at millimeter wavelengths:

$$\eta_{surface} = \exp\left[ -\left(\frac{4\pi \sigma}{\lambda}\right)^2 \right]$$

Where:
- $\sigma$: Root-mean-square (RMS) surface roughness deviation from a true paraboloid ($\text{mm}$ or $\text{m}$)

---

## Input Parameters

| Parameter | Symbol | Units | Description | Typical Value Range |
| :--- | :--- | :--- | :--- | :--- |
| **Dish Diameter** | $D$ | Meters ($\text{m}$) / Feet ($\text{ft}$) | Circular reflector rim-to-rim aperture diameter | $0.3\text{ m} - 32\text{ m}$ ($1\text{ ft} - 105\text{ ft}$) |
| **Operating Frequency** | $f$ | Gigahertz ($\text{GHz}$), Megahertz ($\text{MHz}$) | Radio carrier frequency | $1\text{ GHz} - 100\text{ GHz}$ |
| **Aperture Efficiency** | $\eta$ | Dimensionless / Percentage ($\%$) | Total net illumination and spillover efficiency | $0.50 - 0.75$ ($50\% - 75\%$, default $0.55 - 0.60$) |

---

## Output Parameters

| Parameter | Symbol | Units | Description |
| :--- | :--- | :--- | :--- |
| **Antenna Gain** | $G$ | $\text{dBi}$ | Peak boresight power gain relative to isotropic radiator |
| **Linear Gain** | $G_{linear}$ | Dimensionless (Ratio) | Power multiplication factor of the reflector |
| **Effective Aperture** | $A_{eff}$ | Square Meters ($\text{m}^2$) | Capture area available for receiving power |
| **Half-Power Beamwidth** | $\theta_{3\text{dB}}$ | Degrees ($^\circ$) | Full angular width of the main beam at $-3\text{ dB}$ points |
| **First Null Beamwidth** | $\theta_{\text{null}}$ | Degrees ($^\circ$) | Angular span between first nulls flanking the main lobe |

---

## Worked Calculation Example

### Scenario:
A Ku-band satellite Earth station uses a $1.8\text{ m}$ parabolic dish antenna operating at a downlink frequency of $12.0\text{ GHz}$ with an aperture efficiency of $\eta = 60\%$ ($0.60$):
- Diameter: $D = 1.8\text{ m}$
- Frequency: $f = 12.0\text{ GHz}$
- Efficiency: $\eta = 0.60$

### Step-by-Step Calculation:
1. **Wavelength ($\lambda$):**
   $$\lambda = \frac{2.99792 \times 10^8\text{ m/s}}{12.0 \times 10^9\text{ Hz}} = 0.02498\text{ m} \approx 0.0250\text{ m} = 25.0\text{ mm}$$

2. **Physical Aperture Area ($A$):**
   $$A = \frac{\pi (1.8)^2}{4} = \frac{\pi \times 3.24}{4} \approx 2.5447\text{ m}^2$$

3. **Effective Aperture Area ($A_{eff}$):**
   $$A_{eff} = 0.60 \times 2.5447\text{ m}^2 \approx 1.5268\text{ m}^2$$

4. **Linear Gain ($G_{linear}$):**
   $$\frac{\pi D}{\lambda} = \frac{\pi \times 1.8}{0.02498} \approx \frac{5.6549}{0.02498} \approx 226.37$$
   $$G_{linear} = 0.60 \times (226.37)^2 = 0.60 \times 51246 \approx 30748$$

5. **Gain in dBi:**
   $$G_{(\text{dBi})} = 10 \log_{10}(30748) \approx 44.88\text{ dBi}$$

6. **Beamwidths:**
   $$\theta_{3\text{dB}} \approx 70^\circ \times \left(\frac{0.0250}{1.8}\right) \approx 70^\circ \times 0.01389 \approx 0.972^\circ$$
   $$\theta_{\text{null}} \approx 140^\circ \times 0.01389 \approx 1.945^\circ$$

---

## Application Notes & RF Engineering Guidelines

> [!NOTE]
> **Sub-Components of Aperture Efficiency ($\eta$):**
> Total efficiency $\eta$ is the product of multiple RF mechanisms:
> $$\eta = \eta_{illumination} \times \eta_{spillover} \times \eta_{blockage} \times \eta_{surface} \times \eta_{polarization}$$
> - **Illumination Efficiency ($\eta_{ill}$):** How uniformly the feed horn illuminates the dish surface (typically $0.80 - 0.90$).
> - **Spillover Efficiency ($\eta_{spill}$):** Fraction of feed energy intercepted by the dish rather than radiating into space past the rim (typically $0.80 - 0.90$).
> - **Blockage Efficiency ($\eta_{block}$):** Shadowing loss caused by the subreflector, feed horn, and support struts (typically $0.90 - 0.95$).

> [!TIP]
> **Reflector Geometries:**
> - **Prime Focus:** Simple feed horn mounted at the focal point. Struts and horn cause central aperture blockage.
> - **Cassegrain:** Dual-reflector system using a hyperboloid subreflector. Shorter waveguide runs to feed electronics behind dish.
> - **Offset Fed (Clear Aperture):** Feed is placed outside the main beam path, eliminating aperture blockage entirely. Greatly reduces sidelobes and improves efficiency to $> 70\%$.

> [!WARNING]
> **Pointing Accuracy & Wind Deflection:**
> Dishes with gains $> 40\text{ dBi}$ have beamwidths under $1^\circ$ (as shown in the worked example). A pointing error of just $0.3^\circ$ causes a $-1.5\text{ dB}$ link drop; a $0.5^\circ$ error drops signal by $-3\text{ dB}$. Antenna mounts must be structurally rigid to resist wind deflection.

---

## Reference

- [everything RF Parabolic Antenna Gain Calculator](https://www.everythingrf.com/rf-calculators/parabolic-antenna-gain-calculator)
