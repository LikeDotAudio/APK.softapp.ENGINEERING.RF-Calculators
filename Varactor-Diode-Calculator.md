# Varactor Diode Calculator

A comprehensive RF engineering guide and calculator reference for modeling voltage-dependent junction capacitance $C(V)$, capacitance tuning ratios ($TR$), resonant frequency range in voltage-controlled oscillators (VCOs), and diode quality factors ($Q$) for varactor (varicap) diodes.

---

## 1. Overview & Physical Principles

A **varactor diode** (also called a varicap diode or variable capacitance diode) is a semiconductor p-n or Schottky junction diode specifically engineered to exploit its reverse-bias junction depletion capacitance as a function of applied DC control voltage.

Under reverse-bias conditions:
1. Mobile charge carriers (electrons and holes) are swept away from the metallurgical junction, forming an insulating **depletion region**.
2. This depletion region acts as a dielectric between the conducting p-type and n-type semiconductor regions, functioning as a parallel-plate capacitor.
3. Increasing the reverse-bias voltage ($V_R$) widens the depletion width ($W$), which causes the junction capacitance ($C_j$) to decrease monotonically.

Varactor diodes are central components in Voltage-Controlled Oscillators (VCOs), phase-locked loops (PLLs), electronically tuned RF filters (preselectors), and parametric amplifiers.

---

## 2. Mathematical Formulas & Derivations

### Junction Capacitance vs. Reverse Voltage
The capacitance of a reverse-biased varactor diode is described by the classical semiconductor junction formulation:

$$C_j(V_R) = \frac{C_0}{\left(1 + \frac{V_R}{V_j}\right)^M}$$

Where:
- $C_j(V_R)$ = Depletion junction capacitance at reverse-bias voltage $V_R$ ($\text{pF}$)
- $C_0$ = Zero-bias junction capacitance ($V_R = 0\text{ V}$) ($\text{pF}$)
- $V_R$ = Applied reverse-bias DC voltage ($\text{Volts}$, $V_R \ge 0$)
- $V_j$ (or $\phi, V_{\text{bi}}$) = Built-in junction potential ($\text{Volts}$), typically:
  - Silicon (Si): $V_j \approx 0.70\text{ V} \dots 0.85\text{ V}$
  - Gallium Arsenide (GaAs): $V_j \approx 1.20\text{ V} \dots 1.40\text{ V}$
- $M$ (or $\gamma$) = Junction grading coefficient (doping profile factor):
  - **Abrupt Junction ($M \approx 0.50$)**: Constant donor/acceptor profile; moderate tuning ratio.
  - **Linearly Graded Junction ($M \approx 0.33$)**: Linear doping gradient across the junction.
  - **Hyperabrupt Junction ($M \approx 0.75 \dots 2.0$)**: Non-uniform retrograde doping profile engineered for extremely wide capacitance swings at low tuning voltages and linear frequency-versus-voltage tuning characteristics.

### Total Diode Capacitance (Including Packaging)
Physical surface-mount packages (e.g. SOD-323, SOD-523, SOT-23) introduce a constant parasitic package capacitance ($C_p$):

$$C_{\text{total}}(V_R) = C_p + C_j(V_R) = C_p + \frac{C_0}{\left(1 + \frac{V_R}{V_j}\right)^M}$$

---

### Capacitance Tuning Ratio ($TR$)
The ratio of maximum capacitance (at lowest reverse bias $V_{R,\min}$, typically $0\text{ V}$ or $1\text{ V}$) to minimum capacitance (at maximum reverse bias $V_{R,\max}$, typically $10\text{ V} \dots 30\text{ V}$):

$$TR = \frac{C_{\text{total}}(V_{R,\min})}{C_{\text{total}}(V_{R,\max})}$$

### Resonant Frequency Tuning Range with Fixed Inductor ($L$)
When placed in an LC tank circuit with tuning inductor $L$:

$$f_0(V_R) = \frac{1}{2\pi \sqrt{L \cdot C_{\text{total}}(V_R)}}$$

The resulting maximum-to-minimum frequency tuning ratio is the square root of the capacitance ratio:

$$\frac{f_{\max}}{f_{\min}} = \sqrt{\frac{C_{\text{total}}(V_{R,\min})}{C_{\text{total}}(V_{R,\max})}} = \sqrt{TR}$$

$$f_{\text{span}} = f_{\max} - f_{\min}$$

### Varactor Quality Factor ($Q$) & Cutoff Frequency ($f_c$)
The microwave quality factor is bounded by the diode's series resistance ($R_s$, resulting from undepleted semiconductor bulk and contact resistance):

$$Q(V_R, f) = \frac{1}{\omega C_j(V_R) R_s} = \frac{1}{2\pi f C_j(V_R) R_s}$$

#### Figure-of-Merit Cutoff Frequency ($f_c$):
The frequency at which $Q$ drops to unity ($Q = 1$):
$$f_c = \frac{1}{2\pi C_j(V_{R,\max}) R_s}$$

---

## 3. Parameter Specifications

### Input Parameters

