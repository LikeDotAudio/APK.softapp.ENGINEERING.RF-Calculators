# Inductive Reactance Calculator

A comprehensive RF engineering guide and calculator reference for determining the inductive reactance ($X_L$), complex impedance ($Z_L$), quality factor ($Q$), and frequency limits of RF inductors, chokes, and printed coils.

---

## 1. Overview & Physical Principles

Inductive reactance ($X_L$) is the opposition offered by an inductor to the flow of alternating current (AC). When an alternating current flows through an inductor, the time-varying magnetic flux induces a counter-electromotive force (back-EMF) governed by Faraday's Law of Induction and Lenz's Law:
$$\mathcal{E} = -L \frac{di}{dt}$$

This back-EMF directly opposes variations in current:
- The voltage across an ideal inductor leads the current by exactly $90^\circ$ ($\pi/2\text{ radians}$).
- As the operating frequency increases, inductive reactance increases linearly, theoretically presenting an open circuit at infinite frequency.
- Real inductors possess non-zero winding resistance ($R_{\text{DC}}$ and AC skin-effect resistance $R_{\text{AC}}$) and distributed inter-winding capacitance ($C_p$), resulting in a maximum usable frequency bounded by the Self-Resonant Frequency (SRF).

---

## 2. Mathematical Formulas & Derivations

### Ideal Inductive Reactance
The scalar magnitude of inductive reactance is:

$$X_L = \omega L = 2\pi f L$$

Where:
- $X_L$ = Inductive reactance ($\Omega$)
- $f$ = Frequency ($\text{Hz}$)
- $\omega = 2\pi f$ = Angular frequency ($\text{rad/s}$)
- $L$ = Inductance ($\text{H}$)

### Complex Impedance ($Z_L$)
In complex phasor notation:

$$Z_L = +j X_L = +j \omega L = +j 2\pi f L$$

Where $j = \sqrt{-1}$.

### Synthesis Relationships (Solving for $L$ and $f$)
$$L = \frac{X_L}{2\pi f}$$

$$f = \frac{X_L}{2\pi L}$$

### Non-Ideal Inductor Model
A physical RF inductor includes series loss resistance ($R_s$) and parallel parasitic capacitance ($C_p$):

#### Quality Factor ($Q$):
$$Q = \frac{X_L}{R_s} = \frac{2\pi f L}{R_s}$$

Where $R_s = R_{\text{DC}} + R_{\text{AC}}(f)$ accounts for DC copper resistance, skin effect, and core loss.

#### Self-Resonant Frequency (SRF):
The distributed capacitance between turns resonates in parallel with the inductance:
$$f_{\text{SRF}} = \frac{1}{2\pi \sqrt{L C_p}}$$

#### Effective Impedance Near and Above SRF:
$$Z_{\text{ind}}(f) = \frac{R_s + j\omega L}{(1 - \omega^2 L C_p) + j\omega C_p R_s}$$
- Below $f_{\text{SRF}}$: The component exhibits inductive reactance ($+jX$).
- At $f_{\text{SRF}}$: The component acts as a high-impedance parallel resonant tank ($Z \approx Q^2 R_s$).
- Above $f_{\text{SRF}}$: The inter-winding capacitance dominates, and the component becomes **capacitive** ($-jX$).

---

## 3. Parameter Specifications

### Input Parameters

| Parameter | Symbol | Unit Options | Typical Values | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Inductance** | $L$ | $\text{pH, nH, }\mu\text{H, mH, H}$ | $1.0\text{ nH} \dots 10\text{ mH}$ | Nominal inductance value |
| **Frequency** | $f$ | $\text{Hz, kHz, MHz, GHz}$ | $100\text{ kHz} \dots 20\text{ GHz}$ | Operating frequency of the AC signal |
| **Series Loss** | $R_s$ | $\text{m}\Omega, \Omega$ | $0.1\,\Omega \dots 10.0\,\Omega$ | Total effective series resistance (ESR) |
| **Parasitic Cap.** | $C_p$ | $\text{fF, pF}$ | $0.05\text{ pF} \dots 5.0\text{ pF}$ | Distributed inter-turn parasitic capacitance |

### Output Parameters

