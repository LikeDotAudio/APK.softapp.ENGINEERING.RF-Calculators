# RF Link Budget Calculator

## Overview

The **RF Link Budget Calculator** provides a rigorous, end-to-end accounting of all gains and losses encountered by a radio frequency signal as it travels from the transmitter's power amplifier output stage, through transmission lines and antennas, across the physical propagation medium, and through the receiving antenna and feed network into the receiver detector.

Link budget analysis is a primary discipline in telecommunications, aerospace, satellite, and broadcast engineering. It determines the received power level, compares it against the receiver's thermal noise floor and demodulation threshold (sensitivity), and calculates key metrics such as **Fade Margin**, **System Gain**, and **Maximum Allowable Path Loss (MAPL)** to guarantee the desired link availability and Quality of Service (QoS).

---

## Formulas & Mathematical Derivation

```
[Transmitter: Pt] 
      │
   (-Lt: Tx Line/Jumper Loss)
      ▼
[Tx Antenna: +Gt] ──(EIRP)──► [Propagation Path: -FSPL - Lm] ──► [Rx Antenna: +Gr]
                                                                        │
                                                             (-Lr: Rx Line/Jumper Loss)
                                                                        ▼
                                                             [Receiver Input: Pr]
                                                                        │
                                                             (Receiver Sensitivity: Si)
                                                                        ▼
                                                             [Fade Margin: Pr - Si]
```

### 1. Primary Received Power Equation

The net power received at the demodulator or low-noise amplifier input of the receiver is:

$$P_r\text{ (dBm)} = P_t\text{ (dBm)} - L_t\text{ (dB)} + G_t\text{ (dBi)} - FSPL\text{ (dB)} - L_m\text{ (dB)} + G_r\text{ (dBi)} - L_r\text{ (dB)}$$

Where:
- $P_r$: Received power at the receiver terminal ($\text{dBm}$)
- $P_t$: Transmitter output power ($\text{dBm}$)
- $L_t$: Transmitter system losses (cables, connectors, duplexers, circulators, filters) ($\text{dB}$)
- $G_t$: Transmitting antenna gain ($\text{dBi}$)
- $FSPL$: Free-Space Path Loss ($\text{dB}$)
- $L_m$: Miscellaneous propagation and environmental losses ($\text{dB}$)
- $G_r$: Receiving antenna gain ($\text{dBi}$)
- $L_r$: Receiver system losses (cables, connectors, pre-selectors) ($\text{dB}$)

---

### 2. Effective Isotropically Radiated Power (EIRP)

The effective power beamed into free space relative to an isotropic radiator:

$$\text{EIRP (dBm)} = P_t\text{ (dBm)} - L_t\text{ (dB)} + G_t\text{ (dBi)}$$

In linear units:

$$\text{EIRP (W)} = 10^{\frac{\text{EIRP (dBm)} - 30}{10}}$$

Effective Radiated Power relative to a half-wave dipole ($\text{ERP}$):

$$\text{ERP (dBm)} = \text{EIRP (dBm)} - 2.15\text{ dB}$$

---

### 3. Total Path Attenuation ($L_{\text{path}}$)

$$L_{\text{path}}\text{ (dB)} = FSPL\text{ (dB)} + L_m\text{ (dB)}$$

Where miscellaneous losses $L_m$ represent the summation of distinct physical mechanisms:

$$L_m = L_{\text{atm}} + L_{\text{rain}} + L_{\text{pol}} + L_{\text{pointing}} + L_{\text{foliage}} + L_{\text{diffraction}}$$

---

### 4. Receiver Sensitivity & Thermal Noise Floor

Receiver sensitivity ($S_i$ or $P_{\text{rx,min}}$) represents the minimum RF input power required to achieve a specified Bit Error Rate (BER) or Signal-to-Noise Ratio ($\text{SNR}$):

$$S_i\text{ (dBm)} = N_0\text{ (dBm/Hz)} + 10 \log_{10}(B) + NF\text{ (dB)} + \text{SNR}_{\text{min}}\text{ (dB)}$$

