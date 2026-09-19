# Specific Absorption Rate (SAR) Calculator

A comprehensive RF engineering and electromagnetic safety guide and calculator reference for determining the Specific Absorption Rate (SAR), internal electric field exposure, absorbed RF power density, and temperature elevation in biological tissues.

---

## 1. Overview & Physical Principles

**Specific Absorption Rate (SAR)** is the metric adopted worldwide by international regulatory and health organizations (FCC, ICNIRP, IEEE, IEC) to quantify the rate at which radio frequency (RF) electromagnetic energy is absorbed per unit mass by the human body.

When a biological body is exposed to near-field or far-field electromagnetic radiation (such as from mobile phones, body-worn transmitters, Wi-Fi antennas, or MRI radio-frequency coils):
1. The incident electric field penetrates the skin and induces internal electric fields ($E$) and conduction currents within lossy tissues.
2. Because living tissue is conductive (containing water and dissolved electrolytes), the induced currents dissipate electrical power as thermal heat through Joule heating.
3. SAR measures the spatial distribution of this localized heating.

---

## 2. Mathematical Formulas & Derivations

### Point / Differential SAR Formula
The fundamental electromagnetic definition of SAR at any localized point inside biological tissue is:

$$\text{SAR} = \frac{\sigma |E|^2}{\rho} = \frac{\sigma (E_x^2 + E_y^2 + E_z^2)}{\rho} \quad \left[\frac{\text{W}}{\text{kg}}\right]$$

Where:
- $\sigma$ = Tissue electrical conductivity at the exposure frequency ($\text{S/m}$)
- $E$ = Root-mean-square (RMS) magnitude of the internal electric field ($\text{V/m}$)
- $\rho$ = Mass density of the biological tissue ($\text{kg/m}^3$)

### Current Density Formulation ($J$)
Using Ohm's law in point form ($J = \sigma E$):

$$\text{SAR} = \frac{|J|^2}{\sigma \rho} \quad \left[\frac{\text{W}}{\text{kg}}\right]$$

Where $J$ is the induced conduction current density ($\text{A/m}^2$).

### Thermal / Calorimetric Definition
In the absence of heat diffusion, blood perfusion, and metabolic cooling (valid during the first few seconds of high-power RF exposure $t < 30\text{ s}$):

$$\text{SAR} = c \left.\frac{dT}{dt}\right|_{t=0} \quad \left[\frac{\text{W}}{\text{kg}}\right]$$

Where:
- $c$ = Specific heat capacity of the tissue ($\text{J}/(\text{kg}\cdot^\circ\text{C})$ or $\text{J}/(\text{kg}\cdot\text{K})$)
- $\frac{dT}{dt}$ = Initial rate of temperature rise ($^\circ\text{C/s}$)

### Volume Absorbed Power Density ($P_v$)
The volumetric RF power absorbed by the tissue:

$$P_v = \sigma |E|^2 = \rho \times \text{SAR} \quad \left[\frac{\text{W}}{\text{m}^3}\right]$$

### Surface Plane-Wave Incident Equivalent
For normal incidence of a plane wave with power density $S_{\text{inc}}\text{ (W/m}^2)$ on a semi-infinite tissue layer of skin depth $\delta$:

$$\text{SAR}_{\text{surface}} \approx \frac{2 S_{\text{inc}} (1 - |\Gamma|^2)}{\rho \delta} \quad \left[\frac{\text{W}}{\text{kg}}\right]$$

---

## 3. Parameter Specifications

### Input Parameters

| Parameter | Symbol | Unit Options | Typical Values | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Electric Field (RMS)** | $E$ | $\text{V/m}$ | $1.0 \dots 150.0\text{ V/m}$ | Internal RMS electric field in tissue |
| **Conductivity** | $\sigma$ | $\text{S/m}$ | $0.05 \dots 5.0\text{ S/m}$ | Tissue electrical conductivity at frequency |
| **Tissue Density** | $\rho$ | $\text{kg/m}^3$ or $\text{g/cm}^3$ | $1000 \dots 1100\text{ kg/m}^3$ | Mass density of the tissue volume |
| *or* **Current Density** | $J$ | $\text{A/m}^2$ or $\text{mA/cm}^2$ | $0.01 \dots 10.0\text{ A/m}^2$ | Induced current density inside tissue |
| *or* **Temp Rise Rate** | $\Delta T / \Delta t$ | $^\circ\text{C/s}$ or $\text{mK/min}$ | $0.001 \dots 0.1^\circ\text{C/s}$ | Measured initial temperature increase rate |
| **Specific Heat** | $c$ | $\text{J}/(\text{kg}\cdot^\circ\text{C})$ | $3500 \dots 3900$ | Thermal capacity of tissue (water $\approx 4184$) |

### Output Parameters

