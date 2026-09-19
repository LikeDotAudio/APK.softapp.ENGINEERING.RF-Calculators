# Friis Transmission Equation Calculator

## Overview

The **Friis Transmission Equation Calculator** computes the theoretical power received by an antenna under idealized free-space conditions from a transmitting antenna located at a known distance. Formulated by Danish-American engineer Harald T. Friis at Bell Laboratories in 1946, this equation forms the foundational bedrock for link budget engineering, radar cross-section baselines, satellite communications, and wireless network design.

The calculator provides both linear and logarithmic (decibel) representations, linking transmitter power output, transmit and receive antenna gains, carrier wavelength, and path distance.

---

## Formulas & Mathematical Derivation

### 1. Fundamental Linear Form

Consider a transmitter delivering power $P_t$ to an antenna with directive power gain $G_t$ relative to an isotropic radiator. The power density $S$ at a distance $d$ along the boresight axis is:

$$S = \frac{P_t \cdot G_t}{4\pi d^2} \quad \left[\text{W/m}^2\right]$$

A receiving antenna with directional gain $G_r$ exhibits an effective aperture $A_{e,r}$ given by antenna theory:

$$A_{e,r} = \frac{G_r \cdot \lambda^2}{4\pi} \quad \left[\text{m}^2\right]$$

The total power collected by the receiving antenna and delivered into a conjugate-matched load is the product of incident power density and effective aperture:

$$P_r = S \cdot A_{e,r} = \left(\frac{P_t \cdot G_t}{4\pi d^2}\right) \left(\frac{G_r \cdot \lambda^2}{4\pi}\right)$$

Rearranging into the standard classical **Friis Transmission Formula**:

$$P_r = P_t \cdot G_t \cdot G_r \cdot \left(\frac{\lambda}{4\pi d}\right)^2$$

Where:
- $P_r$ is received power (Watts)
- $P_t$ is transmitted power (Watts)
- $G_t$ is the linear gain of the transmitting antenna (dimensionless)
- $G_r$ is the linear gain of the receiving antenna (dimensionless)
- $\lambda$ is the carrier wavelength ($\lambda = c/f$, in meters)
- $d$ is the separation distance between antennas (in meters)

---

### 2. Logarithmic (Decibel) Form

Expressing all parameters on a logarithmic decibel scale:

$$10 \log_{10}(P_r) = 10 \log_{10}(P_t) + 10 \log_{10}(G_t) + 10 \log_{10}(G_r) + 20 \log_{10}\left(\frac{\lambda}{4\pi d}\right)$$

Recognizing that Free-Space Path Loss ($FSPL$) is defined as:

$$FSPL\text{ (dB)} = 20 \log_{10}\left(\frac{4\pi d}{\lambda}\right) = -20 \log_{10}\left(\frac{\lambda}{4\pi d}\right)$$

The Friis equation simplifies to the classic link expression:

$$P_r\text{ (dBm)} = P_t\text{ (dBm)} + G_t\text{ (dBi)} + G_r\text{ (dBi)} - FSPL\text{ (dB)}$$

Or, with power referenced in $\text{dBW}$:

$$P_r\text{ (dBW)} = P_t\text{ (dBW)} + G_t\text{ (dBi)} + G_r\text{ (dBi)} - FSPL\text{ (dB)}$$

---

### 3. Practical Engineering Unit Expansion

Substituting $FSPL\text{ (dB)} = 32.45 + 20 \log_{10}(f_{\text{MHz}}) + 20 \log_{10}(d_{\text{km}})$:

$$P_r\text{ (dBm)} = P_t\text{ (dBm)} + G_t\text{ (dBi)} + G_r\text{ (dBi)} - 32.45 - 20 \log_{10}(f_{\text{MHz}}) - 20 \log_{10}(d_{\text{km}})$$

Alternatively, using frequency in $\text{GHz}$:

$$P_r\text{ (dBm)} = P_t\text{ (dBm)} + G_t\text{ (dBi)} + G_r\text{ (dBi)} - 92.45 - 20 \log_{10}(f_{\text{GHz}}) - 20 \log_{10}(d_{\text{km}})$$

### 4. Effective Isotropic Radiated Power (EIRP) Relationship

The combination of transmit power and transmit antenna gain constitutes the **Equivalent Isotropically Radiated Power (EIRP)**:

$$\text{EIRP (dBm)} = P_t\text{ (dBm)} + G_t\text{ (dBi)}$$

$$\text{EIRP (Watts)} = P_t\text{ (Watts)} \times G_t\text{ (linear)}$$

Thus:

$$P_r\text{ (dBm)} = \text{EIRP (dBm)} + G_r\text{ (dBi)} - FSPL\text{ (dB)}$$

---

## Input Parameters

| Parameter | Symbol | Description | Standard Units | Common Alternative Units |
| :--- | :---: | :--- | :--- | :--- |
| **Transmitter Power** | $P_t$ | RF power delivered to the transmit antenna feed point | $\text{dBm}$ | $\text{W}$, $\text{mW}$, $\text{dBW}$ |
| **Transmit Antenna Gain** | $G_t$ | Gain of transmitting antenna relative to an isotropic radiator | $\text{dBi}$ | Dimensionless linear ratio, $\text{dBd}$ |
| **Receive Antenna Gain** | $G_r$ | Gain of receiving antenna relative to an isotropic radiator | $\text{dBi}$ | Dimensionless linear ratio, $\text{dBd}$ |
| **Carrier Frequency** | $f$ | Center frequency of the transmission band | $\text{MHz}$, $\text{GHz}$ | $\text{Hz}$, $\text{kHz}$ |
| **Separation Distance** | $d$ | Direct distance along the line-of-sight propagation vector | $\text{km}$, $\text{m}$ | $\text{mi}$, $\text{ft}$ |

