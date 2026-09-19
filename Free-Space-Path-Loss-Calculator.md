# Free-Space Path Loss (FSPL) Calculator

## Overview

The **Free-Space Path Loss (FSPL) Calculator** determines the attenuation of an electromagnetic signal as it propagates through an unobstructed, ideal line-of-sight path in free space (vacuum or non-absorptive atmosphere). 

In telecommunications and RF systems engineering, Free-Space Path Loss represents the fundamental baseline loss caused by the spherical spreading of electromagnetic energy radiating from an isotropic antenna. It establishes the baseline reference against which all real-world propagation impairments—such as atmospheric absorption, diffraction, multipath fading, and foliage loss—are evaluated.

---

## Formulas & Mathematical Derivation

### 1. Fundamental Physical Formula

The power density $S$ at a distance $d$ from an isotropic transmitter radiating total power $P_t$ uniformly in all directions over a sphere of surface area $4\pi d^2$ is:

$$S = \frac{P_t}{4\pi d^2} \quad \left[\text{W/m}^2\right]$$

An ideal isotropic receiving antenna captures power proportional to its effective aperture area $A_e$:

$$A_e = \frac{\lambda^2}{4\pi}$$

Where:
- $\lambda$ is the signal wavelength: $\lambda = \frac{c}{f}$
- $c$ is the speed of light in vacuum ($\approx 2.99792458 \times 10^8\text{ m/s}$)
- $f$ is the carrier frequency in Hertz ($\text{Hz}$)

The received power $P_r$ under ideal conditions is:

$$P_r = S \cdot A_e = \left(\frac{P_t}{4\pi d^2}\right) \left(\frac{\lambda^2}{4\pi}\right) = P_t \left(\frac{\lambda}{4\pi d}\right)^2$$

Free-Space Path Loss is defined as the ratio of transmitted power to received power between two unity-gain (isotropic) antennas:

$$FSPL_{\text{linear}} = \frac{P_t}{P_r} = \left(\frac{4\pi d}{\lambda}\right)^2 = \left(\frac{4\pi d f}{c}\right)^2$$

---

### 2. Logarithmic (Decibel) Representation

Taking $10 \log_{10}$ of the linear ratio yields the standard logarithmic formula:

$$FSPL\text{ (dB)} = 10 \log_{10}\left[\left(\frac{4\pi d f}{c}\right)^2\right] = 20 \log_{10}\left(\frac{4\pi d f}{c}\right)$$

Expanding into individual logarithmic components:

$$FSPL\text{ (dB)} = 20 \log_{10}(d) + 20 \log_{10}(f) + 20 \log_{10}\left(\frac{4\pi}{c}\right)$$

---

### 3. Practical Engineering Formulas

Evaluating the constant term $20 \log_{10}(4\pi / c)$ for practical engineering units yields the commonly used simplified expressions:

#### Case A: Frequency in Megahertz ($\text{MHz}$) and Distance in Kilometers ($\text{km}$)
$$FSPL\text{ (dB)} = 20 \log_{10}(d_{\text{km}}) + 20 \log_{10}(f_{\text{MHz}}) + 20 \log_{10}\left(\frac{4\pi \times 10^3 \times 10^6}{2.99792458 \times 10^8}\right)$$

$$FSPL\text{ (dB)} = 32.4478 + 20 \log_{10}(f_{\text{MHz}}) + 20 \log_{10}(d_{\text{km}})$$

*(Often rounded to $32.45$)*

#### Case B: Frequency in Gigahertz ($\text{GHz}$) and Distance in Kilometers ($\text{km}$)
$$FSPL\text{ (dB)} = 92.4478 + 20 \log_{10}(f_{\text{GHz}}) + 20 \log_{10}(d_{\text{km}})$$

*(Often rounded to $92.45$)*

#### Case C: Frequency in Megahertz ($\text{MHz}$) and Distance in Miles ($\text{mi}$)
$$FSPL\text{ (dB)} = 36.575 + 20 \log_{10}(f_{\text{MHz}}) + 20 \log_{10}(d_{\text{mi}})$$

*(Often rounded to $36.58$)*

#### Case D: Frequency in Megahertz ($\text{MHz}$) and Distance in Meters ($\text{m}$)
$$FSPL\text{ (dB)} = -27.55 + 20 \log_{10}(f_{\text{MHz}}) + 20 \log_{10}(d_{\text{m}})$$

---

## Input Parameters