Where:
- $N_0$: Thermal noise power spectral density at reference temperature $T_0 = 290\text{ K}$:
  $$N_0 = 10 \log_{10}(k \cdot T_0 \times 10^3) \approx -173.98\text{ dBm/Hz} \approx -174\text{ dBm/Hz}$$
  ($k = 1.380649 \times 10^{-23}\text{ J/K}$ is Boltzmann's constant)
- $B$: Receiver equivalent noise bandwidth ($\text{Hz}$)
- $NF$: Receiver noise figure ($\text{dB}$)
- $\text{SNR}_{\text{min}}$: Minimum carrier-to-noise or signal-to-noise ratio required by the modulation/demodulation scheme ($\text{dB}$)

---

### 5. Fade Margin (Link Margin)

The **Fade Margin** (or link margin) quantifies the safety buffer available before signal fading drops the received power below the operational demodulation threshold:

$$\text{Fade Margin (dB)} = P_r\text{ (dBm)} - S_i\text{ (dBm)}$$

- $\text{Fade Margin} > 0\text{ dB}$: Link is functional.
- $\text{Fade Margin} = 0\text{ dB}$: Threshold condition (any adverse fade causes link dropout).
- $\text{Fade Margin} < 0\text{ dB}$: Link failure (outage condition).

---

### 6. System Gain & Maximum Allowable Path Loss (MAPL)

**System Gain ($G_{\text{sys}}$)** defines the total dynamic range between transmitter output power and receiver sensitivity:

$$G_{\text{sys}}\text{ (dB)} = P_t\text{ (dBm)} - S_i\text{ (dBm)}$$

**Maximum Allowable Path Loss ($\text{MAPL}$)** defines the maximum permissible propagation attenuation that still maintains a required design fade margin ($FM_{\text{req}}$):

$$\text{MAPL (dB)} = P_t - L_t + G_t + G_r - L_r - S_i - FM_{\text{req}}$$

---

## Input Parameters

| Parameter | Symbol | Description | Standard Units | Typical Range |
| :--- | :---: | :--- | :--- | :--- |
| **Transmitter Power** | $P_t$ | RF power produced by transmitter power amplifier | $\text{dBm}$, $\text{W}$ | $0\text{ dBm}$ ($1\text{ mW}$) to $+60\text{ dBm}$ ($1\text{ kW}$) |
| **Tx Losses** | $L_t$ | Total insertion loss of Tx cables, connectors, duplexers | $\text{dB}$ | $0.5\text{ dB}$ to $6.0\text{ dB}$ |
| **Tx Antenna Gain** | $G_t$ | Boresight gain of transmitting antenna | $\text{dBi}$ | $0\text{ dBi}$ to $50\text{ dBi}$ |
| **Path Distance** | $d$ | Line-of-sight distance between antennas | $\text{km}$, $\text{mi}$ | $0.1\text{ km}$ to $40,000\text{ km}$ |
| **Operating Frequency** | $f$ | Carrier frequency of RF signal | $\text{MHz}$, $\text{GHz}$ | $100\text{ MHz}$ to $100\text{ GHz}$ |
| **Rx Antenna Gain** | $G_r$ | Boresight gain of receiving antenna | $\text{dBi}$ | $0\text{ dBi}$ to $50\text{ dBi}$ |
| **Rx Losses** | $L_r$ | Total insertion loss of Rx cables, connectors, splitters | $\text{dB}$ | $0.5\text{ dB}$ to $6.0\text{ dB}$ |
| **Misc Losses** | $L_m$ | Atmospheric, rain, polarization, and pointing losses | $\text{dB}$ | $0\text{ dB}$ to $40\text{ dB}$ |
| **Receiver Sensitivity** | $S_i$ | Minimum signal level required for acceptable BER | $\text{dBm}$ | $-70\text{ dBm}$ to $-125\text{ dBm}$ |
| **Channel Bandwidth** *(Optional)* | $B$ | Receiver noise bandwidth | $\text{kHz}$, $\text{MHz}$ | $10\text{ kHz}$ to $100\text{ MHz}$ |
| **Receiver Noise Figure** *(Optional)* | $NF$ | Noise figure of the receiver frontend | $\text{dB}$ | $1.5\text{ dB}$ to $10\text{ dB}$ |
| **Required SNR** *(Optional)* | $\text{SNR}_{\text{min}}$ | Demodulation threshold for target scheme | $\text{dB}$ | $3\text{ dB}$ (BPSK) to $30\text{ dB}$ (1024-QAM) |

---

## Output Parameters

| Parameter | Symbol | Description | Standard Units |
| :--- | :---: | :--- | :--- |
| **Received Power** | $P_r$ | Power level arriving at receiver demodulator port | $\text{dBm}$, $\text{dBW}$, $\text{pW}$ |
| **Fade Margin** | $FM$ | Available signal headroom above receiver threshold | $\text{dB}$ |
| **EIRP** | $\text{EIRP}$ | Effective Isotropically Radiated Power | $\text{dBm}$, $\text{W}$ |
| **Free-Space Path Loss** | $FSPL$ | Geometric spherical divergence loss | $\text{dB}$ |
| **Total Path Loss** | $L_{\text{path}}$ | Sum of FSPL and environmental losses ($FSPL + L_m$) | $\text{dB}$ |
| **System Gain** | $G_{\text{sys}}$ | Total dynamic range ($P_t - S_i$) | $\text{dB}$ |
| **Thermal Noise Floor** | $N$ | Total integrated thermal noise power ($kTB \cdot NF$) | $\text{dBm}$ |

---

## Usage & Application Notes

### 1. Target Fade Margin Guidelines
Designing for zero fade margin guarantees immediate dropped connections during weather fluctuations or multipath nulls. Professional engineering criteria require:
- **Non-Critical Line-of-Sight Links (< 2 km):** $10\text{ dB}$ to $15\text{ dB}$ fade margin.
- **Enterprise Wireless & Cellular Backhaul:** $20\text{ dB}$ to $25\text{ dB}$ fade margin (targeting 99.9% to 99.99% availability).
- **Mission-Critical Microwave Links (ITU-R P.530):** $30\text{ dB}$ to $40\text{ dB}$ fade margin (accommodating deep multipath fading and torrential rain events to achieve 99.999% "five-nines" uptime).
- **Satellite Earth Stations:** Clear-sky margin sized specifically to the localized rain rate distribution ($R_{0.01}$) for the geographic ITU rain zone.

### 2. Breakdown of Miscellaneous Losses ($L_m$)
- **Atmospheric Gas Attenuation ($L_{\text{atm}}$):** At microwave and millimeter-wave frequencies, water vapor ($22.2\text{ GHz}$) and oxygen ($60\text{ GHz}$) introduce constant specific attenuation ($\text{dB/km}$).
- **Rain Fade ($L_{\text{rain}}$):** Calculated using ITU-R P.838 coefficients: $A = k R^\alpha \text{ [dB/km]}$.
- **Antenna Pointing & Tracking Misalignment ($L_{\text{point}}$):** Wind sway on towers can deflect narrow-beam parabolic antennas ($0.5^\circ$ to $2^\circ$ half-power beamwidth), resulting in $1\text{ dB}$ to $6\text{ dB}$ pointing loss.
- **Polarization Mismatch ($L_{\text{pol}}$):** Faraday rotation in the ionosphere (for UHF space links) or antenna cross-polarization misalignment typically contributes $0.5\text{ dB}$ to $3\text{ dB}$.
- **Radome Loss:** Water films, snow accumulation, or hydrophobic coating degradation on antenna radomes can add $1\text{ dB}$ to $5\text{ dB}$.

---

## Example Calculation

**Scenario:** An 11 GHz digital microwave backhaul link over a distance of $20\text{ km}$ delivering a $50\text{ MHz}$ QPSK channel.

### System Specifications:
- Transmit Power ($P_t$): $+27\text{ dBm}$ ($500\text{ mW}$)
- Tx Cable/Jumper Loss ($L_t$): $1.5\text{ dB}$
- Tx Antenna Gain ($G_t$): $+38.5\text{ dBi}$ ($0.9\text{ m}$ parabolic dish)
- Path Distance ($d$): $20\text{ km}$
- Carrier Frequency ($f$): $11.0\text{ GHz}$ ($11,000\text{ MHz}$)
- Rx Antenna Gain ($G_r$): $+38.5\text{ dBi}$
- Rx Cable/Jumper Loss ($L_r$): $1.5\text{ dB}$
- Atmospheric/Misc Loss ($L_m$): $2.0\text{ dB}$
- Channel Bandwidth ($B$): $50\text{ MHz}$ ($5 \times 10^7\text{ Hz}$)
- Rx Noise Figure ($NF$): $4.0\text{ dB}$
- Required Demodulator SNR: $10.0\text{ dB}$

### Step-by-Step Calculation:

1. **Calculate FSPL:**
   $$FSPL = 92.45 + 20 \log_{10}(11.0) + 20 \log_{10}(20.0)$$
   $$FSPL = 92.45 + 20.83 + 26.02 = 139.30\text{ dB}$$

2. **Calculate EIRP:**
   $$\text{EIRP} = P_t - L_t + G_t = 27.0 - 1.5 + 38.5 = +64.0\text{ dBm}$$

3. **Calculate Received Power ($P_r$):**
   $$P_r = \text{EIRP} - FSPL - L_m + G_r - L_r$$
   $$P_r = 64.0 - 139.30 - 2.0 + 38.5 - 1.5 = -40.30\text{ dBm}$$

4. **Calculate Thermal Noise Floor & Receiver Sensitivity ($S_i$):**
   $$\text{Noise Bandwidth Contribution} = 10 \log_{10}(5 \times 10^7) = 76.99\text{ dB}\cdot\text{Hz}$$
   $$\text{Noise Floor (N)} = -174 + 76.99 + 4.0 = -93.01\text{ dBm}$$
   $$\text{Sensitivity } (S_i) = N + \text{SNR}_{\text{min}} = -93.01 + 10.0 = -83.01\text{ dBm}$$

5. **Calculate Fade Margin:**
   $$\text{Fade Margin} = P_r - S_i = -40.30\text{ dBm} - (-83.01\text{ dBm}) = +42.71\text{ dB}$$

6. **Calculate System Gain:**
   $$G_{\text{sys}} = P_t - S_i = 27.0\text{ dBm} - (-83.01\text{ dBm}) = 110.01\text{ dB}$$

**Result Summary:** With a fade margin of $+42.71\text{ dB}$, this backhaul link easily accommodates intense precipitation events and meets carrier-grade availability (> 99.999%).

---

## Reference Link

Online calculator tool:  
**[everything RF - Link Budget Calculator](https://www.everythingrf.com/rf-calculators/link-budget-calculator)**
