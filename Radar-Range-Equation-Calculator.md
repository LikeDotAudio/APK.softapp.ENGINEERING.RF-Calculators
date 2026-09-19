# Radar Range Equation Calculator

## Overview

The **Radar Range Equation** is the cornerstone mathematical model of radar systems engineering. It provides the quantitative link between transmitter parameters, antenna directivity, propagation wavelength, target scattering characteristics (Radar Cross Section, RCS), receiver sensitivity, and the maximum line-of-sight detection range of a primary monostatic radar.

A monostatic radar uses the same antenna (or collocated antennas) for both transmission and reception. Because electromagnetic energy must travel to the target and then re-radiate back to the receiver, the received echo power attenuates with the **fourth power of distance** ($1/R^4$), demanding substantial RF power and high antenna gains for long-distance target detection.

---

## Mathematical Formulations

### 1. Step-by-Step Derivation

1. **Power Density at Range $R$ from an Isotropic Source**:
   $$S_{\text{iso}} = \frac{P_t}{4\pi R^2}$$

2. **Power Density with Directive Antenna Gain $G$**:
   $$S_{\text{target}} = \frac{P_t \cdot G}{4\pi R^2}$$

3. **Power Intercepted and Re-radiated by Target (RCS $\sigma$)**:
   The target scatters energy isotropically with effective cross section $\sigma$:
   $$P_{\text{scattered}} = S_{\text{target}} \cdot \sigma = \frac{P_t \cdot G \cdot \sigma}{4\pi R^2}$$

4. **Power Density Returning to the Radar Antenna**:
   $$S_{\text{radar}} = \frac{P_{\text{scattered}}}{4\pi R^2} = \frac{P_t \cdot G \cdot \sigma}{(4\pi)^2 \cdot R^4}$$

5. **Power Captured by the Receiving Antenna ($A_e = \frac{G \lambda^2}{4\pi}$)**:
   $$P_r = S_{\text{radar}} \cdot A_e = \frac{P_t \cdot G \cdot \sigma}{(4\pi)^2 \cdot R^4} \cdot \left(\frac{G \cdot \lambda^2}{4\pi}\right) = \frac{P_t \cdot G^2 \cdot \lambda^2 \cdot \sigma}{(4\pi)^3 \cdot R^4}$$

### 2. Standard Maximum Detection Range Equation

Setting the received power $P_r$ equal to the minimum detectable signal ($S_{\text{min}}$) and solving for range $R$:

$$R_{\text{max}} = \left[ \frac{P_t \cdot G^2 \cdot \lambda^2 \cdot \sigma}{(4\pi)^3 \cdot S_{\text{min}}} \right]^{1/4}$$

Where:
- $R_{\text{max}}$ = Maximum detection range ($\text{m}$)
- $P_t$ = Peak transmitter power ($\text{W}$)
- $G$ = Antenna power gain (linear dimensionless ratio; $G = 10^{G_{\text{dBi}}/10}$)
- $\lambda$ = Free-space wavelength ($\text{m}$, where $\lambda = c / f$)
- $\sigma$ = Radar Cross Section of target ($\text{m}^2$)
- $S_{\text{min}}$ = Minimum detectable signal / receiver sensitivity threshold ($\text{W}$)
- $(4\pi)^3 \approx 1984.4017$

### 3. Formulation in Terms of Frequency ($f$)

Substituting $\lambda = \frac{c}{f}$:

$$R_{\text{max}} = \left[ \frac{P_t \cdot G^2 \cdot c^2 \cdot \sigma}{(4\pi)^3 \cdot f^2 \cdot S_{\text{min}}} \right]^{1/4}$$

### 4. Formulation in Terms of Effective Aperture ($A_e$)

$$R_{\text{max}} = \left[ \frac{P_t \cdot A_e^2 \cdot \sigma}{4\pi \cdot \lambda^2 \cdot S_{\text{min}}} \right]^{1/4} = \left[ \frac{P_t \cdot G \cdot A_e \cdot \sigma}{(4\pi)^2 \cdot S_{\text{min}}} \right]^{1/4}$$

### 5. Practical Form Accounting for System Losses ($L$)

Real-world installations suffer from RF plumbing, atmospheric, and signal processing losses ($L \ge 1$, linear):

$$R_{\text{max}} = \left[ \frac{P_t \cdot G^2 \cdot \lambda^2 \cdot \sigma}{(4\pi)^3 \cdot S_{\text{min}} \cdot L} \right]^{1/4}$$

### 6. Logarithmic (Decibel) Link Budget Form