| Parameter | Symbol | Unit Options | Typical Range | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Zero-Bias Cap.** | $C_0$ | $\text{pF}$ | $1.0 \dots 100.0\text{ pF}$ | Capacitance at $V_R = 0\text{ V}$ |
| **Reverse Bias** | $V_R$ | $\text{Volts}$ | $0.0 \dots 30.0\text{ V}$ | Applied control voltage |
| **Junction Potential** | $V_j$ | $\text{Volts}$ | $0.65 \dots 1.30\text{ V}$ | Semiconductor built-in contact potential |
| **Grading Coeff.** | $M$ | dimensionless | $0.33 \dots 2.0$ | Doping profile slope parameter |
| **Package Cap.** | $C_p$ | $\text{pF}$ | $0.05 \dots 0.35\text{ pF}$ | Package parasitic shunt capacitance |
| **Tank Inductance** | $L$ | $\text{nH}$ or $\mu\text{H}$ | $1.0\text{ nH} \dots 10.0\,\mu\text{H}$ | Fixed resonant tank coil value |
| **Series Resistance** | $R_s$ | $\Omega$ | $0.2 \dots 2.5\,\Omega$ | Internal diode bulk series resistance |
| **Operating Freq.** | $f$ | $\text{MHz, GHz}$ | $10\text{ MHz} \dots 10\text{ GHz}$ | Evaluation frequency for Q factor |

### Output Parameters

| Parameter | Symbol | Unit | Description | Derivation / Formula |
| :--- | :--- | :--- | :--- | :--- |
| **Junction Cap.** | $C_j(V)$ | $\text{pF}$ | Voltage-variable depletion capacitance | $C_0 / (1 + V_R/V_j)^M$ |
| **Total Cap.** | $C_{\text{total}}$ | $\text{pF}$ | Net capacitance including package | $C_j(V) + C_p$ |
| **Tuning Ratio** | $TR$ | dimensionless | Ratio of max to min capacitance | $C_{\text{max}} / C_{\text{min}}$ |
| **Resonant Freq.** | $f_0(V)$ | $\text{MHz, GHz}$ | Instantaneous LC tank frequency | $\frac{1}{2\pi\sqrt{L \cdot C_{\text{total}}}}$ |
| **Quality Factor** | $Q$ | dimensionless | Ratio of reactive impedance to $R_s$ | $\frac{1}{2\pi f C R_s}$ |
| **Cutoff Freq.** | $f_c$ | $\text{GHz}$ | Figure of merit where $Q=1$ | $\frac{1}{2\pi C_{\min} R_s}$ |

---

## 4. Diode Junction Technology Comparison Table

| Junction Type | Grading Coeff. ($M$) | Typical Capacitance Ratio ($TR$) @ $1\dots 10\text{ V}$ | Typical $Q$ @ $50\text{ MHz}$ | Typical Application |
| :--- | :--- | :--- | :--- | :--- |
| **Linear Graded** | $M \approx 0.33$ | $1.5 : 1 \dots 2.0 : 1$ | Very High ($> 1500$) | Narrowband UHF/SHF AFC |
| **Abrupt Junction** | $M \approx 0.50$ | $2.5 : 1 \dots 3.5 : 1$ | High ($> 800$) | Low phase-noise PLL synthesizers |
| **Hyperabrupt ($M=1$)**| $M \approx 0.90\dots 1.1$ | $4.0 : 1 \dots 6.0 : 1$ | Moderate ($> 300$) | Wideband octave VCOs |
| **Hyperabrupt ($M=2$)**| $M \approx 1.5\dots 2.0$ | $8.0 : 1 \dots 15.0 : 1$ | Low/Moderate ($> 150$)| Low-voltage battery-powered tuning ($1\dots 5\text{ V}$) |

---

## 5. Application & Engineering Notes

### VCO Tuning Linearity & $K_{\text{vco}}$
- The tuning sensitivity of a VCO is defined as $K_{\text{vco}} = \frac{df_0}{dV_R}\text{ [MHz/V]}$.
- For an abrupt diode ($M = 0.5$), $f_0$ is non-linear with control voltage, causing $K_{\text{vco}}$ to vary widely over the tuning band. This complicates PLL loop filter design (since loop bandwidth $\omega_n \propto \sqrt{K_{\text{vco}}}$).
- Hyperabrupt diodes with $M \approx 1.0\dots 1.2$ yield a virtually constant $df_0/dV_R$, maintaining stable PLL phase margins across the entire operating range.

### RF Drive Level & Large-Signal Intermodulation Distortion
- The applied RF AC voltage swings across the varactor terminals instantaneously modulates the depletion width.
- If the RF signal amplitude ($V_{\text{RF, peak}}$) is comparable to the reverse DC bias ($V_R$), severe parametric modulation occurs, generating harmonics, intermodulation distortion, and phase noise degradation.
- **Back-to-Back (Anti-Series) Configuration**: Connecting two identical varactor diodes cathode-to-cathode or anode-to-anode in series cancels the second-order non-linear terms ($d^2C/dV^2$), doubling RF voltage handling and significantly reducing even-order distortion.

```
                  DC Tuning Voltage (V_tune)
                             |
                           [RFC]
                             |
     RF In >--- [C_block] ---+---|>|----+----|<|---+--- [C_block] ---> RF Out
                                  D1    |     D2   |
                                       [R]        [RFC]
                                        |          |
                                       GND        GND
```

### Bias Decoupling Network Isolation
- The DC tuning line connects to the varactor via an RF Choke (RFC) or high-value resistor ($R_{\text{bias}} \ge 10\text{ k}\Omega$).
- Noise on the DC tuning line (e.g. power supply ripple or resistor Johnson noise) frequency-modulates the oscillator directly, degrading VCO close-in phase noise. Clean, low-noise LDO regulators and RC bypass filtering are essential.

---

## 6. Reference

- **everything RF Calculator**: [everythingrf.com/rf-calculators/varactor-diode-calculator](https://www.everythingrf.com/rf-calculators/varactor-diode-calculator)
