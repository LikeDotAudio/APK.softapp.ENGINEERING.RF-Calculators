# Plane Wave Calculator

## Overview

The **Plane Wave Calculator** evaluates the field strengths and power characteristics of a uniform transverse electromagnetic (TEM) plane wave propagating through free space or an ideal lossless dielectric medium. Given any primary characteristic—such as power density ($P_d$ or $S$), electric field strength ($E$), magnetic field strength ($H$), or transmitter radiant power and distance—this calculator computes the corresponding field magnitudes.

In electromagnetic compatibility (EMC/EMI) compliance, RF human exposure assessments (radiation hazard / RADHAZ safety), antenna far-field range metrology, and radar receiver frontend protection, converting between field strengths ($V/m$, $A/m$) and power density ($W/m^2$, $mW/cm^2$) is essential.

---

## Formulas & Mathematical Derivation

### 1. The TEM Plane Wave Characteristics

In an unbounded, source-free, isotropic, homogeneous medium, Maxwell's equations yield transverse electromagnetic (TEM) waves where the electric field vector $\vec{E}$ and magnetic field vector $\vec{H}$ are mutually orthogonal to each other and to the propagation direction vector $\vec{k}$:

$$\vec{S} = \vec{E} \times \vec{H}$$

The ratio of the electric field magnitude to the magnetic field magnitude is invariant and equals the **wave impedance (intrinsic impedance)** of the medium, denoted by $\eta$:

$$\eta = \frac{E}{H} = \sqrt{\frac{\mu}{\varepsilon}}$$

---

### 2. Free Space Intrinsic Impedance ($\eta_0$)

In a vacuum (and approximated to within 0.03% in dry air):
- Permittivity of free space: $\varepsilon_0 \approx 8.8541878128 \times 10^{-12}\text{ F/m}$
- Permeability of free space: $\mu_0 = 4\pi \times 10^{-7}\text{ H/m} \approx 1.25663706 \times 10^{-6}\text{ H/m}$

The characteristic impedance of free space is:

$$\eta_0 = \sqrt{\frac{\mu_0}{\varepsilon_0}} = \mu_0 \cdot c \approx 120\pi \approx 376.730313668\,\Omega \approx 377\,\Omega$$

For a general non-magnetic dielectric medium with relative permittivity $\varepsilon_r$:

$$\eta = \frac{\eta_0}{\sqrt{\varepsilon_r}} \approx \frac{377}{\sqrt{\varepsilon_r}}\,\Omega$$

---

### 3. Power Density ($P_d$ or $S$), E-Field, and H-Field Relations

The magnitude of the instantaneous Poynting vector averaged over a cycle gives the time-average power density $P_d$:

$$P_d = S = E \cdot H = \frac{E^2}{\eta_0} = H^2 \cdot \eta_0 \quad \left[\text{W/m}^2\right]$$

#### Solving for Electric Field ($E$):
$$E = \sqrt{P_d \cdot \eta_0} \approx \sqrt{376.73 \cdot P_d} \approx \sqrt{377 \cdot P_d} \quad \left[\text{V/m}\right]$$

In decibel microvolts per meter ($\text{dB}\mu\text{V/m}$):
$$E\text{ (dB}\mu\text{V/m)} = 20 \log_{10}(E\text{ [V/m]} \times 10^6) = 120 + 20 \log_{10}(E\text{ [V/m]})$$

#### Solving for Magnetic Field ($H$):
$$H = \frac{E}{\eta_0} = \sqrt{\frac{P_d}{\eta_0}} \approx \sqrt{\frac{P_d}{376.73}} \quad \left[\text{A/m}\right]$$

In decibel microamperes per meter ($\text{dB}\mu\text{A/m}$):
$$H\text{ (dB}\mu\text{A/m)} = 20 \log_{10}(H\text{ [A/m]} \times 10^6) = 120 + 20 \log_{10}(H\text{ [A/m]})$$

#### Magnetic Flux Density ($B$):
$$B = \mu_0 \cdot H = \frac{E}{c} \quad \left[\text{Tesla, T}\right]$$

*(Conversion: $1\text{ Tesla} = 10^4\text{ Gauss} = 10^7\text{ mG}$)*

---

### 4. Direct Calculation from Transmitter Power & Distance

If power density is derived from an RF transmitter radiating through an antenna with gain $G_t$ at a distance $d$ in the far-field:

$$P_d = \frac{\text{EIRP}}{4\pi d^2} = \frac{P_t \cdot G_t}{4\pi d^2} \quad \left[\text{W/m}^2\right]$$

Substituting $P_d$ into the E-field equation:

$$E = \sqrt{P_d \cdot \eta_0} = \sqrt{\frac{\text{EIRP}}{4\pi d^2} \cdot 120\pi} = \frac{\sqrt{30 \cdot \text{EIRP}}}{d} \quad \left[\text{V/m}\right]$$

Where:
- $\text{EIRP}$ is the Effective Isotropically Radiated Power in Watts ($P_t \times G_t$)
- $d$ is the distance from the antenna in meters
- If considering ground reflections (worst-case direct and reflected field in phase, doubling $E$), the field strength can reach:
  $$E_{\text{ground}} \approx \frac{2 \cdot \sqrt{30 \cdot \text{EIRP}}}{d} \approx \frac{\sqrt{120 \cdot \text{EIRP}}}{d}$$

---

### 5. Common Unit Conversions

Power density is frequently reported in milliwatts per square centimeter ($\text{mW/cm}^2$) for occupational safety and regulatory compliance:

$$1\text{ W/m}^2 = 0.1\text{ mW/cm}^2 = 100\text{ }\mu\text{W/cm}^2$$

$$1\text{ mW/cm}^2 = 10\text{ W/m}^2 = 10,000\text{ }\mu\text{W/cm}^2$$

$$P_d\text{ (mW/cm}^2\text{)} = \frac{\text{EIRP (Watts)}}{40\pi d_{\text{m}}^2} = \frac{\text{EIRP (mW)}}{4\pi d_{\text{cm}}^2}$$

---

## Input Parameters

Depending on the operational mode of the calculation, inputs typically include either field values or source radiating parameters:

| Parameter | Symbol | Description | Standard Units | Common Alternative Units |
| :--- | :---: | :--- | :--- | :--- |
| **Power Density** | $P_d$ | Radiant flux passing perpendicular to unit area | $\text{W/m}^2$ | $\text{mW/cm}^2$, $\mu\text{W/cm}^2$, $\text{dBm/m}^2$ |
| **Electric Field** | $E$ | Root-mean-square (RMS) electric field intensity | $\text{V/m}$ | $\text{mV/m}$, $\mu\text{V/m}$, $\text{dB}\mu\text{V/m}$ |
| **Magnetic Field** | $H$ | Root-mean-square (RMS) magnetic field intensity | $\text{A/m}$ | $\text{mA/m}$, $\mu\text{A/m}$, $\text{dB}\mu\text{A/m}$ |
| **Transmitter Power** | $P_t$ | RF power fed to transmitting antenna | $\text{W}$ | $\text{mW}$, $\text{dBm}$, $\text{kW}$ |
| **Antenna Gain** | $G_t$ | Transmitting antenna gain | $\text{dBi}$ | Linear ratio, $\text{dBd}$ |
| **Observation Distance** | $d$ | Radial distance from antenna source | $\text{m}$ | $\text{cm}$, $\text{km}$, $\text{ft}$ |
| **Medium Impedance** | $\eta$ | Wave impedance of propagation medium | $\Omega$ | $377\,\Omega$ (default for free space) |

---

## Output Parameters

| Parameter | Symbol | Description | Standard Units |
| :--- | :---: | :--- | :--- |
| **Electric Field Intensity** | $E$ | RMS electric field magnitude | $\text{V/m}$, $\text{dB}\mu\text{V/m}$ |
| **Magnetic Field Intensity** | $H$ | RMS magnetic field magnitude | $\text{A/m}$, $\text{dB}\mu\text{A/m}$ |
| **Power Density** | $P_d$ | Time-average Poynting vector magnitude | $\text{W/m}^2$, $\text{mW/cm}^2$ |
| **Magnetic Flux Density** | $B$ | Magnetic induction field | $\text{Tesla (T)}$, $\mu\text{T}$, $\text{Gauss (G)}$, $\text{mG}$ |

---

## Usage & Application Notes

### 1. Validity Boundary: Far-Field (Fraunhofer) Condition
The simple relationship $E/H = \eta_0 = 377\,\Omega$ holds **strictly in the far-field (radiation) region**. The space surrounding any radiating source is divided into three distinct zones:
1. **Reactive Near-Field ($d < 0.62 \sqrt{D^3/\lambda}$ or $d < \lambda / 2\pi$):** Energy is stored inductively or capacitively. The wave impedance varies wildly from zero to many thousands of ohms depending on whether the source is a magnetic loop ($H \gg E$, low impedance) or an electric dipole ($E \gg H$, high impedance).
2. **Radiating Near-Field (Fresnel Region):** Radiation fields predominate, but antenna pattern varies with distance; wavefront is spherical/complex.
3. **Far-Field (Fraunhofer Region, $d \ge 2 D^2 / \lambda$):** The wavefront curvature approaches a planar surface locally, $E$ and $H$ oscillate in time phase and space quadrature, and the wave impedance settles definitively to $\eta_0 \approx 377\,\Omega$.

