# Capacitive Reactance Calculator

A comprehensive RF engineering guide and calculator reference for determining the capacitive reactance ($X_C$), complex impedance ($Z_C$), quality factor ($Q$), and equivalent series resistance (ESR) effects of capacitors across RF and microwave frequencies.

---

## 1. Overview & Physical Principles

Capacitive reactance ($X_C$) is the opposition offered by a capacitor to the flow of alternating current (AC). Unlike pure resistance, which dissipates electrical energy irreversibly as heat, capacitive reactance represents steady-state energy storage in the electric field established between the capacitor plates.

In alternating current circuits:
- The current leads the voltage across an ideal capacitor by exactly $90^\circ$ ($\pi/2\text{ radians}$).
- As the operating frequency increases, capacitive reactance decreases inversely, approaching a short circuit at extremely high frequencies.
- Real capacitors exhibit parasitic elements including Equivalent Series Resistance (ESR) and Equivalent Series Inductance (ESL), limiting their operational frequency range up to their Self-Resonant Frequency (SRF).

---

## 2. Mathematical Formulas & Derivations

### Ideal Capacitive Reactance
The scalar magnitude of capacitive reactance is given by:

$$X_C = \frac{1}{\omega C} = \frac{1}{2\pi f C}$$

Where:
- $X_C$ = Capacitive reactance ($\Omega$)
- $f$ = Frequency ($\text{Hz}$)
- $\omega = 2\pi f$ = Angular frequency ($\text{rad/s}$)
- $C$ = Capacitance ($\text{F}$)

### Complex Impedance ($Z_C$)
In complex phasor notation:

$$Z_C = -j X_C = \frac{1}{j \omega C} = \frac{1}{j 2\pi f C} = -\frac{j}{2\pi f C}$$

Where $j = \sqrt{-1}$ is the imaginary unit.

### Synthesis Relationships (Solving for $C$ and $f$)
$$C = \frac{1}{2\pi f X_C}$$

$$f = \frac{1}{2\pi C X_C}$$

### Non-Ideal Capacitor Model (with ESR and ESL)
A real RF capacitor is modeled as a series R-L-C circuit:

$$Z_{\text{cap}} = R_{\text{ESR}} + j\left(\omega L_{\text{ESL}} - \frac{1}{\omega C}\right)$$

#### Quality Factor ($Q$):
$$Q = \frac{|X_C|}{R_{\text{ESR}}} = \frac{1}{\omega C R_{\text{ESR}}} = \frac{1}{2\pi f C R_{\text{ESR}}}$$

#### Dissipation Factor ($DF$ or $\tan \delta$):
$$DF = \tan \delta = \frac{1}{Q} = \omega C R_{\text{ESR}}$$

#### Self-Resonant Frequency (SRF):
At the series self-resonant frequency, the lead/electrode ESL cancels the nominal capacitance:
$$f_{\text{SRF}} = \frac{1}{2\pi \sqrt{L_{\text{ESL}} C}}$$
Above $f_{\text{SRF}}$, the capacitor acts as an **inductor**.

---

## 3. Parameter Specifications

### Input Parameters

| Parameter | Symbol | Unit Options | Typical Values | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Capacitance** | $C$ | $\text{pF, nF, }\mu\text{F, mF, F}$ | $1.0\text{ pF} \dots 100\text{ }\mu\text{F}$ | Nominal capacitance value |
| **Frequency** | $f$ | $\text{Hz, kHz, MHz, GHz}$ | $1\text{ kHz} \dots 50\text{ GHz}$ | Operating frequency of the AC signal |
| **ESR (Optional)** | $R_{\text{ESR}}$ | $\text{m}\Omega, \Omega$ | $10\text{ m}\Omega \dots 2.0\,\Omega$ | Equivalent series resistance at frequency $f$ |
| **ESL (Optional)** | $L_{\text{ESL}}$ | $\text{pH, nH}$ | $0.2\text{ nH} \dots 2.0\text{ nH}$ | Parasitic package series inductance |

### Output Parameters