---

## Output Parameters

| Parameter | Symbol | Description | Standard Units |
| :--- | :---: | :--- | :--- |
| **Received Power** | $P_r$ | Power available at the receiving antenna output terminals | $\text{dBm}$, $\text{dBW}$, $\text{W}$, $\text{pW}$, $\mu\text{W}$ |
| **Free-Space Path Loss** | $FSPL$ | Total geometric propagation attenuation | $\text{dB}$ |
| **EIRP** | $\text{EIRP}$ | Effective Isotropically Radiated Power | $\text{dBm}$, $\text{W}$ |
| **Wavelength** | $\lambda$ | Free-space wavelength ($\lambda = c / f$) | $\text{m}$, $\text{cm}$, $\text{mm}$ |

---

## Usage & Application Notes

### 1. Underlying Assumptions & Boundary Conditions
The Friis transmission equation is valid strictly when the following conditions are met:
1. **Free-Space Medium:** The transmission occurs through an unobstructed, homogeneous, isotropic, non-dissipative medium (vacuum or clear atmosphere free of reflections).
2. **Far-Field (Fraunhofer) Operation:** The distance $d$ must significantly exceed the Rayleigh distance of both antennas:
   $$d \ge \frac{2 D_t^2}{\lambda} \quad \text{and} \quad d \ge \frac{2 D_r^2}{\lambda} \quad \text{and} \quad d \gg \lambda$$
   If evaluated at near-field distances, the spherical wave assumption collapses, and the equation severely overestimates received power (the formula mathematically diverges to infinity as $d \to 0$, which is physically impossible; received power can never exceed transmitted power).
3. **Polarization Matching:** Both antennas are assumed to share identical polarization states (e.g., vertical-to-vertical or right-hand circular to right-hand circular). Polarization mismatch introduces a Polarization Loss Factor ($PLF$):
   $$P_r = P_t G_t G_r \left(\frac{\lambda}{4\pi d}\right)^2 |\hat{\rho}_t \cdot \hat{\rho}_r|^2$$
   A cross-polarized system (e.g., vertical transmit into horizontal receive) theoretically results in zero received power ($PLF = -\infty\text{ dB}$, typically $20\text{ dB}$ to $30\text{ dB}$ practical isolation).
4. **Boresight Alignment:** Antenna gains $G_t$ and $G_r$ are assumed to be directed along maximum radiation lobes. Angular pointing errors reduce gain according to the antenna radiation pattern.
5. **Impedance Matching:** Transmission lines and antenna ports are assumed to be conjugate matched ($Z_L = Z_0 = 50\,\Omega$ with $VSWR = 1:1$). Any return loss reflects power away from the receiver frontend.

### 2. Multi-Path & Terrestrial Environment Limits
In terrestrial scenarios where the ground is present, the ground-reflected ray interferes with the direct ray. At large distances, this destructive interference converts the propagation decay rate from $1/d^2$ ($20\text{ dB/decade}$) to $1/d^4$ ($40\text{ dB/decade}$). In such settings, the **Two-Ray Ground Reflection (Plane Earth) Model** or empirical models (Hata, COST 231, ITU-R P.525/P.526) must replace or supplement the basic Friis equation.

### 3. Gain Unit Conversions
Antenna specifications often use different reference standards:
- **$\text{dBi}$ (Isotropic):** Power gain relative to a hypothetical isotropic radiator that distributes energy equally across a sphere ($4\pi$ steradians).
- **$\text{dBd}$ (Dipole):** Power gain relative to an ideal half-wave dipole in free space:
  $$G\text{ (dBi)} = G\text{ (dBd)} + 2.15\text{ dB}$$
  Ensure antenna gains are expressed in $\text{dBi}$ prior to substituting into the Friis formula.

---

## Example Calculation

**Scenario:** A satellite downlink ground station receiving telemetry from a Low Earth Orbit (LEO) satellite.
- Transmit Power ($P_t$): $+30\text{ dBm}$ ($1\text{ Watt}$)
- Satellite Antenna Gain ($G_t$): $+6\text{ dBi}$ (patch array)
- Ground Station Antenna Gain ($G_r$): $+34\text{ dBi}$ ($1.2\text{ m}$ dish)
- Downlink Frequency ($f$): $2.2\text{ GHz}$ ($2200\text{ MHz}$)
- Slant Range Distance ($d$): $1,200\text{ km}$

1. **Calculate FSPL:**
   $$FSPL\text{ (dB)} = 32.45 + 20 \log_{10}(2200) + 20 \log_{10}(1200)$$
   $$20 \log_{10}(2200) \approx 66.85\text{ dB}$$
   $$20 \log_{10}(1200) \approx 61.58\text{ dB}$$
   $$FSPL\text{ (dB)} = 32.45 + 66.85 + 61.58 = 160.88\text{ dB}$$

2. **Calculate EIRP:**
   $$\text{EIRP} = P_t + G_t = 30\text{ dBm} + 6\text{ dBi} = +36\text{ dBm}$$

3. **Calculate Received Power ($P_r$):**
   $$P_r\text{ (dBm)} = \text{EIRP} + G_r - FSPL$$
   $$P_r\text{ (dBm)} = 36\text{ dBm} + 34\text{ dBi} - 160.88\text{ dB} = -90.88\text{ dBm}$$

4. **Convert to Watts:**
   $$P_r = 10^{(-90.88 - 30)/10} = 10^{-12.088} \approx 8.17 \times 10^{-13}\text{ W} = 0.817\text{ pW}$$

---

## Reference Link

Online calculator tool:  
**[everything RF - Friis Transmission Calculator](https://www.everythingrf.com/rf-calculators/friis-transmission-calculator)**
