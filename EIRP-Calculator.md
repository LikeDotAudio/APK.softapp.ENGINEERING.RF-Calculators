# EIRP (Effective Isotropic Radiated Power) Calculator

## Overview

The **EIRP (Effective Isotropic Radiated Power) Calculator** computes the hypothetical power that an ideal isotropic antenna (radiating uniformly in all directions) would need to emit to achieve the same peak signal intensity observed in the direction of maximum antenna gain. EIRP is a fundamental metric in RF system engineering, wireless regulatory compliance, link budget calculations, and satellite communications.

The calculator also determines **ERP (Effective Radiated Power)**, which references radiation intensity to a half-wave dipole rather than an isotropic radiator.

---

## Formulas and Mathematical Derivations

```
  +-------------+      Cable & Connectors (Loss = L_c)      +---------------+
  | Transmitter |------------------------------------------>|    Antenna    |---> EIRP (Directional)
  | Power (P_t) |                                           | Gain (G_a dBi)|
  +-------------+                                           +---------------+
```

### 1. Logarithmic EIRP Calculation

When powers are expressed in decibels referenced to one milliwatt ($\text{dBm}$) or one watt ($\text{dBW}$):

$$\text{EIRP}_{(\text{dBm})} = P_t\,(\text{dBm}) - L_c\,(\text{dB}) + G_a\,(\text{dBi})$$

$$\text{EIRP}_{(\text{dBW})} = P_t\,(\text{dBW}) - L_c\,(\text{dB}) + G_a\,(\text{dBi})$$

Where:
- $P_t$: Transmitter output power delivered to the transmission line ($\text{dBm}$ or $\text{dBW}$)
- $L_c$: Total insertion loss between transmitter output and antenna input terminals ($\text{dB}$), including coaxial cable, waveguide, RF connectors, circulators, lightning surge arrestors, and bandpass filters
- $G_a$: Directional antenna gain relative to an isotropic radiator ($\text{dBi}$)

---

### 2. Linear Power Conversions

Linear power conversions to and from milliwatts and watts:

$$P\,(\text{dBm}) = 10 \log_{10}\left(\frac{P\,(\text{mW})}{1\text{ mW}}\right) = 10 \log_{10}(P\,(\text{W})) + 30$$

$$P\,(\text{W}) = 10^{\frac{P\,(\text{dBm}) - 30}{10}} = 10^{\frac{P\,(\text{dBW})}{10}}$$

Linear EIRP in Watts:

$$\text{EIRP}_{(\text{W})} = P_t\,(\text{W}) \times 10^{\frac{G_a\,(\text{dBi}) - L_c\,(\text{dB})}{10}}$$

---

### 3. Relation Between EIRP and ERP

Effective Radiated Power (ERP) references radiation to an ideal half-wave dipole ($G_{dipole} \approx 2.15\text{ dBi}$):

$$\text{ERP}_{(\text{dBm})} = \text{EIRP}_{(\text{dBm})} - 2.15\text{ dB}$$

$$\text{ERP}_{(\text{dBW})} = \text{EIRP}_{(\text{dBW})} - 2.15\text{ dB}$$

$$\text{ERP}_{(\text{W})} = \frac{\text{EIRP}_{(\text{W})}}{10^{2.15/10}} = \frac{\text{EIRP}_{(\text{W})}}{1.641} \approx 0.6094 \times \text{EIRP}_{(\text{W})}$$

If the antenna gain is specified in $\text{dBd}$ (decibels relative to dipole):

$$G_a\,(\text{dBi}) = G_a\,(\text{dBd}) + 2.15\text{ dB}$$

---

### 4. Far-Field Power Density from EIRP

At a line-of-sight distance $R$ in the far-field along the antenna's boresight:

$$S = \frac{\text{EIRP}_{(\text{W})}}{4 \pi R^2} \quad \left[\text{W/m}^2\right]$$

$$S = \frac{\text{EIRP}_{(\text{mW})}}{4 \pi R^2} = \frac{10^{\frac{\text{EIRP}_{(\text{dBm})}}{10}}}{4 \pi R^2} \quad \left[\text{mW/cm}^2\right] \quad (R\text{ in cm})$$

---

## Input Parameters

| Parameter | Symbol | Units | Description | Typical Value Range |
| :--- | :--- | :--- | :--- | :--- |
| **Transmitter Output Power** | $P_t$ | $\text{dBm}$, $\text{dBW}$, Watts ($\text{W}$) | RF power measured at the transmitter output port | $10\text{ dBm} - 60\text{ dBm}$ ($10\text{ mW} - 1\text{ kW}$) |
| **Cable & Connector Loss** | $L_c$ | Decibels ($\text{dB}$) | Total cumulative attenuation of jumpers, coax, and connectors | $0.2\text{ dB} - 10.0\text{ dB}$ |
| **Antenna Gain** | $G_a$ | $\text{dBi}$ (or $\text{dBd}$) | Peak antenna gain referenced to isotropic radiator | $0\text{ dBi} - 45\text{ dBi}$ |

---

## Output Parameters

