# Helical Antenna Design Calculator

## Overview

The **Helical Antenna Design Calculator** calculates the physical dimensions, radiation patterns, circular polarization purity, and input impedance for an **axial-mode (end-fire) helical antenna**. Invented by John D. Kraus in 1946, the axial-mode helix produces directional radiation along its longitudinal axis with circular polarization (CP) over wide bandwidths (up to an octave).

Axial-mode helical antennas are widely deployed in satellite communications (including GPS, NOAA weather satellites, and CubeSats), space telemetry, point-to-point microwave links, and amateur radio satellite links due to their natural circular polarization and high cross-polarization rejection.

---

## Formulas and Mathematical Derivations

```
                     |<------------- A = N * S ------------->|
                     +---------------------------------------+
   Ground Plane      |                                       |
    [Dia >= 0.75λ]   |   _.-''''-._       _.-''''-._         |
        | |          | .'          `.   .'          `.       |
      +-+-+----------+'              `+'              `+-----+
      | | |          |                 \                \    |
   ==>| | |============o===============\================\====|=======> Boresight Direction
      | | |          |                  \                \   |         (End-Fire Beam)
      +-+-+----------+.              .+.              .+-----+
        | |          | `.          .'   `.          .'       |
        | |          |   `-......-'       `-......-'         |
                     +---------------------------------------+
                     |<-- S -->|
                     Diameter D = C / π