| Parameter | Symbol | Unit | Description | Derivation / Formula |
| :--- | :--- | :--- | :--- | :--- |
| **Point SAR** | $\text{SAR}$ | $\text{W/kg}$ | Specific energy absorption rate | $\sigma \|E\|^2 / \rho$ |
| **Mass Absorbed Power** | $\text{SAR}_{\text{mW/g}}$ | $\text{mW/g}$ | Numerically identical to $\text{W/kg}$ ($1\text{ W/kg} = 1\text{ mW/g}$) | Scale factor $1.0$ |
| **Volumetric Power** | $P_v$ | $\text{W/m}^3$ or $\text{mW/cm}^3$ | Power dissipation per cubic meter | $\sigma \|E\|^2 = \rho \cdot \text{SAR}$ |
| **Initial Heating Rate** | $dT/dt$ | $^\circ\text{C/min}$ | Projected short-term temperature drift | $(\text{SAR} / c) \times 60$ |

---

## 4. Dielectric Properties of Human Tissues Reference Table

*Values based on the Gabriel 4-Cole-Cole dispersion model adopted by IEEE 1528 / FCC standards:*

| Tissue Type | Mass Density $\rho$ ($\text{kg/m}^3$) | @ $450\text{ MHz}$ ($\sigma, \varepsilon_r$) | @ $900\text{ MHz}$ ($\sigma, \varepsilon_r$) | @ $1800\text{ MHz}$ ($\sigma, \varepsilon_r$) | @ $2450\text{ MHz}$ ($\sigma, \varepsilon_r$) | @ $5800\text{ MHz}$ ($\sigma, \varepsilon_r$) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Brain (Gray Matter)** | $1040$ | $0.78\text{ S/m}, 56.8$ | $0.94\text{ S/m}, 52.7$ | $1.34\text{ S/m}, 50.1$ | $1.80\text{ S/m}, 48.9$ | $4.96\text{ S/m}, 42.6$ |
| **Muscle** | $1040$ | $0.80\text{ S/m}, 56.9$ | $0.94\text{ S/m}, 55.0$ | $1.34\text{ S/m}, 53.5$ | $1.74\text{ S/m}, 52.7$ | $4.96\text{ S/m}, 48.5$ |
| **Skin (Dry)** | $1100$ | $0.66\text{ S/m}, 46.0$ | $0.87\text{ S/m}, 41.4$ | $1.18\text{ S/m}, 38.9$ | $1.46\text{ S/m}, 38.0$ | $3.72\text{ S/m}, 35.1$ |
| **Fat (Adipose)** | $920$ | $0.04\text{ S/m}, 5.6$ | $0.05\text{ S/m}, 5.5$ | $0.08\text{ S/m}, 5.3$ | $0.10\text{ S/m}, 5.3$ | $0.29\text{ S/m}, 5.0$ |
| **Cortical Bone** | $1850$ | $0.09\text{ S/m}, 13.1$ | $0.14\text{ S/m}, 12.5$ | $0.28\text{ S/m}, 11.8$ | $0.39\text{ S/m}, 11.4$ | $1.15\text{ S/m}, 9.7$ |

---

## 5. Application & Engineering Notes

### Regulatory Exposure Limits
SAR standards differentiate between localized exposure (hot spots) and whole-body exposure:

| Regulatory Body / Standard | Jurisdiction | 1g-Averaged Peak SAR | 10g-Averaged Peak SAR | Whole-Body Average |
| :--- | :--- | :--- | :--- | :--- |
| **FCC (Title 47 CFR Part 2)** | United States, Canada | **$1.6\text{ W/kg}$** (Head/Trunk) | $4.0\text{ W/kg}$ (Extremities) | $0.08\text{ W/kg}$ |
| **ICNIRP / EU / IEC 62209** | Europe, International | — | **$2.0\text{ W/kg}$** (Head/Trunk) | $0.08\text{ W/kg}$ |

*Note*: The FCC 1-gram volume cube represents $1\text{ cm}^3$ of tissue ($\approx 1\text{ g}$), whereas the European 10-gram contiguous volume cube represents $\approx 2.15\text{ cm}$ on a side. The 1g limit is substantially more stringent for localized near-field hot spots.

### Antenna Engineering for SAR Mitigation
In wireless devices (smartphones, smartwatches, wearable health sensors):
- **Distance**: The electric near-field ($E$) from a dipole or slot decays inversely with distance ($1/r^3$ in the reactive near-field). Increasing PCB-to-chassis separation by even $1\text{--}2\text{ mm}$ dramatically lowers SAR.
- **Ground Clearance & Current Distribution**: A major portion of RF radiation at lower bands ($< 1\text{ GHz}$) is emitted by RF currents running along the entire chassis/ground plane. Modifying feed locations and antenna ground cutouts prevents hot spots near the ear or fingers.
- **Dynamic Power Reduction**: Proximity sensors (capacitive touch or IR) detect when the device is adjacent to a human head/body, signaling the baseband processor to back off RF output power by $3\text{ to }6\text{ dB}$ to ensure regulatory compliance.

---

## 6. Reference

- **everything RF Calculator**: [everythingrf.com/rf-calculators/sar-calculator](https://www.everythingrf.com/rf-calculators/sar-calculator)
