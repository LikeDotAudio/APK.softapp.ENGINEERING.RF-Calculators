# Dipole Antenna Length Calculator

## Overview

The **Dipole Antenna Length Calculator** computes the exact physical length and individual element arm dimensions for a center-fed **half-wavelength ($\lambda/2$) dipole antenna**. The half-wave dipole is the foundational reference antenna in radio frequency engineering; its theoretical gain ($2.15\text{ dBi}$) serves as the defining standard for relative antenna gain ($\text{dBd}$).

While in free space a theoretical resonant dipole has a total length of $\lambda_0 / 2$, a real physical antenna conductor experiences capacitive "end effects" where charge accumulates at the wire tips, as well as an altered propagation velocity due to finite conductor diameter. Consequently, practical resonant dipoles are physically shorter than $\lambda_0 / 2$ by a velocity/shortening factor $k$ (typically $k \approx 0.95$).

---

## Formulas and Mathematical Derivations

```
        |<------------------------- Total Length L ------------------------->|
        |<---------- Arm L_arm ---------->|  |<---------- Arm L_arm ---------->|
        +---------------------------------+  +---------------------------------+
                                         |    |
                                         |    |  Balanced Feedline
                                         |    |  (or 1:1 Balun + 50Ω Coax)
                                         +----+
                                       Feed Point
                                      (Z_in ≈ 70Ω)
```

### 1. Free-Space Wavelength ($\lambda_0$)

$$\lambda_0 = \frac{c}{f}$$

Where:
- $c \approx 2.99792458 \times 10^8\text{ m/s}$
- $f$: Desired resonant operating frequency ($\text{Hz}$)

---

### 2. Theoretical vs. Practical Resonant Length

- **Theoretical Half-Wave Dipole Length:**
  $$L_{\text{theor}} = \frac{\lambda_0}{2} = \frac{c}{2f}$$

- **Practical Resonant Dipole Length:**
  $$L_{\text{pract}} = k \cdot \frac{\lambda_0}{2} = k \cdot \frac{c}{2f}$$

Where:
- $k$: Velocity factor / end-effect shortening factor (dimensionless, typically $0.93 \le k \le 0.98$, with $k = 0.95$ as the standard engineering baseline).
- The shortening factor depends on the length-to-diameter ratio ($L/d$):
  - Thin wire ($L/d > 1000$): $k \approx 0.96 - 0.98$
  - Medium tubing ($L/d \approx 100$): $k \approx 0.94 - 0.95$
  - Thick rod ($L/d \approx 25$): $k \approx 0.90 - 0.93$

- **Individual Leg / Arm Length ($L_{\text{arm}}$):**
  Each symmetrical quarter-wave element of the center-fed dipole is:
  $$L_{\text{arm}} = \frac{L_{\text{pract}}}{2} = k \cdot \frac{\lambda_0}{4}$$

---

### 3. Empirical Standard Engineering Formulations

Using the standard factor $k = 0.95$:

- **Total Length in Meters ($f$ in MHz):**
  $$L_{(\text{meters})} = \frac{0.95 \times 299.792}{2 \times f_{(\text{MHz})}} \approx \frac{142.5}{f_{(\text{MHz})}}$$

- **Total Length in Feet ($f$ in MHz):**
  $$L_{(\text{feet})} = \frac{0.95 \times 983.57}{2 \times f_{(\text{MHz})}} \approx \frac{468}{f_{(\text{MHz})}}$$

- **Individual Arm Length ($L_{\text{arm}}$):**
  $$L_{\text{arm}, (\text{meters})} \approx \frac{71.25}{f_{(\text{MHz})}}$$
  $$L_{\text{arm}, (\text{feet})} \approx \frac{234}{f_{(\text{MHz})}}$$
  $$L_{\text{arm}, (\text{inches})} \approx \frac{2808}{f_{(\text{MHz})}}$$

---

### 4. Feedpoint Impedance and Directivity

- **Theoretical Infinitesimal-Diameter $\lambda/2$ Dipole:**
  $$Z_{in} = 73.13 + j 42.55\,\Omega$$
  *(Notice the inductive reactance of $+j42.55\,\Omega$ at exact physical length $\lambda/2$).*

- **Resonant Shortened Dipole ($k \approx 0.95$):**
  Shortening by $\approx 5\%$ cancels the $+j42.55\,\Omega$ reactive component, leaving a purely resistive feedpoint impedance:
  $$Z_{in} \approx 70 + j0\,\Omega$$

- **Free-Space Directivity / Gain:**
  $$G = 1.641 \implies G_{(\text{dBi})} = 10 \log_{10}(1.641) \approx 2.15\text{ dBi} \equiv 0\text{ dBd}$$

---

## Input Parameters