```

### 1. Fundamental Geometric Relationships

- **Free-Space Wavelength ($\lambda$):**
  $$\lambda = \frac{c}{f_0}$$

- **Circumference ($C$):**
  For optimal axial-mode operation, the circumference of the helix cylinder is designed close to one wavelength:
  $$C \approx \lambda \quad (0.75 \le C/\lambda \le 1.33)$$

- **Diameter ($D$):**
  $$D = \frac{C}{\pi} \approx \frac{\lambda}{\pi}$$

- **Turn-to-Turn Spacing ($S$):**
  Related to the pitch angle $\alpha$ and circumference $C$:
  $$S = C \tan(\alpha)$$
  Where optimal pitch angles range between $12^\circ \le \alpha \le 14^\circ$ (nominally $\alpha \approx 13^\circ$, yielding $S \approx 0.23\lambda - 0.25\lambda$).

- **Total Axial Length ($A$):**
  $$A = N \times S$$
  Where $N$ is the number of turns.

- **Ground Plane Diameter ($D_g$):**
  The cavity/plate reflector must be at least $0.75\lambda$ in diameter (or width for a square ground plane):
  $$D_g \ge 0.75 \lambda$$

---

### 2. Radiation and RF Performance Formulas (Kraus-King Model)

- **Antenna Directivity / Gain ($G$):**
  Kraus's empirical formulation for gain in decibels relative to isotropic ($\text{dBi}$):
  $$G \approx 10.8 + 10 \log_{10}\left( \frac{C^2 \cdot N \cdot S}{\lambda^3} \right) \quad [\text{dBi}]$$

  In linear directivity units:
  $$D_{linear} \approx 12 \left(\frac{C}{\lambda}\right)^2 N \left(\frac{S}{\lambda}\right)$$

- **Half-Power Beamwidth (HPBW):**
  The $-3\text{ dB}$ beamwidth of the main radiation lobe:
  $$\text{HPBW} \approx \frac{52^\circ}{\left(\frac{C}{\lambda}\right) \sqrt{N \left(\frac{S}{\lambda}\right)}} \quad [\text{degrees}]$$

- **First Null Beamwidth (FNBW):**
  The angular width between the first radiation nulls flanking the main lobe:
  $$\text{FNBW} \approx \frac{115^\circ}{\left(\frac{C}{\lambda}\right) \sqrt{N \left(\frac{S}{\lambda}\right)}} \quad [\text{degrees}]$$

- **Axial Ratio (AR):**
  Quantifies circular polarization purity along the boresight axis ($1.0$ represents pure circular polarization):
  $$\text{AR} = \frac{2N + 1}{2N}$$

  In decibels:
  $$\text{AR}_{(\text{dB})} = 20 \log_{10}\left(\frac{2N + 1}{2N}\right)$$

- **Input Terminal Impedance ($R_{in}$):**
  Across the axial-mode bandwidth, the terminal impedance is essentially pure resistive with negligible reactance:
  $$R_{in} \approx 140 \left(\frac{C}{\lambda}\right) \quad [\Omega]$$
  When $C = \lambda$, the nominal input impedance is approximately $140\,\Omega$.

---

## Input Parameters

| Parameter | Symbol | Units | Description | Typical Value Range |
| :--- | :--- | :--- | :--- | :--- |
| **Center Frequency** | $f_0$ | Megahertz ($\text{MHz}$), Gigahertz ($\text{GHz}$) | Desired resonant operating frequency | $100\text{ MHz} - 10\text{ GHz}$ |
| **Number of Turns** | $N$ | Dimensionless (Integer) | Total full helical turns (typically $\ge 3$) | $4 - 20\text{ turns}$ |
| **Pitch Angle** | $\alpha$ | Degrees ($^\circ$) | Angle of helix winding relative to circumference plane | $12.0^\circ - 14.0^\circ$ (default $13.0^\circ$) |

---

## Output Parameters

| Parameter | Symbol | Units | Description |
| :--- | :--- | :--- | :--- |
| **Wavelength** | $\lambda$ | Millimeters ($\text{mm}$), Centimeters ($\text{cm}$) | Free-space wavelength ($\lambda = c/f_0$) |
| **Helix Diameter** | $D$ | Millimeters ($\text{mm}$) | Diameter of winding cylinder |
| **Helix Circumference** | $C$ | Millimeters ($\text{mm}$) | Circumference per turn ($C = \pi D$) |
| **Turn Spacing** | $S$ | Millimeters ($\text{mm}$) | Axial pitch spacing between turns |
| **Total Axial Length** | $A$ | Millimeters ($\text{mm}$), Centimeters ($\text{cm}$) | Overall length of helical coil |
| **Ground Plane Diameter** | $D_g$ | Millimeters ($\text{mm}$) | Minimum recommended reflector dimension |
| **Antenna Gain** | $G$ | $\text{dBi}$ | Peak directive gain along end-fire boresight |
| **Half-Power Beamwidth** | $\text{HPBW}$ | Degrees ($^\circ$) | $-3\text{ dB}$ beamwidth |
| **First Null Beamwidth** | $\text{FNBW}$ | Degrees ($^\circ$) | Angular separation between first nulls |
| **Axial Ratio** | $\text{AR}$ | Dimensionless / $\text{dB}$ | Measure of circular polarization ellipticity |
| **Input Impedance** | $R_{in}$ | Ohms ($\Omega$) | Nominal resistive terminal feed impedance |

---

## Worked Calculation Example

### Scenario:
Design an 8-turn axial-mode helical antenna for the $2.45\text{ GHz}$ ISM/Wi-Fi band:
- Center frequency: $f_0 = 2450\text{ MHz}$ ($2.45\text{ GHz}$)
- Number of turns: $N = 8$
- Pitch angle: $\alpha = 13.0^\circ$

### Step-by-Step Calculation:
1. **Free-Space Wavelength ($\lambda$):**
   $$\lambda = \frac{299.792\text{ mm/ns}}{2.45\text{ GHz}} \approx 122.36\text{ mm}$$

2. **Circumference and Diameter:**
   $$C = 1.0 \times \lambda = 122.36\text{ mm}$$
   $$D = \frac{122.36}{\pi} \approx 38.95\text{ mm}$$

3. **Turn Spacing ($S$):**
   $$S = C \tan(13.0^\circ) = 122.36 \times 0.23087 \approx 28.25\text{ mm} \quad \left(\frac{S}{\lambda} \approx 0.2309\right)$$

4. **Total Length ($A$):**
   $$A = 8 \times 28.25\text{ mm} = 226.0\text{ mm}$$

5. **Minimum Ground Plane Diameter ($D_g$):**
   $$D_g \ge 0.75 \times 122.36\text{ mm} \approx 91.8\text{ mm} \quad (\approx 100\text{ mm recommended})$$

6. **Gain ($G$):**
   $$G \approx 10.8 + 10 \log_{10}\left( \frac{(122.36)^2 \times 8 \times 28.25}{(122.36)^3} \right) = 10.8 + 10 \log_{10}\left(\frac{8 \times 28.25}{122.36}\right)$$
   $$G \approx 10.8 + 10 \log_{10}(1.847) = 10.8 + 2.66 \approx 13.46\text{ dBi}$$

7. **Beamwidths:**
   $$\text{HPBW} \approx \frac{52^\circ}{1.0 \times \sqrt{8 \times 0.2309}} = \frac{52^\circ}{\sqrt{1.847}} = \frac{52^\circ}{1.359} \approx 38.26^\circ$$
   $$\text{FNBW} \approx \frac{115^\circ}{1.359} \approx 84.62^\circ$$

8. **Axial Ratio ($\text{AR}$):**
   $$\text{AR} = \frac{2(8) + 1}{2(8)} = \frac{17}{16} = 1.0625 \implies 20\log_{10}(1.0625) \approx 0.526\text{ dB}$$

9. **Terminal Impedance ($R_{in}$):**
   $$R_{in} \approx 140 \times 1.0 = 140\,\Omega$$

---

## Application Notes & RF Engineering Guidelines

> [!NOTE]
> **Polarization Sense (RHCP vs. LHCP):**
> The sense of circular polarization depends entirely on the winding direction of the helix:
> - **Right-Hand Circular Polarization (RHCP):** Wind the coil clockwise moving away from the reflector.
> - **Left-Hand Circular Polarization (LHCP):** Wind the coil counter-clockwise moving away from the reflector.
> When communicating with satellites, matching the polarization hand is critical; cross-polarization mismatch between RHCP and LHCP causes upwards of $20-30\text{ dB}$ attenuation.

> [!TIP]
> **Impedance Matching to $50\,\Omega$ Coaxial Cable:**
> The terminal impedance of an axial helix is $\approx 140\,\Omega$. Direct connection to a standard $50\,\Omega$ coaxial cable creates a VSWR of $140 / 50 = 2.8:1$ ($L_{return} \approx 6.4\text{ dB}$). Standard matching techniques include:
> 1. **Conductive Strip / Tapered Transition:** Flattening the first quarter-turn of the conductor into a copper strip that runs parallel to the ground plane, forming a microstrip transmission line that tapers down to $50\,\Omega$.
> 2. **Quarter-Wave Transformer ($\lambda/4$ section):** A series section with characteristic impedance $Z_0 = \sqrt{140 \times 50} \approx 83.7\,\Omega$.

> [!IMPORTANT]
> **Axial Mode vs. Normal Mode:**
> - When $C \approx \lambda$, the antenna radiates in **axial mode** (end-fire along the tube axis, circularly polarized, high gain).
> - When $C \ll \lambda$ (diameter and spacing much smaller than $\lambda$), the antenna operates in **normal mode** (broadside radiation perpendicular to the helix axis, linearly polarized, behaving as an electrically short dipole with lower radiation resistance).

---

## Reference

- [everything RF Helical Antenna Design Calculator](https://www.everythingrf.com/rf-calculators/helical-antenna-design-calculator)
