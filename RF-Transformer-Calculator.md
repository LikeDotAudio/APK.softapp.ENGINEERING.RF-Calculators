# RF Transformer Calculator

A comprehensive RF engineering guide and calculator reference for determining turns ratios, impedance transformation, voltage/current scaling, primary inductance requirements, and frequency boundaries for RF flux-coupled and transmission line transformers (baluns and ununs).

---

## 1. Overview & Physical Principles

An **RF transformer** is a magnetic or transmission-line coupling component utilized to match unequal source and load impedances, transition between balanced and unbalanced transmission circuits (baluns), provide DC galvanic isolation, or combine push-pull amplifier stages.

RF transformers operate via two primary mechanisms:
1. **Conventional Flux-Coupled Transformers**: Energy is transferred primarily through magnetic induction within a high-permeability ferrite or iron-powder toroidal core. These operate efficiently at low-to-medium frequencies (VLF to VHF, up to $\approx 100\text{ MHz}$).
2. **Transmission Line Transformers (TLTs)**: Winding wires form coupled transmission lines (e.g. twisted bifilar, trifilar, or coaxial pairs) wrapped around a ferrite core. Energy transfers primarily via dielectric wave propagation along the transmission lines, while the core acts as an RF choke to suppress common-mode shield currents. These achieve immense bandwidths spanning multiple octaves (e.g., $1\text{ MHz} \dots 2\text{ GHz}$).

---

## 2. Mathematical Formulas & Derivations

### Turns Ratio ($n$)
The turns ratio is defined as the ratio of secondary turns ($N_{\text{sec}}$) to primary turns ($N_{\text{pri}}$):

$$n = \frac{N_{\text{sec}}}{N_{\text{pri}}} = \frac{N_2}{N_1}$$

### Ideal Voltage and Current Transformation
Assuming unity magnetic coupling coefficient ($k \approx 1.0$) and negligible core loss:

$$\text{Voltage: } \frac{V_{\text{sec}}}{V_{\text{pri}}} = n \implies V_{\text{sec}} = n \times V_{\text{pri}}$$

$$\text{Current: } \frac{I_{\text{sec}}}{I_{\text{pri}}} = \frac{1}{n} \implies I_{\text{sec}} = \frac{I_{\text{pri}}}{n}$$

$$\text{Ideal Complex Power Conservation: } S = V_{\text{pri}} I_{\text{pri}}^* = V_{\text{sec}} I_{\text{sec}}^*$$

### Impedance Transformation
The impedance reflected to the primary ($Z_{\text{pri}}$) when terminating the secondary in load impedance $Z_L$:

$$Z_{\text{pri}} = \frac{V_{\text{pri}}}{I_{\text{pri}}} = \frac{V_{\text{sec}} / n}{n \times I_{\text{sec}}} = \frac{1}{n^2} \left(\frac{V_{\text{sec}}}{I_{\text{sec}}}\right) = \frac{Z_L}{n^2}$$

Conversely, to match a source impedance $Z_s$ to load impedance $Z_L$:

$$Z_L = n^2 \times Z_s \implies n = \sqrt{\frac{Z_L}{Z_s}} = \sqrt{\frac{R_L}{R_s}}$$

$$\text{Impedance Ratio: } 1 : n^2$$

### Inductance Scaling
Inductance of a toroidal core is proportional to the square of the turns ($L = A_L \times N^2$):

$$\frac{L_{\text{sec}}}{L_{\text{pri}}} = \left(\frac{N_{\text{sec}}}{N_{\text{pri}}}\right)^2 = n^2$$

Where $A_L$ is the core inductance index ($\text{nH/turn}^2$).

### Frequency Limits & Bandwidth

#### Low-Frequency Cutoff ($-3\text{ dB}$ point $f_L$):
Determined by the primary shunt magnetizing inductance ($L_{\text{pri}}$) shunting the source impedance:

$$f_L = \frac{R_s \parallel (R_L / n^2)}{2\pi L_{\text{pri}}} = \frac{R_s}{4\pi L_{\text{pri}}} \quad (\text{when matched})$$

**Design Rule of Thumb**: To keep insertion loss $< 0.5\text{ dB}$ at lowest operating frequency $f_{\min}$, ensure:
$$X_{L,\text{pri}} = 2\pi f_{\min} L_{\text{pri}} \ge 4 \times Z_s$$

#### High-Frequency Cutoff ($-3\text{ dB}$ point $f_H$):
Governed by leakage inductance ($L_{\text{leak}}$) and inter-winding parasitic capacitance ($C_{\text{stray}}$):

$$f_H \approx \frac{Z_s + (Z_L / n^2)}{2\pi L_{\text{leak}}}$$

---

## 3. Parameter Specifications

### Input Parameters