| Parameter | Symbol | Unit | Description | Derivation / Formula |
| :--- | :--- | :--- | :--- | :--- |
| **Reactance Magnitude** | $\|X_L\|$ | $\Omega$ | Scalar magnitude of inductive opposition | $2\pi f L$ |
| **Complex Impedance** | $Z_L$ | $\Omega$ | Phasor impedance ($0 + j X_L$) | $+j 2\pi f L$ |
| **Quality Factor** | $Q$ | dimensionless | Ratio of inductive energy to resistive loss | $\frac{2\pi f L}{R_s}$ |
| **Admittance** | $Y_L$ | Siemens ($\text{S}$) | Pure inductive susceptance ($-j / (\omega L)$) | $1 / Z_L$ |
| **Self-Resonant Freq.** | $f_{\text{SRF}}$ | $\text{MHz, GHz}$ | Resonant limit where component turns capacitive | $\frac{1}{2\pi\sqrt{L C_p}}$ |

---

## 4. Inductive Reactance Quick Reference Table

| Inductance | Reactance @ $1\text{ MHz}$ | Reactance @ $10\text{ MHz}$ | Reactance @ $100\text{ MHz}$ | Reactance @ $1\text{ GHz}$ | Reactance @ $2.4\text{ GHz}$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **$1.0\text{ nH}$** | $0.006\,\Omega$ | $0.063\,\Omega$ | $0.628\,\Omega$ | $6.283\,\Omega$ | $15.08\,\Omega$ |
| **$10\text{ nH}$** | $0.063\,\Omega$ | $0.628\,\Omega$ | $6.283\,\Omega$ | $62.83\,\Omega$ | $150.8\,\Omega$ |
| **$47\text{ nH}$** | $0.295\,\Omega$ | $2.953\,\Omega$ | $29.53\,\Omega$ | $295.3\,\Omega$ | $708.7\,\Omega$ |
| **$100\text{ nH}$** | $0.628\,\Omega$ | $6.283\,\Omega$ | $62.83\,\Omega$ | $628.3\,\Omega$ | $1.508\text{ k}\Omega$ |
| **$1.0\text{ }\mu\text{H}$** | $6.283\,\Omega$ | $62.83\,\Omega$ | $628.3\,\Omega$ | $6.283\text{ k}\Omega$ | (Capacitive / >SRF) |
| **$10\text{ }\mu\text{H}$** | $62.83\,\Omega$ | $628.3\,\Omega$ | $6.283\text{ k}\Omega$ | (Capacitive / >SRF) | (Capacitive / >SRF) |
| **$1.0\text{ mH}$** | $6.283\text{ k}\Omega$ | $62.83\text{ k}\Omega$ | (Capacitive / >SRF) | (Capacitive / >SRF) | (Capacitive / >SRF) |

---

## 5. Application & Engineering Notes

### RF Chokes & DC Bias Tees
- In active amplifier stages, DC bias must be injected onto the RF transmission line without shunting or attenuating the RF signal.
- An **RF Choke (RFC)** is placed in series with the DC supply rail.
- **Rule of Thumb**: Select an RFC whose reactance is at least $10\times$ (ideally $20\times$) the system characteristic impedance $Z_0$ at the lowest frequency of operation:
  $$X_L \ge 10 \times Z_0 \implies L \ge \frac{10 \times 50\,\Omega}{2\pi f_{\min}} = \frac{500}{2\pi f_{\min}}$$
- Example: For a $100\text{ MHz}$ minimum frequency in a $50\,\Omega$ system, $L \ge \frac{500}{2\pi \times 10^8} \approx 800\text{ nH}$.

### Air-Core vs. Ferrite Core Inductors
- **Air-Core Coils**: No magnetic saturation, perfectly linear with current, very high $Q$ at VHF/UHF, zero hysteresis loss. Ideal for high-power transmitters and low-distortion filter designs.
- **Ferrite / Iron Powder Core**: High magnetic permeability ($\mu_r$) allows compact footprints and high inductance. However, cores suffer from saturation at high RF currents, non-linear intermodulation distortion (PIM), and thermal drift with Curie temperature limitations.

### Orientation and Magnetic Coupling
- Ungrounded, unshielded inductors generate toroidal magnetic dipole fields that cross-couple into adjacent components.
- In multi-pole LC filters, orient adjacent chip inductors orthogonally ($90^\circ$ to each other) or insert ground shield barriers to prevent parasitic magnetic mutual coupling ($M$) from distorting filter stopbands.

---

## 6. Reference

- **everything RF Calculator**: [everythingrf.com/rf-calculators/inductive-reactance-calculator](https://www.everythingrf.com/rf-calculators/inductive-reactance-calculator)
