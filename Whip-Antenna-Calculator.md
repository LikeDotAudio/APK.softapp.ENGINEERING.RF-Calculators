# Quarter-Wave Whip Antenna Calculator

## Overview

The **Quarter-Wave Whip Antenna Calculator** calculates the physical length, electrical characteristics, ground radial dimensions, and feedpoint impedance for a vertical **quarter-wavelength ($\lambda/4$) monopole whip antenna**. The quarter-wave whip is the most widely deployed omnidirectional antenna in mobile, vehicular, handheld, and IoT communications, ubiquitous in VHF/UHF land mobile radio (LMR), aviation transceivers, CB radio, Wi-Fi routers, ISM telemetry ($433\text{ MHz}$, $868\text{ MHz}$, $915\text{ MHz}$), and cellular modems.

A whip antenna operates on the principle of **electromagnetic image theory**: the single physical vertical radiator is converted electrically into a virtual half-wave dipole through reflection across a conductive ground plane (such as a vehicle metal roof, ground radial wires, or a PCB copper counterpoise).

---

## Formulas and Mathematical Derivations

```
                     |  Whip Radiator
                     |  Length L = λ/4 * k
                     |
                     |
                     |  Feed Point (Z_in ≈ 36.5Ω to 50Ω)
   ------------------+------------------ Ground Plane / Radials
     \               |               /   (Drooped at angle α)
       \             |             /
         \           | Coax       /
           \         |           /
```

### 1. Free-Space Wavelength ($\lambda_0$)

$$\lambda_0 = \frac{c}{f}$$

Where:
- $c \approx 2.99792458 \times 10^8\text{ m/s}$ (speed of light in vacuum)
- $f$: Desired resonant operating frequency ($\text{Hz}$)

---

### 2. Theoretical vs. Practical Resonant Whip Length

- **Theoretical Quarter-Wave Length:**
  $$L_{\text{theor}} = \frac{\lambda_0}{4} = \frac{c}{4f}$$

- **Practical Resonant Whip Length:**
  Accounting for finite rod diameter, mounting base stray capacitance, and velocity factor:
  $$L_{\text{pract}} = k \cdot \frac{\lambda_0}{4} = k \cdot \frac{c}{4f}$$
  Where $k$ is the shortening factor (dimensionless, typically $0.92 \le k \le 0.98$, with $k = 0.95$ as standard).

---

### 3. Empirical Standard Engineering Formulations

Using the standard factor $k = 0.95$:

- **Length in Meters ($f$ in MHz):**
  $$L_{(\text{meters})} = \frac{0.95 \times 299.792}{4 \times f_{(\text{MHz})}} \approx \frac{71.25}{f_{(\text{MHz})}}$$

- **Length in Centimeters ($f$ in MHz):**
  $$L_{(\text{cm})} \approx \frac{7125}{f_{(\text{MHz})}}$$

- **Length in Feet ($f$ in MHz):**
  $$L_{(\text{feet})} = \frac{0.95 \times 983.57}{4 \times f_{(\text{MHz})}} \approx \frac{234}{f_{(\text{MHz})}}$$

- **Length in Inches ($f$ in MHz):**
  $$L_{(\text{inches})} \approx \frac{2808}{f_{(\text{MHz})}}$$

---

### 4. Ground Radials Dimensions

For base stations and non-vehicular installations using radial wire counterpoises, at least four resonant radials spaced at $90^\circ$ azimuth are required. Ground radials are typically cut slightly longer ($\approx \lambda/4 \times 1.0$) to optimize the counterpoise return current:

$$L_{\text{radial}, (\text{meters})} \approx \frac{75}{f_{(\text{MHz})}}$$

$$L_{\text{radial}, (\text{inches})} \approx \frac{2950}{f_{(\text{MHz})}}$$

---

### 5. Feedpoint Impedance and Radial Droop Angle ($\alpha$)

According to image theory, over an infinite, perfectly conducting ground plane (PEC), the input impedance of a quarter-wave monopole is exactly half that of a center-fed half-wave dipole:

$$Z_{\text{monopole}} = \frac{Z_{\text{dipole}}}{2} \approx \frac{73.1 + j42.5}{2} \approx 36.5 + j21.2\,\Omega$$

When shortened by $k \approx 0.95$ to eliminate inductive reactance:

$$R_{in} \approx 36.5\,\Omega$$

Because $36.5\,\Omega$ creates a VSWR mismatch with standard $50\,\Omega$ coaxial cable ($50 / 36.5 \approx 1.37:1$), the ground radials can be bent (drooped) downwards at an angle $\alpha$ relative to the horizontal:
- **$\alpha = 0^\circ$ (Flat horizontal radials):** $R_{in} \approx 36.5\,\Omega$
- **$\alpha \approx 42^\circ - 45^\circ$ (Standard drooping ground plane):** $R_{in} \approx 50.0\,\Omega$ ($\text{VSWR} \approx 1.0:1$)
- **$\alpha = 90^\circ$ (Vertical sleeve / coaxial dipole orientation):** $R_{in} \approx 72.0\,\Omega$

---

### 6. Directivity and Gain

Because the ground plane reflects radiation from the lower hemisphere into the upper hemisphere, the radiated power density is doubled ($+3.01\text{ dB}$) over a theoretical half-wave dipole:

