# Conical Horn Antenna Gain Calculator

## Overview

The **Conical Horn Antenna Gain Calculator** evaluates the directive gain, effective aperture area, and principal plane beamwidths (E-plane and H-plane) of a conical horn antenna. A conical horn consists of a circular waveguide that flares outward into a conical aperture, typically operating in the dominant circular waveguide mode ($TE_{11}$).

Due to their predictable radiation characteristics, low VSWR, wide operating bandwidth, and structural symmetry, conical horns serve as primary feeds for parabolic dish reflectors, calibration reference standards in anechoic chamber test ranges, and millimeter-wave / sub-THz transceivers.

---

## Formulas and Mathematical Derivations

```
        Circular
        Waveguide               Conical Flare Section             Aperture
        (Dia = d)               (Axial Length = L)                (Dia = D)
        +---------+             .-----------------------.             ^
        |         |            /                         \            |
        |  TE_11  |           /                           \           |
        |  Mode   |==========*=============================*          D
        |  Feed   |           \                           /           |
        |         |            \                         /            |
        +---------+             `-----------------------'             v
                                |<---------- L ---------->|
```

### 1. Aperture Geometry and Wavelength

- **Free-Space Wavelength ($\lambda$):**
  $$\lambda = \frac{c}{f}$$

- **Physical Circular Aperture Area ($A$):**
  $$A = \pi \left(\frac{D}{2}\right)^2 = \frac{\pi D^2}{4}$$
  Where $D$ is the aperture mouth diameter.

---

### 2. Conical Horn Gain Formulas

The maximum directive gain of an aperture antenna is given by:

$$G = \frac{4\pi}{\lambda^2} A_{eff} = \frac{4\pi}{\lambda^2} (\eta \cdot A)$$

Substituting $A = \frac{\pi D^2}{4}$:

$$G_{linear} = \eta \left( \frac{\pi D}{\lambda} \right)^2$$

Where:
- $\eta$: Conical horn aperture efficiency ($0 < \eta < 1$). For an **optimum conical horn**, maximum gain occurs when quadratic aperture phase error is approximately $3\pi/4$ radians ($135^\circ$), yielding an aperture efficiency of:
  $$\eta \approx 0.51 - 0.54 \quad (\text{nominal } \eta \approx 0.52)$$

In decibels relative to isotropic ($\text{dBi}$):

$$G_{(\text{dBi})} = 10 \log_{10}\left( \frac{\eta \times 4\pi A}{\lambda^2} \right) = 10 \log_{10}\left[ \eta \left( \frac{\pi D}{\lambda} \right)^2 \right]$$

$$G_{(\text{dBi})} = 20 \log_{10}\left(\frac{\pi D}{\lambda}\right) + 10 \log_{10}(\eta)$$

---

### 3. Optimum Flare Condition

For a given axial horn length $L$, as the aperture diameter $D$ increases, aperture area increases but quadratic phase error across the aperture also increases. The diameter that yields maximum gain for a given flare length $L$ satisfies:

$$D \approx \sqrt{3 \lambda L}$$

Conversely, the required flare length for a specified diameter $D$ is:

$$L \approx \frac{D^2}{3 \lambda}$$

---

### 4. Principal Plane Half-Power Beamwidths (HPBW)

Because the $TE_{11}$ circular waveguide mode has non-uniform field distribution across the aperture:
- **E-Plane (Electric field plane) $-3\text{ dB}$ Beamwidth:**
  $$\theta_{E, 3\text{dB}} \approx 60^\circ \left( \frac{\lambda}{D} \right) \quad [\text{degrees}]$$

- **H-Plane (Magnetic field plane) $-3\text{ dB}$ Beamwidth:**
  $$\theta_{H, 3\text{dB}} \approx 70^\circ \left( \frac{\lambda}{D} \right) \quad [\text{degrees}]$$

---

## Input Parameters

| Parameter | Symbol | Units | Description | Typical Value Range |
| :--- | :--- | :--- | :--- | :--- |
| **Aperture Diameter** | $D$ | Millimeters ($\text{mm}$), Centimeters ($\text{cm}$), Meters ($\text{m}$) | Diameter of horn aperture mouth | $15\text{ mm} - 1000\text{ mm}$ |
| **Operating Frequency** | $f$ | Gigahertz ($\text{GHz}$), Megahertz ($\text{MHz}$) | Radio carrier frequency | $1\text{ GHz} - 110\text{ GHz}$ |
| **Aperture Efficiency** | $\eta$ | Dimensionless | Total illumination and phase efficiency | $0.50 - 0.60$ (default $0.52$ for optimum horn) |

---

## Output Parameters

| Parameter | Symbol | Units | Description |
| :--- | :--- | :--- | :--- |
| **Antenna Gain** | $G$ | $\text{dBi}$ | Peak boresight directive gain |
| **Linear Gain** | $G_{linear}$ | Dimensionless (Ratio) | Power directivity ratio |
| **Physical Aperture Area** | $A$ | $\text{cm}^2$, $\text{m}^2$ | Geometric area of the circular mouth |
| **Effective Aperture Area** | $A_{eff}$ | $\text{cm}^2$, $\text{m}^2$ | Equivalent capture aperture area ($\eta \cdot A$) |
| **E-Plane Beamwidth** | $\theta_{E, 3\text{dB}}$ | Degrees ($^\circ$) | Half-power beamwidth in the E-plane |
| **H-Plane Beamwidth** | $\theta_{H, 3\text{dB}}$ | Degrees ($^\circ$) | Half-power beamwidth in the H-plane |

---

## Worked Calculation Example

### Scenario:
An X-band conical horn antenna is used as an RF test reference:
- Aperture mouth diameter: $D = 100\text{ mm}$ ($0.10\text{ m}$)
- Operating frequency: $f = 10.0\text{ GHz}$
- Nominal aperture efficiency: $\eta = 0.52$

### Step-by-Step Calculation:
1. **Free-Space Wavelength ($\lambda$):**
   $$\lambda = \frac{2.99792 \times 10^8\text{ m/s}}{10.0 \times 10^9\text{ Hz}} = 0.02998\text{ m} \approx 30.0\text{ mm}$$

2. **Physical Aperture Area ($A$):**
   $$A = \frac{\pi (0.10)^2}{4} = \frac{\pi \times 0.01}{4} \approx 0.007854\text{ m}^2 = 78.54\text{ cm}^2$$

3. **Effective Aperture Area ($A_{eff}$):**
   $$A_{eff} = 0.52 \times 78.54\text{ cm}^2 \approx 40.84\text{ cm}^2 = 0.004084\text{ m}^2$$

4. **Linear Gain ($G_{linear}$):**
   $$\frac{\pi D}{\lambda} = \frac{\pi \times 0.10}{0.02998} \approx 10.479$$
   $$G_{linear} = 0.52 \times (10.479)^2 = 0.52 \times 109.81 \approx 57.10$$

5. **Gain in dBi:**
   $$G_{(\text{dBi})} = 10 \log_{10}(57.10) \approx 17.57\text{ dBi}$$

6. **Beamwidths:**
   $$\theta_{E, 3\text{dB}} \approx 60^\circ \times \left(\frac{0.02998}{0.10}\right) \approx 60^\circ \times 0.2998 \approx 18.0^\circ$$
   $$\theta_{H, 3\text{dB}} \approx 70^\circ \times \left(\frac{0.02998}{0.10}\right) \approx 70^\circ \times 0.2998 \approx 21.0^\circ$$

---

## Application Notes & RF Engineering Guidelines

> [!NOTE]
> **Waveguide Feed & Cutoff Frequencies:**
> The conical horn is excited by a circular waveguide of radius $a = d/2$. For dominant $TE_{11}$ mode propagation, the cutoff frequency is:
> $$f_{c, TE_{11}} = \frac{1.8412 \times c}{2\pi a} = \frac{1.8412 \times c}{\pi d}$$
> The waveguide diameter $d$ must be chosen so that the operating frequency lies comfortably between the $TE_{11}$ cutoff and the next higher-order mode ($TM_{01}$ cutoff at $f_{c, TM_{01}} = \frac{2.4048 \times c}{\pi d}$).

> [!TIP]
> **Corrugated Horns (Scalar Feeds):**
> Smooth-walled conical horns exhibit unequal beamwidths ($\theta_E \ne \theta_H$) and high cross-polarization sidelobes due to differing E- and H-boundary conditions. Adding internal circumferential corrugations (depth $\approx \lambda/4$) forces both fields to zero at the walls, synthesizing the balanced hybrid $HE_{11}$ mode. This yields:
> - Completely symmetric radiation patterns ($\theta_E \approx \theta_H$)
> - Ultra-low cross-polarization levels ($< -35\text{ dB}$)
> - Ideal illumination efficiency when feeding parabolic reflectors

> [!IMPORTANT]
> **Standard Gain Horn Calibration:**
> Conical horns are frequently employed as Standard Gain Horns (SGH) for substitution antenna gain measurements. Because phase center location shifts with frequency toward the aperture mouth, calibrate distance measurements from the horn's true phase center rather than the mechanical aperture plane.

---

## Reference

- [everything RF Conical Horn Antenna Calculator](https://www.everythingrf.com/rf-calculators/conical-horn-antenna-calculator)
