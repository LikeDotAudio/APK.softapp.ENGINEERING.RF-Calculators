# LC Resonant Frequency Calculator

A comprehensive RF engineering guide and calculator reference for determining the resonant frequency, tank characteristic impedance, quality factor ($Q$), and bandwidth of series and parallel inductor-capacitor ($LC$) resonant circuits.

---

## 1. Overview & Physical Principles

An LC circuit, composed of an inductor ($L$) and a capacitor ($C$), forms an electrical resonator. At resonance, the inductive reactance ($X_L = \omega L$) and capacitive reactance ($X_C = \frac{1}{\omega C}$) are equal in magnitude. 

Depending on the topological configuration:
- **Series LC Circuit**: The inductive and capacitive reactances cancel completely ($Z_s = R_s + j(X_L - X_C) = R_s$), creating a minimum impedance (a short circuit in the ideal lossless case) at resonance.
- **Parallel LC Tank**: The reactive circulating currents cancel externally, presenting a theoretical infinite impedance ($Z_p \to \infty$ in the lossless case), acting as an open circuit to external stimulus.

LC resonators serve as fundamental building blocks for RF bandpass filters, impedance matching networks, voltage-controlled oscillators (VCOs), and intermediate frequency (IF) transformers.

---

## 2. Mathematical Formulas & Derivations

### Resonant Frequency
Setting inductive and capacitive reactances equal:
$$X_L = X_C \implies 2\pi f_0 L = \frac{1}{2\pi f_0 C}$$

Solving for resonant frequency $f_0$:
$$f_0 = \frac{1}{2\pi \sqrt{L C}}$$

Angular resonant frequency:
$$\omega_0 = 2\pi f_0 = \frac{1}{\sqrt{L C}}$$

### Synthesis Formulas (Solving for $L$ and $C$)
$$L = \frac{1}{4\pi^2 f_0^2 C} = \frac{1}{\omega_0^2 C}$$

$$C = \frac{1}{4\pi^2 f_0^2 L} = \frac{1}{\omega_0^2 L}$$

### Tank Characteristic Impedance ($Z_0$ or $Z_{\text{tank}}$)
The ratio of reactance at resonance to unity:
$$Z_0 = \sqrt{\frac{L}{C}} = \omega_0 L = \frac{1}{\omega_0 C}$$

### Quality Factor ($Q$) and Bandwidth ($\Delta f$)

#### Series Resonant Circuit (with series resistance $R_s$):
$$Q_s = \frac{\omega_0 L}{R_s} = \frac{1}{\omega_0 C R_s} = \frac{1}{R_s}\sqrt{\frac{L}{C}}$$
At resonance: $Z_{\text{series}} = R_s$ (minimum).

#### Parallel Resonant Circuit (with equivalent parallel resistance $R_p$):
$$Q_p = \frac{R_p}{\omega_0 L} = \omega_0 C R_p = R_p \sqrt{\frac{C}{L}}$$
At resonance: $Z_{\text{parallel}} = R_p = Q^2 R_s$ (maximum).

#### Half-Power ($-3\text{ dB}$) Bandwidth:
$$\Delta f = \frac{f_0}{Q} = f_2 - f_1$$

Where upper and lower $-3\text{ dB}$ cutoff frequencies are:
$$f_1 = f_0 \sqrt{1 + \left(\frac{1}{2Q}\right)^2} - \frac{f_0}{2Q}$$
$$f_2 = f_0 \sqrt{1 + \left(\frac{1}{2Q}\right)^2} + \frac{f_0}{2Q}$$

For $Q \ge 10$:
$$f_1 \approx f_0 - \frac{\Delta f}{2}, \quad f_2 \approx f_0 + \frac{\Delta f}{2}$$

---

## 3. Parameter Specifications

### Input Parameters

| Parameter | Symbol | Unit Options | Typical Range | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Inductance** | $L$ | $\text{pH, nH, }\mu\text{H, mH, H}$ | $1.0\text{ nH} \dots 100\text{ }\mu\text{H}$ | Lumped or equivalent line inductance |
| **Capacitance** | $C$ | $\text{fF, pF, nF, }\mu\text{F}$ | $0.5\text{ pF} \dots 100\text{ nF}$ | Lumped or varactor/parasitic capacitance |
| **Series Resistance** | $R_s$ | $\Omega$ | $0.05 \dots 5.0\,\Omega$ | Equivalent series resistance (ESR / winding loss) |
| *or* **Parallel Resistance** | $R_p$ | $\text{k}\Omega$ | $1.0 \dots 100\,\text{k}\Omega$ | Dynamic tank impedance / loading resistance |

### Output Parameters