$$G_{\text{monopole, PEC}} = G_{\text{dipole}} + 3.01\text{ dB} = 2.15\text{ dBi} + 3.01\text{ dB} = 5.16\text{ dBi}$$

In practical deployments over finite, lossy ground planes (e.g., vehicle roofs or hand-held devices), finite edge diffraction and ground resistance lower the realistic gain to:

$$G_{\text{practical}} \approx 2.0\text{ dBi} - 3.2\text{ dBi}$$

---

## Input Parameters

| Parameter | Symbol | Units | Description | Typical Value Range |
| :--- | :--- | :--- | :--- | :--- |
| **Operating Frequency** | $f$ | Megahertz ($\text{MHz}$), Gigahertz ($\text{GHz}$) | Transmission / reception center frequency | $20\text{ MHz} - 6\text{ GHz}$ |
| **Shortening Factor** | $k$ | Dimensionless | Velocity and end-effect correction factor | $0.90 - 0.98$ (default $0.95$) |
| **Radial Droop Angle** | $\alpha$ | Degrees ($^\circ$) | Angle of ground radials below horizontal | $0^\circ - 90^\circ$ (default $45^\circ$ for $50\,\Omega$) |

---

## Output Parameters

| Parameter | Symbol | Units | Description |
| :--- | :--- | :--- | :--- |
| **Whip Resonant Length** | $L$ | Millimeters ($\text{mm}$), Centimeters ($\text{cm}$), Inches | Physical length of vertical radiating rod/wire |
| **Ground Radial Length** | $L_{\text{radial}}$ | Centimeters ($\text{cm}$), Meters ($\text{m}$), Inches | Length of counterpoise ground radials |
| **Free-Space Wavelength** | $\lambda_0$ | Meters ($\text{m}$), Centimeters ($\text{cm}$), Inches | Unguided wavelength ($\lambda = c/f$) |
| **Feedpoint Resistance** | $R_{in}$ | Ohms ($\Omega$) | Resonant radiation resistance based on radial droop |
| **Theoretical Gain** | $G$ | $\text{dBi}$ | Peak directive gain over ground plane |

---

## Worked Calculation Example

### Scenario:
Design a quarter-wave whip antenna with drooping radials for a $433.92\text{ MHz}$ ISM telemetry transponder:
- Frequency: $f = 433.92\text{ MHz}$
- Conductor: Stainless steel rod ($k = 0.95$)
- Radial angle: $\alpha = 45^\circ$ (for $50\,\Omega$ coaxial cable match)

### Step-by-Step Calculation:
1. **Free-Space Wavelength ($\lambda_0$):**
   $$\lambda_0 = \frac{299.792}{433.92} \approx 0.69089\text{ m} = 69.09\text{ cm} \approx 27.20\text{ inches}$$

2. **Resonant Whip Length ($L$):**
   $$L = \frac{71.25}{433.92} \approx 0.1642\text{ m} = 16.42\text{ cm} = 164.2\text{ mm}$$
   In inches:
   $$L = \frac{2808}{433.92} \approx 6.47\text{ inches}$$

3. **Ground Radial Length ($L_{\text{radial}}$):**
   $$L_{\text{radial}} = \frac{75}{433.92} \approx 0.1728\text{ m} = 17.28\text{ cm} = 172.8\text{ mm} \approx 6.80\text{ inches}$$

4. **Feedpoint Resistance ($R_{in}$):**
   At $\alpha = 45^\circ$ droop:
   $$R_{in} \approx 50\,\Omega \implies \text{VSWR} \approx 1.05:1 \text{ against } 50\,\Omega \text{ feedline}$$

---

## Application Notes & RF Engineering Guidelines

> [!NOTE]
> **The Critical Role of the Ground Plane:**
> A quarter-wave whip is only half of an antenna system; the ground plane provides the missing second half via mirror currents.
> - **Inadequate Ground Plane:** If mounted on a plastic enclosure without ground radials or a counterpoise, the antenna will use the coaxial feedline braid as the return path. This induces high common-mode currents, shifts resonance frequency upward, causes unstable VSWR, and ruins radiation efficiency.
> - **Automotive Roof Mounting:** Center-mounting on a metal vehicle roof provides an ideal ground plane with a circular azimuth radiation pattern. Mounting on the vehicle bumper or fender distorts the azimuth pattern significantly, pulling the main lobe toward the bulk of the vehicle body.

> [!TIP]
> **Electrically Short Whips and Base Loading:**
> At lower frequencies (e.g., HF $3-30\text{ MHz}$ or VHF $27\text{ MHz}$ CB), a physical quarter-wave whip is impractically long ($2.75\text{ m}$ for CB). If the whip length is truncated ($L < \lambda/4$):
> - Radiation resistance plummets drastically ($R_r \propto (L/\lambda)^2$).
> - A high capacitive reactance $-jX_c$ appears at the terminal.
> - An **inductive loading coil** (placed at the base or center of the whip) is required to resonate the capacitive reactance, though at the expense of reduced instantaneous bandwidth and radiation efficiency.

---

## Reference

- [everything RF Whip Antenna Calculator](https://www.everythingrf.com/rf-calculators/whip-antenna-calculator)
