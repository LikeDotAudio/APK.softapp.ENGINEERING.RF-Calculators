# Time Domain Reflectometry (TDR) Calculator

A comprehensive RF engineering guide and calculator reference for analyzing transmission line impedance discontinuities, cable faults, propagation velocity, velocity factor ($VF$), reflection coefficients ($\Gamma$), and spatial resolution using Time Domain Reflectometry (TDR).

---

## 1. Overview & Physical Principles

**Time Domain Reflectometry (TDR)** is an RF and microwave diagnostic technique that operates on the same physical principle as radar, but along a guided transmission medium. 

A high-speed voltage step or pulse with a fast rise time ($t_{\text{rise}}$) is injected into a transmission line (such as a coaxial cable, twisted pair, or PCB stripline/microstrip trace):
1. The incident pulse propagates down the line at the medium's phase velocity ($v$).
2. Whenever the traveling wave encounters an **impedance discontinuity** (an open circuit, short circuit, pinched cable, water ingress, connector transition, or capacitive/inductive parasitic stub), a portion of the wave reflects back toward the source.
3. The TDR instrument measures the **round-trip transit time ($t$)** and the **amplitude/shape of the reflected wave ($V_{\text{refl}}$)**, enabling precise localization of the fault and characterization of the discontinuity's complex impedance.

---

## 2. Mathematical Formulas & Derivations

### Distance to Fault ($d$)
Because the electrical pulse must travel to the discontinuity and back to the detector, the one-way physical distance is half the total traveled distance:

$$d = \frac{v \times t}{2} = \frac{(c \cdot VF) \times t}{2} = \frac{c \times t}{2 \sqrt{\varepsilon_r}}$$

Where:
- $d$ = One-way physical distance to the fault ($\text{meters}$ or $\text{feet}$)
- $t$ = Measured two-way (round-trip) transit time ($\text{seconds}$ or $\text{nanoseconds}$)
- $v$ = Velocity of propagation in the transmission line ($\text{m/s}$)
- $c = 2.9979 \times 10^8\text{ m/s} \approx 3.0 \times 10^8\text{ m/s}$ ($9.8357 \times 10^8\text{ ft/s}$)
- $VF$ = Velocity Factor of the cable dielectric ($0 < VF \le 1.0$)
- $\varepsilon_r$ (or $\varepsilon_{\text{eff}}$) = Relative permittivity (dielectric constant) of the cable insulation

### Velocity Factor ($VF$) & Propagation Velocity ($v$)
$$v = \frac{c}{\sqrt{\varepsilon_r}}$$

$$VF = \frac{v}{c} = \frac{1}{\sqrt{\varepsilon_r}}$$

$$\varepsilon_r = \frac{1}{VF^2}$$

### Reflection Coefficient ($\Gamma$) & Fault Impedance ($Z_{\text{fault}}$)
From the recorded step-response voltages:

$$\Gamma = \frac{V_{\text{refl}}}{V_{\text{inc}}} = \frac{V_{\text{total}} - V_{\text{inc}}}{V_{\text{inc}}}$$

Solving for the load or fault impedance:
$$Z_{\text{fault}} = Z_0 \left(\frac{1 + \Gamma}{1 - \Gamma}\right) = Z_0 \left(\frac{V_{\text{inc}} + V_{\text{refl}}}{V_{\text{inc}} - V_{\text{refl}}}\right)$$

#### Characteristic Waveform Signatures:
- **Matched Load ($Z_{\text{fault}} = Z_0$)**: $\Gamma = 0 \implies V_{\text{refl}} = 0$ (Flat line at $V_{\text{inc}}$)
- **Open Circuit ($Z_{\text{fault}} = \infty$)**: $\Gamma = +1 \implies V_{\text{refl}} = +V_{\text{inc}}$ (Voltage steps up to $2 V_{\text{inc}}$)
- **Short Circuit ($Z_{\text{fault}} = 0$)**: $\Gamma = -1 \implies V_{\text{refl}} = -V_{\text{inc}}$ (Voltage steps down to $0\text{ V}$)
- **Capacitive Discontinuity**: Exponential downward dip recovering toward baseline
- **Inductive Discontinuity**: Sharp upward inductive spike recovering toward baseline

---

### Spatial Resolution ($\Delta d_{\min}$)
The minimum physical distance separating two adjacent discontinuities such that they appear as distinct reflections rather than merging into a single anomaly:

$$\Delta d_{\min} \approx \frac{v \times t_{\text{rise}}}{2} = \frac{c \cdot VF \times t_{\text{rise}}}{2}$$

Where $t_{\text{rise}}$ is the $10\%\text{ to }90\%$ rise time of the injected step pulse.

---

## 3. Parameter Specifications

### Input Parameters