| Parameter | Symbol | Unit | Description | Derivation / Formula |
| :--- | :--- | :--- | :--- | :--- |
| **Reactance Magnitude** | $\|X_C\|$ | $\Omega$ | Scalar magnitude of capacitive opposition | $\frac{1}{2\pi f C}$ |
| **Complex Impedance** | $Z_C$ | $\Omega$ | Phasor impedance ($0 - j X_C$) | $-j / (2\pi f C)$ |
| **Quality Factor** | $Q$ | dimensionless | Ratio of reactive energy to resistive loss | $\frac{1}{2\pi f C R_{\text{ESR}}}$ |
| **Dissipation Factor** | $\tan \delta$ | dimensionless | Ratio of energy loss to energy stored | $1 / Q$ |
| **Admittance** | $Y_C$ | Siemens ($\text{S}$) | Pure capacitive susceptance ($+j \omega C$) | $1 / Z_C$ |
| **SRF (if ESL given)** | $f_{\text{SRF}}$ | $\text{MHz, GHz}$ | Frequency where device becomes inductive | $\frac{1}{2\pi\sqrt{L_{\text{ESL}} C}}$ |

---

## 4. Typical Capacitive Reactance Quick Reference

| Capacitance | Reactance @ $1\text{ kHz}$ | Reactance @ $1\text{ MHz}$ | Reactance @ $100\text{ MHz}$ | Reactance @ $1\text{ GHz}$ |
| :--- | :--- | :--- | :--- | :--- |
| **$1.0\text{ pF}$** | $159.2\text{ M}\Omega$ | $159.2\text{ k}\Omega$ | $1.592\text{ k}\Omega$ | $159.2\,\Omega$ |
| **$10\text{ pF}$** | $15.92\text{ M}\Omega$ | $15.92\text{ k}\Omega$ | $159.2\,\Omega$ | $15.92\,\Omega$ |
| **$100\text{ pF}$** | $1.592\text{ M}\Omega$ | $1.592\text{ k}\Omega$ | $15.92\,\Omega$ | $1.592\,\Omega$ |
| **$1.0\text{ nF}$** | $159.2\text{ k}\Omega$ | $159.2\,\Omega$ | $1.592\,\Omega$ | $0.159\,\Omega$ |
| **$10\text{ nF}$** | $15.92\text{ k}\Omega$ | $15.92\,\Omega$ | $0.159\,\Omega$ | $0.016\,\Omega$ |
| **$100\text{ nF}$** | $1.592\text{ k}\Omega$ | $1.592\,\Omega$ | $0.016\,\Omega$ | $0.0016\,\Omega$ |
| **$10\text{ }\mu\text{F}$** | $15.92\,\Omega$ | $0.016\,\Omega$ | $0.00016\,\Omega$ | (Inductive) |

---

## 5. Application & Engineering Notes

### DC Blocking and AC Coupling
- For a series DC blocking capacitor in a $50\,\Omega$ system, select $C$ such that its reactance at the lowest operating frequency ($f_{\min}$) satisfies $|X_C| \le 1.0\,\Omega$ (or at most $2.5\,\Omega$).
- This restricts insertion loss to $< 0.1\text{ dB}$ and maintains return loss $> 20\text{ dB}$.
  $$\text{Criterion: } C \ge \frac{1}{2\pi f_{\min} \times 1.0\,\Omega}$$

### Power Supply Decoupling & Rail Bypassing
- Broadband power rail decoupling requires bypassing across decades of frequency.
- A single large capacitor (e.g. $10\,\mu\text{F}$ tantalum or electrolytic) provides bulk charge at low frequencies, but becomes inductive at RF due to lead inductance.
- Parallel combinations of staggered values (e.g., $10\,\mu\text{F} \parallel 100\text{ nF} \parallel 100\text{ pF}$) create multiple low-impedance dips across wide bandwidths. Beware of anti-resonant parallel impedance peaks between the parallel capacitors.

### Dielectric Selection for RF Circuits
- **C0G / NP0 (Class 1 Ceramic)**: Temperature-compensating, negligible voltage coefficient, exceptionally low ESR, ultra-high $Q$ ($> 1000$). Standard choice for RF matching networks, filters, and resonators.
- **X7R / X5R (Class 2 Ceramic)**: High volumetric efficiency, but suffers from significant capacitance drop with applied DC bias (up to $-70\%$) and high loss tangent ($DF \approx 2.5\%$). Unsuitable for resonant circuits, best restricted to low-frequency power supply bypassing.

---

## 6. Reference

- **everything RF Calculator**: [everythingrf.com/rf-calculators/capacitive-reactance-calculator](https://www.everythingrf.com/rf-calculators/capacitive-reactance-calculator)