$$40 \log_{10}(R_{\text{max}}) = P_{t\text{ (dBm)}} + 2 G_{\text{dBi}} + 20 \log_{10}(\lambda) + \sigma_{\text{dBsm}} - S_{\text{min (dBm)}} - 10 \log_{10}\left((4\pi)^3\right) - L_{\text{dB}}$$

Where $10 \log_{10}\left((4\pi)^3\right) \approx 32.98\text{ dB}$.

### 7. Receiver Sensitivity ($S_{\text{min}}$) Formulation

$$S_{\text{min}} = k \cdot T_0 \cdot B \cdot F_n \cdot (\text{SNR})_{\text{min}}$$

Where:
- $k = 1.380649 \times 10^{-23}\text{ J/K}$ (Boltzmann's constant)
- $T_0 = 290\text{ K}$ (Standard reference noise temperature)
- $B$ = Receiver noise equivalent bandwidth ($\text{Hz}$)
- $F_n$ = Receiver noise figure (linear ratio)
- $(\text{SNR})_{\text{min}}$ = Minimum signal-to-noise ratio required for reliable detection (linear)

---

## Input Parameters

| Parameter | Symbol | Standard Unit | Alternative Units | Description | Typical Range |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Transmitter Peak Power** | $P_t$ | $\text{kW}$ | $\text{W}$, $\text{MW}$, $\text{dBm}$ | Peak RF power at antenna terminals | $10\text{ W to }5\text{ MW}$ |
| **Antenna Gain** | $G$ | $\text{dBi}$ | Linear ratio | Gain of the monostatic antenna | $15\text{ to }48\text{ dBi}$ |
| **Operating Frequency** | $f$ | $\text{GHz}$ | $\text{MHz}$, $\text{Hz}$ | Radar RF carrier frequency | $1\text{ to }40\text{ GHz}$ |
| **Wavelength** *(alternative)* | $\lambda$ | $\text{m}$ | $\text{cm}$ | Carrier wavelength ($\lambda = c/f$) | $0.0075\text{ to }0.3\text{ m}$ |
| **Radar Cross Section (RCS)** | $\sigma$ | $\text{m}^2$ | $\text{dBsm}$ | Target backscattering cross-sectional area | $0.0001\text{ to }1000\text{ m}^2$ |
| **Minimum Detectable Signal** | $S_{\text{min}}$ | $\text{dBm}$ | $\text{W}$, $\text{pW}$, $\text{fW}$ | Receiver sensitivity threshold | $-80\text{ to }-130\text{ dBm}$ |
| **System Losses** *(optional)* | $L$ | $\text{dB}$ | Linear ratio | Plumbing, duplexer, radome, and beam losses | $2\text{ to }15\text{ dB}$ |

---

## Output Parameters

| Parameter | Symbol | Standard Unit | Alternative Units | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Maximum Range** | $R_{\text{max}}$ | $\text{km}$ | $\text{m}$, $\text{nmi}$, $\text{mi}$ | Maximum line-of-sight target detection range |
| **Received Power** *(at range $R$)* | $P_r$ | $\text{dBm}$ | $\text{W}$, $\text{pW}$ | Echo power arriving at receiver for a specified target range |
| **Two-Way Free Space Loss** | $L_{\text{path}}$ | $\text{dB}$ | - | Path loss factor $(4\pi R)^2 / \lambda^2$ squared |

---

## Example Calculation

### Scenario: X-Band Airborne Weather & Surface Search Radar
- **Peak Power ($P_t$)**: $50.0\text{ kW} = 50\,000\text{ W} = +76.99\text{ dBm}$
- **Antenna Gain ($G$)**: $34.0\text{ dBi} \implies G = 10^{34/10} = 2511.89$
- **Carrier Frequency ($f$)**: $9.375\text{ GHz}$ ($\lambda = \frac{2.99792 \times 10^8}{9.375 \times 10^9} = 0.031978\text{ m} \approx 3.20\text{ cm}$)
- **Target RCS ($\sigma$)**: $5.0\text{ m}^2$ ($+6.99\text{ dBsm}$, representative of a small boat or fighter)
- **Minimum Detectable Signal ($S_{\text{min}}$)**: $-105.0\text{ dBm} = 10^{(-105/10)} \times 10^{-3}\text{ W} = 3.1623 \times 10^{-14}\text{ W}$
- *(Assume ideal lossless condition $L=1$ for baseline comparison)*

#### Step 1: Compute the Numerator
$$\text{Num} = P_t \cdot G^2 \cdot \lambda^2 \cdot \sigma$$
$$\text{Num} = 50\,000 \times (2511.89)^2 \times (0.031978)^2 \times 5.0$$
$$G^2 = (2511.89)^2 \approx 6.30957 \times 10^6$$
$$\lambda^2 = (0.031978)^2 \approx 1.02258 \times 10^{-3}\text{ m}^2$$
$$\text{Num} \approx 50\,000 \times (6.30957 \times 10^6) \times (1.02258 \times 10^{-3}) \times 5.0 \approx 1.6130 \times 10^9\text{ W}\cdot\text{m}^4$$

#### Step 2: Compute the Denominator
$$\text{Den} = (4\pi)^3 \cdot S_{\text{min}} = 1984.4017 \times (3.1623 \times 10^{-14}\text{ W}) \approx 6.27527 \times 10^{-11}\text{ W}$$

#### Step 3: Compute $R_{\text{max}}^4$ and Take Fourth Root
$$\frac{\text{Num}}{\text{Den}} = \frac{1.6130 \times 10^9}{6.27527 \times 10^{-11}} \approx 2.5704 \times 10^{19}\text{ m}^4$$

$$R_{\text{max}} = (2.5704 \times 10^{19})^{0.25} \approx 71\,235\text{ m} \approx 71.24\text{ km}$$

In nautical miles:
$$R_{\text{max}} = \frac{71\,235\text{ m}}{1852\text{ m/nmi}} \approx 38.46\text{ nmi}$$

---

## Application & Engineering Notes

1. **The Severe Fourth-Power Law ($R^4$)**:
   Because $R_{\text{max}} \propto \sqrt[4]{P_t}$, expanding detection range is extremely resource-intensive:
   - Doubling the detection range ($2 \times R_{\text{max}}$) requires multiplying transmitter power by $2^4 = 16\times$ ($+12.04\text{ dB}$).
   - Increasing range by a factor of 10 requires a $10^4 = 10\,000\times$ ($+40\text{ dB}$) increase in power.
   - For this reason, antenna aperture/gain ($G^2$, contributing to the square root of range: $R \propto \sqrt{G}$) and receiver noise figure improvements provide much higher return on investment than raw transmitter wattage.

2. **RCS Fluctuations (Swerling Models)**:
   Real targets are complex electromagnetic scatterers composed of multiple interfering reflection centers. As aspect angles shift minutely during flight, the composite RCS fluctuates violently:
   - **Swerling Case 1 & 2**: Exponential probability density (Rayleigh amplitude), representative of targets with many equal independent scatterers (e.g., conventional aircraft).
   - **Swerling Case 3 & 4**: Four degrees of freedom Chi-square density, representative of targets with one dominant specular reflector plus multiple smaller scatterers.
   - Radar link budgets incorporate fluctuation loss margins ($2\text{ to }8\text{ dB}$) to guarantee high probabilities of detection ($P_d = 0.90\text{ or }0.99$).

3. **System Losses ($L$) Breakdown**:
   A realistic radar margin must account for:
   - **Plumbing / RF Feed Loss**: Waveguide attenuation, circulator, rotary joints ($1\text{ to }3\text{ dB}$).
   - **Radome Loss**: Transmission attenuation through protective radome ($0.5\text{ to }1.5\text{ dB}$ round-trip).
   - **Beam Shape Loss**: Scan modulation as antenna sweeps past the target ($1.6\text{ dB}$ for fan beam).
   - **Collapsing Loss & CFAR Processing Loss**: Post-detection integration overhead ($1\text{ to }3\text{ dB}$).
   - **Atmospheric Attenuation**: Oxygen and water vapor absorption (particularly critical in X, Ku, and Ka bands).

4. **Bistatic Radar Variant**:
   If the transmitter and receiver are separated by a baseline distance with separate antennas ($G_t \ne G_r$ at ranges $R_t$ and $R_r$):
   $$(R_t \cdot R_r)^2 = \frac{P_t \cdot G_t \cdot G_r \cdot \lambda^2 \cdot \sigma_B}{(4\pi)^3 \cdot S_{\text{min}}}$$
   where $\sigma_B$ is the bistatic radar cross section.

---

## References

- Everything RF Calculator: [Radar Range Equation Calculator](https://www.everythingrf.com/rf-calculators/radar-range-equation-calculator)
- Skolnik, M. I. (2001). *Introduction to Radar Systems* (3rd ed., Chapter 2: The Radar Equation). McGraw-Hill.
- Blake, L. V. (1986). *Radar Range-Performance Analysis*. Artech House.
- IEEE Std 686-2017: *IEEE Standard for Radar Definitions*.