| Parameter | Symbol | Units | Description |
| :--- | :--- | :--- | :--- |
| **EIRP (dBm)** | $\text{EIRP}_{(\text{dBm})}$ | $\text{dBm}$ | Equivalent isotropic radiated power referenced to $1\text{ mW}$ |
| **EIRP (dBW)** | $\text{EIRP}_{(\text{dBW})}$ | $\text{dBW}$ | Equivalent isotropic radiated power referenced to $1\text{ W}$ |
| **EIRP (Linear)** | $\text{EIRP}_{(\text{W})}$ | Watts ($\text{W}$), Kilowatts ($\text{kW}$) | Equivalent isotropic radiated power in absolute watts |
| **ERP (dBm)** | $\text{ERP}_{(\text{dBm})}$ | $\text{dBm}$ | Equivalent radiated power referenced to half-wave dipole |
| **ERP (Linear)** | $\text{ERP}_{(\text{W})}$ | Watts ($\text{W}$) | Equivalent radiated power referenced to half-wave dipole |

---

## Worked Calculation Example

### Scenario:
A $5.8\text{ GHz}$ outdoor point-to-point wireless bridge transmitter has:
- Transmitter output power: $P_t = +24.0\text{ dBm}$ ($250\text{ mW}$)
- Coaxial cable run ($10\text{ m}$ of LMR-400 + 2 connectors): $L_c = 2.3\text{ dB}$
- Directional grid dish antenna gain: $G_a = 23.0\text{ dBi}$

### Step-by-Step Calculation:
1. **EIRP in dBm:**
   $$\text{EIRP}_{(\text{dBm})} = 24.0\text{ dBm} - 2.3\text{ dB} + 23.0\text{ dBi} = 44.7\text{ dBm}$$

2. **EIRP in dBW:**
   $$\text{EIRP}_{(\text{dBW})} = 44.7\text{ dBm} - 30 = +14.7\text{ dBW}$$

3. **EIRP in Watts:**
   $$\text{EIRP}_{(\text{W})} = 10^{\frac{44.7 - 30}{10}} = 10^{1.47} \approx 29.51\text{ W}$$

4. **ERP in dBm and Watts:**
   $$\text{ERP}_{(\text{dBm})} = 44.7\text{ dBm} - 2.15\text{ dB} = 42.55\text{ dBm}$$
   $$\text{ERP}_{(\text{W})} = \frac{29.51\text{ W}}{1.641} \approx 17.98\text{ W}$$

5. **Power Density at $R = 20\text{ m}$:**
   $$S = \frac{29.51\text{ W}}{4 \pi (20\text{ m})^2} = \frac{29.51}{5026.5} \approx 0.00587\text{ W/m}^2 = 0.587\text{ \mu W/cm}^2$$

---

## Application Notes & RF Engineering Guidelines

> [!NOTE]
> **Regulatory EIRP Limits (FCC / ETSI):**
> - **FCC Part 15.247 ($2.4\text{ GHz}$ ISM):** Maximum conducted power is $30\text{ dBm}$ ($1\text{ W}$). Maximum directional gain without reduction is $6\text{ dBi}$, yielding an EIRP limit of $36\text{ dBm}$ ($4\text{ W}$) for Point-to-Multipoint (PtMP). For Point-to-Point (PtP) links in the $2.4\text{ GHz}$ band, the transmitter power must be reduced by $1\text{ dB}$ for every $3\text{ dB}$ antenna gain exceeds $6\text{ dBi}$.
> - **FCC Part 15.407 ($5.8\text{ GHz}$ UNII-3):** Fixed PtP systems allow unlimited antenna gain with up to $30\text{ dBm}$ conducted power ($1\text{ W}$), enabling high EIRPs ($> 53\text{ dBm}$) for long-range links.
> - **ETSI EN 300 328 (Europe):** Strictly enforces a hard ceiling of $20\text{ dBm}$ ($100\text{ mW}$) EIRP for $2.4\text{ GHz}$ and $23\text{ dBm}$ ($200\text{ mW}$) EIRP for $5.15-5.35\text{ GHz}$.

> [!TIP]
> **Link Budget Calculation Integration:**
> EIRP forms the left-hand side of the classic Friis transmission equation:
> $$P_r\,(\text{dBm}) = \text{EIRP}\,(\text{dBm}) - \text{FSPL}\,(\text{dB}) + G_{rx}\,(\text{dBi}) - L_{rx}\,(\text{dB})$$
> where $\text{FSPL} = 20\log_{10}(d) + 20\log_{10}(f) + 32.44$ is the Free Space Path Loss.

> [!WARNING]
> **RF Safety Compliance (MPE):**
> When working with high-gain antennas (parabolic dishes, horn antennas) and high-power transmitters (PA output $> 30\text{ dBm}$), calculate the minimum safe human clearance distance ($R_{safe}$) using the FCC general population MPE limit ($S_{limit} = 1.0\text{ mW/cm}^2$ for frequencies $> 1.5\text{ GHz}$):
> $$R_{safe} = \sqrt{\frac{\text{EIRP}_{(\text{mW})}}{4 \pi S_{limit}}}$$

---

## Reference

- [everything RF EIRP Calculator](https://www.everythingrf.com/rf-calculators/eirp-calculator)