| Parameter | Symbol | Units | Description | Typical Value Range |
| :--- | :--- | :--- | :--- | :--- |
| **Resonant Frequency** | $f$ | Megahertz ($\text{MHz}$), Kilohertz ($\text{kHz}$), Gigahertz ($\text{GHz}$) | Center frequency of transmission/reception | $1\text{ MHz} - 3\text{ GHz}$ |
| **Shortening Factor** | $k$ | Dimensionless | Velocity / end-effect factor ($L_{\text{actual}} / L_{\text{theor}}$) | $0.90 - 0.99$ (default $0.95$) |
| **Conductor Diameter** | $d$ | Millimeters ($\text{mm}$), Inches | Outer diameter of wire, rod, or tubing [Optional] | $0.5\text{ mm} - 50\text{ mm}$ |

---

## Output Parameters

| Parameter | Symbol | Units | Description |
| :--- | :--- | :--- | :--- |
| **Total Resonant Length** | $L$ | Meters ($\text{m}$), Centimeters ($\text{cm}$), Feet ($\text{ft}$), Inches | Overall tip-to-tip physical conductor length |
| **Element Arm Length** | $L_{\text{arm}}$ | Meters ($\text{m}$), Centimeters ($\text{cm}$), Feet ($\text{ft}$), Inches | Length of each individual side of the center insulator |
| **Free-Space Wavelength** | $\lambda_0$ | Meters ($\text{m}$), Feet ($\text{ft}$) | Full unguided electromagnetic wavelength |
| **Theoretical Length** | $L_{\text{theor}}$ | Meters ($\text{m}$), Feet ($\text{ft}$) | Pure half-wavelength in vacuum without end effects |
| **Feedpoint Resistance** | $R_{in}$ | Ohms ($\Omega$) | Resonant radiation resistance ($\approx 70\,\Omega$ in free space) |

---

## Worked Calculation Example

### Scenario:
Construct a half-wave dipole wire antenna for the $20\text{ meter}$ amateur radio band center frequency:
- Operating frequency: $f = 14.175\text{ MHz}$
- Conductor: 14 AWG copper wire ($d \approx 1.63\text{ mm}$, $k = 0.95$)

### Step-by-Step Calculation:
1. **Free-Space Wavelength ($\lambda_0$):**
   $$\lambda_0 = \frac{299.792}{14.175} \approx 21.149\text{ m} \approx 69.39\text{ ft}$$

2. **Total Resonant Length ($L$):**
   $$L = \frac{142.5}{14.175} \approx 10.053\text{ m}$$
   In Imperial units:
   $$L = \frac{468}{14.175} \approx 33.016\text{ ft} = 33\text{ ft } 0.2\text{ in}$$

3. **Individual Element Arm Length ($L_{\text{arm}}$):**
   $$L_{\text{arm}} = \frac{10.053\text{ m}}{2} \approx 5.026\text{ m} \approx 502.6\text{ cm}$$
   In Imperial units:
   $$L_{\text{arm}} = \frac{33.016\text{ ft}}{2} \approx 16.508\text{ ft} = 16\text{ ft } 6.1\text{ in}$$

---

## Application Notes & RF Engineering Guidelines

> [!IMPORTANT]
> **Balun Requirement for Coaxial Feedlines:**
> A center-fed dipole is an intrinsically **balanced** antenna structure (equal and opposite voltages and currents relative to ground). Coaxial cable is an **unbalanced** transmission line (shield is at ground potential; center conductor is active). Connecting coax directly to a dipole induces common-mode RF currents along the outer shield surface, causing:
> - RF feedback in the radio room (RFI / "hot chassis")
> - Distortion and asymmetry in the radiation pattern
> - Receiver noise pickup from building wiring
> Always install a **1:1 Current Balun** (or Guanella choke using ferrite toroids) at the dipole feedpoint.

> [!TIP]
> **Inverted-Vee Configuration for Direct $50\,\Omega$ Matching:**
> In free space, the dipole's radiation resistance is $\approx 70-73\,\Omega$, which results in a VSWR of $73 / 50 \approx 1.46:1$ when connected to standard $50\,\Omega$ coax.
> By angling the dipole arms downward at an apex angle of $90^\circ$ to $120^\circ$ (the **Inverted-Vee** configuration):
> - The feedpoint radiation resistance drops naturally to $\approx 50\,\Omega$, creating an ideal $1:1$ impedance match.
> - Only a single center support mast is required.

> [!NOTE]
> **Ground Proximity Effect:**
> Mounting a horizontal dipole at low heights ($h < \lambda/2$ above ground) causes ground reflections that dramatically alter feedpoint impedance:
> - At $h = 0.15\lambda$, feedpoint resistance drops below $40\,\Omega$.
> - At $h = 0.35\lambda$, radiation resistance peaks near $90\,\Omega$.
> - For horizontal polarization, low heights direct maximum radiation nearly straight up ($70^\circ - 90^\circ$ elevation angle), creating **Near Vertical Incidence Skywave (NVIS)** propagation effective for regional communications ($0 - 400\text{ km}$).

---

## Reference

- [everything RF Dipole Antenna Length Calculator](https://www.everythingrf.com/rf-calculators/dipole-antenna-length-calculator)