| Parameter | Symbol | Unit Options | Typical Values | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Round-Trip Delay** | $t$ | $\text{ps, ns, }\mu\text{s}$ | $1.0\text{ ns} \dots 5.0\text{ }\mu\text{s}$ | Two-way transit time to reflection |
| **Velocity Factor** | $VF$ | dimensionless ($0\dots 1$) | $0.66 \dots 0.88$ | Ratio of line wave speed to $c$ |
| *or* **Dielectric Constant**| $\varepsilon_r$ | dimensionless | $1.0 \dots 4.5$ | Relative permittivity of insulator |
| **Incident Step** | $V_{\text{inc}}$ | $\text{mV}$ or $\text{V}$ | $200\text{ mV} \dots 5.0\text{ V}$ | Voltage amplitude of launched step |
| **Reflected Step** | $V_{\text{refl}}$ | $\text{mV}$ or $\text{V}$ | $-V_{\text{inc}} \dots +V_{\text{inc}}$ | Voltage amplitude of returning step |
| **System Impedance** | $Z_0$ | $\Omega$ | $50.0, 75.0\,\Omega$ | Cable nominal characteristic impedance |
| **Pulse Rise Time** | $t_{\text{rise}}$ | $\text{ps}$ or $\text{ns}$ | $20\text{ ps} \dots 1.0\text{ ns}$ | Step generator $10\%\dots 90\%$ transition time |

### Output Parameters

| Parameter | Symbol | Unit | Description | Derivation / Formula |
| :--- | :--- | :--- | :--- | :--- |
| **Distance to Fault** | $d$ | $\text{meters}$ & $\text{feet}$ | Physical distance from instrument to fault | $\frac{c \cdot VF \times t}{2}$ |
| **Wave Velocity** | $v$ | $\text{m/s}$ or $\text{mm/ps}$ | Signal speed within the dielectric medium | $c \times VF$ |
| **Reflection Coeff.** | $\Gamma$ | dimensionless | Voltage reflection fraction | $V_{\text{refl}} / V_{\text{inc}}$ |
| **Fault Impedance** | $Z_{\text{fault}}$ | $\Omega$ | Instantaneous impedance at discontinuity | $Z_0 (1 + \Gamma)/(1 - \Gamma)$ |
| **Spatial Resolution** | $\Delta d_{\min}$ | $\text{mm, cm, in}$ | Minimum resolvable fault spacing | $\frac{v \times t_{\text{rise}}}{2}$ |

---

## 4. Common Transmission Line Velocity Factor Reference Table

| Cable / Medium Type | Dielectric Material | Dielectric Constant ($\varepsilon_r$) | Velocity Factor ($VF$) | Propagation Speed ($v$) | Delay per Meter |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Air Line (Precision Coax)**| Air | $1.00$ | **$1.000$** ($100\%$) | $300{,}000\text{ km/s}$ | $3.336\text{ ns/m}$ |
| **Microcell Foam (LMR-400)** | Gas-injected PE foam | $1.30\dots 1.35$ | **$0.85\dots 0.88$** | $255{,}000\text{ km/s}$ | $3.92\text{ ns/m}$ |
| **Semi-Rigid / RG-402** | Solid PTFE (Teflon) | $2.05\dots 2.10$ | **$0.695\dots 0.70$** | $208{,}000\text{ km/s}$ | $4.79\text{ ns/m}$ |
| **RG-58A/U, RG-213** | Solid Polyethylene (PE) | $2.25\dots 2.30$ | **$0.66$** ($66\%$) | $198{,}000\text{ km/s}$ | $5.05\text{ ns/m}$ |
| **RG-6 / RG-59 (CATV)** | Cellular Foam PE | $1.50\dots 1.60$ | **$0.82\dots 0.84$** | $246{,}000\text{ km/s}$ | $4.07\text{ ns/m}$ |
| **PCB Stripline (FR4)** | Epoxy Fiberglass | $4.2\dots 4.5$ | **$0.47\dots 0.49$** | $143{,}000\text{ km/s}$ | $7.00\text{ ns/m}$ |
| **PCB Microstrip (FR4)** | Mixed Air / FR4 | $\varepsilon_{\text{eff}} \approx 3.2$ | **$0.55\dots 0.58$** | $168{,}000\text{ km/s}$ | $5.95\text{ ns/m}$ |

---

## 5. Application & Engineering Notes

### High-Speed PCB Trace Characterization
- In modern multi-gigabit digital designs (PCIe Gen 5/6, DDR5, PAM4 Ethernet), TDR instruments equipped with sub-$20\text{ ps}$ rise times evaluate PCB trace impedance uniformity.
- A $20\text{ ps}$ rise time in an FR4 microstrip ($VF = 0.56$) yields a spatial resolution of:
  $$\Delta d_{\min} \approx \frac{(3.0 \times 10^8 \times 0.56) \times 20 \times 10^{-12}}{2} \approx 1.68\text{ mm}$$
  This allows engineers to pinpoint individual via transitions, AC coupling capacitor pads, and BGA package ball discontinuities.

### Frequency-Domain to Time-Domain Conversion (VNA FFT)
- Modern Vector Network Analyzers compute TDR responses by measuring broadband frequency-domain reflection data ($S_{11}$) across a span $\Delta F = F_{\max} - F_{\min}$ and computing the Inverse Fast Fourier Transform (IFFT).
- The maximum alias-free range is $R_{\max} = \frac{v}{2 \times \Delta f_{\text{step}}}$.
- The spatial resolution is inversely related to total frequency span: $\Delta d \approx \frac{v}{2 \Delta F}$.

### Multiple Reflection Masking
- When a cable suffers from multiple severe discontinuities in series, reflections bounce between adjacent faults, producing phantom echoes ("ghosts") at later transit times.
- Software de-embedding and dynamic time-warping algorithms are used to peel back successive reflections to recover the true underlying impedance profile.

---

## 6. Reference

- **everything RF Calculator**: [everythingrf.com/rf-calculators/tdr-calculator](https://www.everythingrf.com/rf-calculators/tdr-calculator)