| Parameter | Symbol | Unit | Description | Derivation / Formula |
| :--- | :--- | :--- | :--- | :--- |
| **Resonant Frequency** | $f_0$ | $\text{Hz, kHz, MHz, GHz}$ | Center frequency of resonance | $\frac{1}{2\pi\sqrt{LC}}$ |
| **Angular Frequency** | $\omega_0$ | $\text{rad/s}$ | Radian resonant frequency | $2\pi f_0$ |
| **Characteristic Impedance** | $Z_0$ | $\Omega$ | Tank impedance scaling factor | $\sqrt{L/C}$ |
| **Reactance at Resonance** | $\|X\|$ | $\Omega$ | Individual magnitude of $X_L$ and $X_C$ | $2\pi f_0 L = \frac{1}{2\pi f_0 C}$ |
| **Quality Factor** | $Q$ | dimensionless | Ratio of energy stored to energy lost | $\frac{\omega_0 L}{R_s}$ or $\frac{R_p}{\omega_0 L}$ |
| **$-3\text{ dB}$ Bandwidth** | $\Delta f$ | $\text{Hz, kHz, MHz}$ | Frequency span between $-3\text{ dB}$ points | $f_0 / Q$ |

---

## 4. Representative Component Reference Table

| Target $f_0$ | Practical Inductance ($L$) | Practical Capacitance ($C$) | Tank $Z_0$ | Reactance ($|X|$) | Typical Application |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **$455\text{ kHz}$** | $1.2\text{ mH}$ | $100\text{ pF}$ | $3.46\text{ k}\Omega$ | $3.43\text{ k}\Omega$ | Superheterodyne AM IF stage |
| **$10.7\text{ MHz}$** | $2.2\text{ }\mu\text{H}$ | $100\text{ pF}$ | $148.3\,\Omega$ | $148.0\,\Omega$ | Broadcast FM IF stage |
| **$100\text{ MHz}$** | $28.1\text{ nH}$ | $90\text{ pF}$ | $17.67\,\Omega$ | $17.66\,\Omega$ | VHF FM front-end filter |
| **$433.92\text{ MHz}$** | $3.3\text{ nH}$ | $40.7\text{ pF}$ | $9.00\,\Omega$ | $9.00\,\Omega$ | ISM telemetry tank |
| **$915\text{ MHz}$** | $1.8\text{ nH}$ | $16.8\text{ pF}$ | $10.35\,\Omega$ | $10.35\,\Omega$ | ISM RFID / LoRa matching |
| **$2.45\text{ GHz}$** | $0.8\text{ nH}$ | $5.28\text{ pF}$ | $12.31\,\Omega$ | $12.31\,\Omega$ | Wi-Fi / Bluetooth trap filter |
| **$5.80\text{ GHz}$** | $0.3\text{ nH}$ | $2.51\text{ pF}$ | $10.93\,\Omega$ | $10.93\,\Omega$ | 5 GHz U-NII band resonator |

---

## 5. Application & Engineering Notes

### Component Self-Resonant Frequency (SRF)
In physical hardware, ideal $L$ and $C$ do not exist:
- **Inductors** exhibit inter-turn capacitance ($C_{\text{par}}$). Above their self-resonant frequency $\text{SRF}_L = 1/(2\pi\sqrt{L C_{\text{par}}})$, inductors invert behavior and become **capacitive**.
- **Capacitors** exhibit lead/electrode equivalent series inductance (ESL). Above their $\text{SRF}_C = 1/(2\pi\sqrt{\text{ESL} \cdot C})$, capacitors invert behavior and become **inductive**.
- **Design Rule**: Ensure the operational resonant frequency $f_0$ is maintained at least a factor of 2 to 3 below the SRF of any individual discrete component.

### Loaded vs. Unloaded Quality Factor
- **Unloaded $Q$ ($Q_u$)**: Dictated purely by the intrinsic losses of the coil and capacitor dielectric: $Q_u = (\frac{1}{Q_L} + \frac{1}{Q_C})^{-1}$.
- **Loaded $Q$ ($Q_L$)**: Accounts for source ($R_S$) and load ($R_L$) impedances connected to the tank:
  $$R_{\text{total}} = R_p \parallel R_S \parallel R_L$$
  $$Q_L = \frac{R_{\text{total}}}{\omega_0 L}$$
The loaded bandwidth is always wider than the unloaded bandwidth ($\Delta f_{\text{loaded}} > \Delta f_{\text{unloaded}}$).

---

## 6. Reference

- **everything RF Calculator**: [everythingrf.com/rf-calculators/resonant-frequency-calculator](https://www.everythingrf.com/rf-calculators/resonant-frequency-calculator)