| Parameter | Symbol | Unit | Typical Values | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Source Impedance** | $Z_s$ | $\Omega$ | $50.0\,\Omega$ | Generator internal impedance |
| **Load Impedance** | $Z_L$ | $\Omega$ | $12.5, 200, 450\,\Omega$ | Termination load impedance |
| *or* **Turns Ratio** | $n$ | dimensionless | $0.5, 1.0, 2.0, 3.0$ | Secondary-to-primary winding ratio |
| **Primary Turns** | $N_1$ | integer | $2 \dots 20$ | Number of turns on primary winding |
| **Lowest Frequency** | $f_{\min}$ | $\text{kHz, MHz}$ | $1.0\text{ MHz} \dots 100\text{ MHz}$ | Bottom of desired operational passband |
| **Core Inductance Factor**| $A_L$ | $\text{nH/turn}^2$ | $50 \dots 2500$ | Inductance factor of ferrite toroid |

### Output Parameters

| Parameter | Symbol | Unit | Description | Derivation / Formula |
| :--- | :--- | :--- | :--- | :--- |
| **Calculated Turns Ratio**| $n$ | dimensionless | Required turns ratio for match | $\sqrt{Z_L / Z_s}$ |
| **Secondary Turns** | $N_2$ | integer | Secondary turn count | $n \times N_1$ (rounded to nearest integer) |
| **Impedance Ratio** | Ratio | — | Input-to-output impedance ratio | $1 : n^2$ |
| **Primary Inductance** | $L_{\text{pri}}$ | $\mu\text{H}$ | Required primary magnetizing inductance | $A_L \times N_1^2$ or $\ge \frac{4 Z_s}{2\pi f_{\min}}$ |
| **Secondary Inductance** | $L_{\text{sec}}$ | $\mu\text{H}$ | Secondary winding inductance | $n^2 \times L_{\text{pri}}$ |
| **Low-Freq Cutoff** | $f_L$ | $\text{kHz, MHz}$ | Lower $-3\text{ dB}$ corner frequency | $Z_s / (4\pi L_{\text{pri}})$ |

---

## 4. Standard RF Transformer Configuration Matrix

| Impedance Ratio ($Z_{\text{pri}} : Z_{\text{sec}}$) | Turns Ratio ($n = N_2/N_1$) | Input $Z$ ($Z_0 = 50\,\Omega$) | Output $Z$ | Common Typology | Typical Application |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **$1 : 1$** | $1 : 1$ ($n = 1.0$) | $50\,\Omega$ | $50\,\Omega$ | Guanella 1:1 Balun / Isolator | Choke balun, ground loop breaking |
| **$1 : 4$** | $1 : 2$ ($n = 2.0$) | $50\,\Omega$ | $200\,\Omega$ | Guanella / Ruthroff 1:4 Balun | Folded dipole, center-fed Zepp |
| **$1 : 9$** | $1 : 3$ ($n = 3.0$) | $50\,\Omega$ | $450\,\Omega$ | Ruthroff 1:9 Unun | Long-wire / end-fed wire antenna |
| **$4 : 1$** | $2 : 1$ ($n = 0.5$) | $50\,\Omega$ | $12.5\,\Omega$ | Push-pull collector transformer | PA collector to $50\,\Omega$ transformation |
| **$16 : 1$** | $4 : 1$ ($n = 0.25$) | $50\,\Omega$ | $3.125\,\Omega$ | High-power RF MOSFET match | Matching low sub-$5\,\Omega$ drain impedance |

---

## 5. Application & Engineering Notes

### Guanella vs. Ruthroff Transmission Line Configurations
- **Guanella (Current Balun)**: Uses isolated transmission lines whose output currents are forced to be equal and opposite by common-mode ferrite choking. It exhibits exceptional phase and amplitude balance independent of load grounding, with zero delay skew between branches.
- **Ruthroff (Voltage Balun)**: Adds an inverted transmission line delay. Because output voltages are summed across a delayed line, phase errors accumulate at high frequencies, limiting usable high-frequency performance compared to Guanella designs.

### Core Material Selection (Ferrite vs. Powdered Iron)
- **Type 43 Ferrite ($\mu_i \approx 800$)**: Ideal for broadband transmission line transformers from $1\text{ MHz} \dots 50\text{ MHz}$. High permeability provides large $L_{\text{pri}}$ with few turns.
- **Type 61 Ferrite ($\mu_i \approx 125$)**: Excellent for VHF ($10\text{ MHz} \dots 200\text{ MHz}$).
- **Powdered Iron (Type 2, Type 6, $\mu_i = 10\dots 35$)**: Lower permeability, but much higher saturation flux density ($B_{\text{sat}}$) and stability; preferred for high-power narrowband resonant matching circuits.

### Core Saturation & Power Limits
In conventional transformers, high RF power generates magnetic flux density ($B$):
$$B_{\text{peak}} = \frac{V_{\text{RMS}} \times 10^8}{4.44 \times f \times N_1 \times A_e} \quad [\text{Gauss}]$$
Ensure $B_{\text{peak}}$ remains well below the ferrite saturation limit (typically $< 300\text{--}500\text{ Gauss}$ at RF) to prevent non-linear distortion, intermodulation, and catastrophic thermal runaway.

---

## 6. Reference

- **everything RF Calculator**: [everythingrf.com/rf-calculators/rf-transformer-calculator](https://www.everythingrf.com/rf-calculators/rf-transformer-calculator)