| Parameter | Symbol | Description | Common Units | Typical Range |
| :--- | :---: | :--- | :--- | :--- |
| **Distance** | $d$ | Straight line-of-sight physical separation between transmitter and receiver antennas | $\text{m}$, $\text{km}$, $\text{mi}$, $\text{ft}$ | $0.001\text{ km}$ to $400,000\text{ km}$ |
| **Frequency** | $f$ | Carrier frequency of the transmitted RF signal | $\text{Hz}$, $\text{kHz}$, $\text{MHz}$, $\text{GHz}$ | $100\text{ kHz}$ to $300\text{ GHz}$ |
| **Speed of Light** | $c$ | Velocity of propagation in free space | $\text{m/s}$ | $2.99792458 \times 10^8\text{ m/s}$ (constant) |

---

## Output Parameters

| Parameter | Symbol | Description | Standard Units |
| :--- | :---: | :--- | :--- |
| **Free-Space Path Loss** | $FSPL$ | Total geometric attenuation between isotropic radiators | $\text{dB}$ |
| **Linear Loss Factor** | $L_{\text{linear}}$ | Ratio of transmitted power to received power ($P_t / P_r$) | Dimensionless |
| **Wavelength** | $\lambda$ | Free-space electromagnetic wavelength ($\lambda = c / f$) | $\text{m}$, $\text{cm}$, $\text{mm}$ |

---

## Usage & Application Notes

### 1. The "Inverse-Square" Law Behavior
- Doubling the distance ($2 \times d$) increases path loss by:
  $$\Delta FSPL = 20 \log_{10}(2) \approx 6.02\text{ dB}$$
- Increasing distance by a factor of 10 ($10 \times d$) increases path loss by exactly $20\text{ dB}$.

### 2. Frequency Dependence Clarification
A common misconception is that higher frequency photons or waves attenuate faster through a vacuum. In pure free space, the medium itself has zero absorption at any radio frequency. The frequency dependence in FSPL arises entirely from the receiving antenna definition:
- An **isotropic antenna** has an effective aperture area $A_e = \frac{\lambda^2}{4\pi} = \frac{c^2}{4\pi f^2}$.
- As frequency increases, the effective aperture of an isotropic antenna shrinks with $1/f^2$. Consequently, it intercepts a smaller cross-section of the expanding spherical wavefront.
- If both the transmitter and receiver maintain constant physical aperture areas (such as two parabolic reflectors of fixed diameter), received power is actually **independent** of or even **increases** with frequency because antenna gain scales with $f^2$.

### 3. Far-Field (Fraunhofer) Condition
The FSPL formulation assumes both antennas operate in each other's far-field region. The minimum distance $d_{\text{min}}$ must satisfy:

$$d \ge \frac{2 D^2}{\lambda}$$

Where:
- $D$ is the largest physical dimension of the antenna aperture
- $\lambda$ is the operating wavelength

Applying FSPL inside the reactive or radiating near-field ($d < 2 D^2 / \lambda$) leads to significant calculation errors.

### 4. Real-World Propagation Deviations
Free-space path loss represents the theoretical minimum attenuation. Real-world terrestrial and satellite links must account for additional mechanisms:
- **Atmospheric Gas Absorption:** Resonant absorption bands from molecular oxygen ($O_2$ near $60\text{ GHz}$) and water vapor ($H_2 O$ near $22.2\text{ GHz}$ and $183\text{ GHz}$).
- **Hydrometeor Attenuation:** Rain fade, fog, clouds, and snow, particularly severe above $10\text{ GHz}$ (Ku, Ka, V, and E bands).
- **Tropospheric Scintillation & Ducting:** Rapid amplitude fluctuations caused by temperature, pressure, and humidity gradients.
- **Ground Reflections & Multipath:** In terrestrial links, the presence of the ground creates a reflected wave that interferes constructively or destructively with the direct wave (modeled via the Two-Ray Ground Reflection model, where path loss scales as $d^4$ past the crossover distance).
- **Fresnel Zone Obstructions:** If terrain or structures intrude into the 1st Fresnel zone, diffraction losses occur even if direct line-of-sight optical visibility exists.

---

## Example Calculation

**Scenario:** A terrestrial microwave link operating at $5.8\text{ GHz}$ ($5800\text{ MHz}$) across a distance of $15\text{ km}$.

1. **Calculate Wavelength:**
   $$\lambda = \frac{2.9979 \times 10^8\text{ m/s}}{5.8 \times 10^9\text{ Hz}} \approx 0.05169\text{ m} = 5.17\text{ cm}$$

2. **Apply FSPL Formula:**
   $$FSPL\text{ (dB)} = 32.45 + 20 \log_{10}(5800) + 20 \log_{10}(15)$$
   $$20 \log_{10}(5800) \approx 75.27\text{ dB}$$
   $$20 \log_{10}(15) \approx 23.52\text{ dB}$$
   $$FSPL\text{ (dB)} = 32.45 + 75.27 + 23.52 = 131.24\text{ dB}$$

---

## Reference Link

Online calculator tool:  
**[everything RF - Free Space Path Loss Calculator](https://www.everythingrf.com/rf-calculators/free-space-path-loss-calculator)**