> [!CAUTION]
> Using plane-wave formulas within the reactive near-field of an antenna will produce severe errors in estimated RF exposure levels or compliance shielding calculations.

### 2. EMC / EMI Radiated Emissions Testing
Compliance standards such as **FCC Part 15**, **CISPR 32**, and **MIL-STD-461** set radiated emission limits in $\text{dB}\mu\text{V/m}$ measured at calibrated distances (e.g., $3\text{ m}$, $10\text{ m}$, or $30\text{ m}$).
- Example: A Class B residential limit of $40\text{ dB}\mu\text{V/m}$ corresponds to:
  $$E = 10^{\frac{40 - 120}{20}} = 10^{-4}\text{ V/m} = 100\text{ }\mu\text{V/m}$$
  $$P_d = \frac{(10^{-4})^2}{377} \approx 2.65 \times 10^{-11}\text{ W/m}^2 = 2.65 \times 10^{-14}\text{ mW/cm}^2$$

### 3. Human Exposure & Safety Standards (MPE / SAR)
Organizations such as **FCC (OET Bulletin 65)**, **IEEE C95.1**, and **ICNIRP** establish Maximum Permissible Exposure (MPE) limits for human exposure to RF electromagnetic fields:
- At cellular frequencies ($300\text{ MHz} - 1500\text{ MHz}$), typical general population MPE limits scale as $f/1500\text{ mW/cm}^2$.
- Above $1500\text{ MHz}$ to $100\text{ GHz}$, the general public MPE limit is commonly fixed at **$1.0\text{ mW/cm}^2$** ($10\text{ W/m}^2$).
- For $P_d = 10\text{ W/m}^2$:
  $$E = \sqrt{10 \times 377} \approx 61.4\text{ V/m}$$
  $$H = \frac{61.4}{377} \approx 0.163\text{ A/m}$$

---

## Example Calculation

**Scenario:** An FM radio broadcast station operates at $100\text{ MHz}$ with an Effective Radiated Power ($\text{ERP}$) of $50\text{ kW}$ ($50,000\text{ W}$). Determine the power density, electric field strength, and magnetic field strength at a public observation point $500\text{ meters}$ away in free space.

1. **Convert ERP to EIRP:**
   $$\text{EIRP} = 1.64 \times \text{ERP} \approx 1.6406 \times 50,000\text{ W} = 82,030\text{ W}$$
   *(Since a dipole has gain $2.15\text{ dBi} = 1.6406\text{ linear}$)*

2. **Calculate Power Density ($P_d$):**
   $$P_d = \frac{\text{EIRP}}{4\pi d^2} = \frac{82,030}{4\pi (500)^2} = \frac{82,030}{3,141,592.65} \approx 0.02611\text{ W/m}^2$$
   $$P_d\text{ (mW/cm}^2\text{)} = \frac{0.02611}{10} \approx 0.00261\text{ mW/cm}^2$$

3. **Calculate Electric Field Strength ($E$):**
   $$E = \sqrt{P_d \cdot \eta_0} = \sqrt{0.02611 \times 376.73} = \sqrt{9.836} \approx 3.136\text{ V/m}$$
   Alternatively, using direct formula:
   $$E = \frac{\sqrt{30 \times 82,030}}{500} = \frac{\sqrt{2,460,900}}{500} = \frac{1568.725}{500} \approx 3.137\text{ V/m}$$

4. **Convert to $\text{dB}\mu\text{V/m}$:**
   $$E\text{ (dB}\mu\text{V/m)} = 120 + 20 \log_{10}(3.136) = 120 + 9.928 \approx 129.93\text{ dB}\mu\text{V/m}$$

5. **Calculate Magnetic Field Strength ($H$):**
   $$H = \frac{E}{\eta_0} = \frac{3.136\text{ V/m}}{376.73\,\Omega} \approx 0.008325\text{ A/m} = 8.325\text{ mA/m}$$

6. **Calculate Magnetic Flux Density ($B$):**
   $$B = \mu_0 \cdot H = (4\pi \times 10^{-7}) \times 0.008325 \approx 1.046 \times 10^{-8}\text{ Tesla} = 10.46\text{ nT} = 0.1046\text{ mG}$$

---

## Reference Link

Online calculator tool:  
**[everything RF - Plane Wave Calculator](https://www.everythingrf.com/rf-calculators/plane-wave-calculator)**
