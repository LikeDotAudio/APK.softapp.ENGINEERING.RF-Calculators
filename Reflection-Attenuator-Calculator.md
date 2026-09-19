# Reflection Attenuator Calculator

A comprehensive design and analysis guide for reflection-type attenuators (RTAs) based on 3 dB quadrature hybrid couplers and matched variable reflective terminations in RF and microwave systems.

---

## 1. Overview and Description

A **Reflection Attenuator** (also known as a **Reflection-Type Attenuator** or **RTA**) is a high-performance variable attenuator configuration. It consists of a 4-port 3 dB quadrature ($90^\circ$) hybrid coupler (such as a branch-line coupler, Lange coupler, or lumped-element quadrature hybrid) terminated at its through and coupled ports by **identical variable reflective loads** ($Z_L$ or $R_L$).

```
                           ┌───────────────────────────┐
                           │   3 dB 90° Hybrid Coupler │
       Port 1 (RF In)  ────┤ Port 1             Port 2 ├────[ ZL ] (Termination 1)
                           │       (Through)           │
                           │                           │
      Port 4 (RF Out)  ────┤ Port 4             Port 3 ├────[ ZL ] (Termination 2)
         (Isolated)        │       (Coupled, -90°)     │
                           └───────────────────────────┘
```

### Operating Principle
1. **Signal Division:** An incident RF signal entering **Port 1 (Input)** splits equally into two signals of equal amplitude ($-3\text{ dB}$) with a $90^\circ$ phase difference between **Port 2 (Through, $0^\circ$)** and **Port 3 (Coupled, $-90^\circ$)**.
2. **Reflection:** The two signals reflect off the identical variable terminations ($Z_L$), each acquiring a reflection coefficient $\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0}$.
3. **Recombination at Output:** The reflected signals travel back through the coupler:
   - At **Port 4 (Output / Isolated Port)**, the two paths travel identical round-trip electrical lengths ($0^\circ - 90^\circ = -90^\circ$ and $-90^\circ + 0^\circ = -90^\circ$). Consequently, they **combine constructively in phase**, routing the reflected energy to the output with amplitude proportional to $|\Gamma|$.
   - At **Port 1 (Input Port)**, the path through Port 2 reflects directly back ($0^\circ + 0^\circ = 0^\circ$), whereas the path through Port 3 experiences a $90^\circ$ shift going out and another $90^\circ$ coming back ($-90^\circ - 90^\circ = -180^\circ$). These two reflections **cancel destructively**, resulting in **excellent input return loss ($S_{11} \approx 0$) regardless of the attenuation state**.

### Key Characteristics
- **Constant Low VSWR Across All States:** Because reflected power is routed to the isolated output port rather than back to the source, the input and output return loss remain exceptionally high across all attenuation levels.
- **Dual Resistive Solutions:** For any required attenuation, there are **two dual resistance values** for the terminating loads: one above the system impedance ($R_L > Z_0$) and one below ($R_L < Z_0$), satisfying $R_{L,\text{high}} \cdot R_{L,\text{low}} = Z_0^2$.
- **High Power and Linearity:** By distributing incident power equally between two terminating elements, power handling is doubled and intermodulation distortion (IMD) is significantly improved compared to single-ended topologies.
- **Wide Dynamic Range:** Capable of continuous attenuation control from minimum insertion loss ($< 1\text{ dB}$) to high isolation ($> 30\text{ to }40\text{ dB}$) when driven by PIN diodes or FET voltage-variable resistors.

---

## 2. Mathematical Formulas and Derivation

The equations define the relationship between the desired attenuation $A_{\text{dB}}$, the reflection coefficient $\Gamma$, and the terminating load resistances ($R_L$).

### 2.1 Quadrature Hybrid Coupler Scattering Matrix

An ideal 4-port 3 dB $90^\circ$ quadrature hybrid coupler has the scattering matrix:

$$[S] = \frac{1}{\sqrt{2}} \begin{bmatrix}
0 & 1 & -j & 0 \\
1 & 0 & 0 & -j \\
-j & 0 & 0 & 1 \\
0 & -j & 1 & 0
\end{bmatrix}$$

Where Port 1 is the input, Port 2 is through ($0^\circ$), Port 3 is coupled ($-90^\circ$), and Port 4 is isolated.

---

### 2.2 Reflection Coefficient and Transmission Transfer

When identical reflective loads with impedance $Z_L$ terminate Port 2 and Port 3:

$$\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0}$$

The overall transmission from Port 1 to Port 4 ($S_{41}$) and input reflection ($S_{11}$) are:

$$S_{11} = 0 \quad (\text{Perfect input match})$$

$$S_{41} = -j \cdot \Gamma$$

The transmission magnitude (voltage gain) is:

$$|S_{41}| = |\Gamma| = \left| \frac{Z_L - Z_0}{Z_L + Z_0} \right|$$

---

### 2.3 Attenuation Equations

The attenuation $A_{\text{dB}}$ in decibels is:

$$A_{\text{dB}} = -20 \log_{10}(|S_{41}|) = -20 \log_{10}(|\Gamma|)$$

Conversely, the required reflection coefficient magnitude for a target attenuation $A_{\text{dB}}$ is:

$$|\Gamma| = 10^{-\frac{A_{\text{dB}}}{20}} = \frac{1}{K}$$

where $K = 10^{\frac{A_{\text{dB}}}{20}}$ is the linear attenuation ratio.

---

### 2.4 Terminating Resistor Solutions (Purely Resistive Loads)

For purely resistive terminations $Z_L = R_L$:

$$|\Gamma| = \left| \frac{R_L - Z_0}{R_L + Z_0} \right| = 10^{-\frac{A_{\text{dB}}}{20}}$$

This yields two valid real-valued solutions for each attenuation setting:

#### Solution 1: High Resistance ($R_L > Z_0$)

When $R_L > Z_0$, $\Gamma$ is positive ($\Gamma = +|\Gamma|$):

$$R_{L,\text{high}} = Z_0 \left( \frac{1 + |\Gamma|}{1 - |\Gamma|} \right) = Z_0 \left( \frac{K + 1}{K - 1} \right)$$

#### Solution 2: Low Resistance ($R_L < Z_0$)

When $R_L < Z_0$, $\Gamma$ is negative ($\Gamma = -|\Gamma|$):

$$R_{L,\text{low}} = Z_0 \left( \frac{1 - |\Gamma|}{1 + |\Gamma|} \right) = Z_0 \left( \frac{K - 1}{K + 1} \right)$$

#### Reciprocal Relationship

The two solutions are geometric duals about $Z_0$:

$$R_{L,\text{high}} \cdot R_{L,\text{low}} = Z_0^2 \implies R_{L,\text{low}} = \frac{Z_0^2}{R_{L,\text{high}}}$$

*Notice: $R_{L,\text{high}}$ corresponds exactly to the shunt resistor of a Pi attenuator, and $R_{L,\text{low}}$ corresponds exactly to the series resistor of a Tee attenuator!*

---

### 2.5 Power Dissipation in Terminating Elements

For incident RF power $P_{\text{in}}$ at Port 1:
- Power delivered to each terminating port (Port 2 and Port 3) is $\frac{P_{\text{in}}}{2}$.
- Reflected power from each port is $\frac{P_{\text{in}}}{2} |\Gamma|^2$.
- Power absorbed and dissipated in each terminating resistor $R_L$ is:

$$P_{R_L} = \frac{P_{\text{in}}}{2} \left( 1 - |\Gamma|^2 \right) = \frac{P_{\text{in}}}{2} \left( 1 - 10^{-\frac{A_{\text{dB}}}{10}} \right)$$

- Total power dissipated across both terminations:

$$P_{\text{diss, total}} = 2 \cdot P_{R_L} = P_{\text{in}} \left( 1 - |\Gamma|^2 \right)$$

- Output power delivered to load at Port 4:

$$P_{\text{out}} = P_{\text{in}} |\Gamma|^2 = P_{\text{in}} \cdot 10^{-\frac{A_{\text{dB}}}{10}}$$

---

## 3. Input Parameters

| Parameter | Symbol | Units | Description | Typical Value |
|:---|:---:|:---:|:---|:---|
| **Attenuation** | $A_{\text{dB}}$ | $\text{dB}$ | Target attenuation of the reflection network | $0.5\text{ to }40.0\text{ dB}$ |
| **System Impedance** | $Z_0$ | $\Omega$ | Characteristic impedance of coupler and ports | $50\ \Omega\text{ (RF)}, 75\ \Omega\text{ (Broadband/CATV)}$ |
| **Incident RF Power** | $P_{\text{in}}$ | $\text{W}$ / $\text{dBm}$ | Incident power applied to Port 1 | $0.1\text{ to }50\text{ W}$ |

---

## 4. Output Parameters

| Parameter | Symbol | Units | Description |
|:---|:---:|:---:|:---|
| **Reflection Coefficient** | $|\Gamma|$ | Dimensionless | Required magnitude of the reflection coefficient ($10^{-A_{\text{dB}}/20}$) |
| **Termination Return Loss** | $\mathrm{RL}_{\text{term}}$ | $\text{dB}$ | Return loss of the terminating loads ($= A_{\text{dB}}$) |
| **Resistor Solution 1 ($R_L > Z_0$)** | $R_{L,\text{high}}$ | $\Omega$ | Terminating resistance above system impedance |
| **Resistor Solution 2 ($R_L < Z_0$)** | $R_{L,\text{low}}$ | $\Omega$ | Terminating resistance below system impedance |
| **Resistor Product** | $R_{\text{high}} \cdot R_{\text{low}}$ | $\Omega^2$ | Reciprocal verification product ($= Z_0^2$) |
| **Power Dissipation per Load** | $P_{R_L}$ | $\text{W}$ | Continuous RF power absorbed by each termination resistor |
| **Total Power Dissipation** | $P_{\text{diss, total}}$ | $\text{W}$ | Total power dissipated across both terminating loads |
| **Output RF Power** | $P_{\text{out}}$ | $\text{W}$ / $\text{dBm}$ | RF power delivered to the output port (Port 4) |

---

## 5. Reference Design Values ($Z_0 = 50\ \Omega$)

Standard calculations across common attenuation steps:

| Attenuation ($A_{\text{dB}}$) | $|\Gamma|$ | Solution 1: $R_L > Z_0\ (\Omega)$ | Solution 2: $R_L < Z_0\ (\Omega)$ | Dissipation per Load ($\% P_{\text{in}}$) | Transmitted Power ($\% P_{\text{in}}$) |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **$1\text{ dB}$** | $0.8913$ | $869.55$ | $2.88$ | $10.28\%$ | $79.43\%$ |
| **$2\text{ dB}$** | $0.7943$ | $436.21$ | $5.73$ | $18.45\%$ | $63.10\%$ |
| **$3\text{ dB}$** | $0.7079$ | $292.40$ | $8.55$ | $24.94\%$ | $50.12\%$ |
| **$6\text{ dB}$** | $0.5012$ | $150.48$ | $16.61$ | $37.44\%$ | $25.12\%$ |
| **$10\text{ dB}$** | $0.3162$ | $96.25$ | $25.97$ | $45.00\%$ | $10.00\%$ |
| **$15\text{ dB}$** | $0.1778$ | $71.63$ | $34.90$ | $48.42\%$ | $3.16\%$ |
| **$20\text{ dB}$** | $0.1000$ | $61.11$ | $40.91$ | $49.50\%$ | $1.00\%$ |
| **$30\text{ dB}$** | $0.0316$ | $53.27$ | $46.93$ | $49.95\%$ | $0.10\%$ |

---

## 6. Application Notes and Technical Considerations

### 6.1 Solid-State Control Elements
- **PIN Diode Attenuators:** PIN diodes are widely used as current-controlled RF resistors. Under zero or reverse bias, the diode acts as a high impedance (open circuit, $|\Gamma| \to 1 \implies$ minimum attenuation, low insertion loss). Under high forward bias current, the diode RF resistance drops below $1\ \Omega$ (near short circuit, $|\Gamma| \to 1 \implies$ low insertion loss). At an intermediate bias current where $R_{\text{diode}} \approx Z_0 = 50\ \Omega$, $\Gamma \to 0$, providing maximum attenuation ($> 30\text{ to }40\text{ dB}$ isolation).
- **Voltage-Variable FET Attenuators (VVAs):** GaAs MESFET, GaN, or CMOS transistors biased in the linear (triode) resistive region serve as voltage-controlled resistors driven by gate-source voltage ($V_{\text{gs}}$) with virtually zero DC control power.

### 6.2 Phase Consistency and the $180^\circ$ Boundary Flip
- Notice that in Solution 1 ($R_L > Z_0$), $\Gamma > 0$ with $0^\circ$ reflection phase. In Solution 2 ($R_L < Z_0$), $\Gamma < 0$ with $180^\circ$ reflection phase.
- **Important Design Rule:** In continuously variable attenuators (VVAs), the control network must operate **exclusively on one side of $Z_0$** (typically transitioning from $R_L \approx 0\ \Omega$ up to $50\ \Omega$, or from $R_L \approx \infty$ down to $50\ \Omega$). Crossing the $50\ \Omega$ boundary causes an abrupt $180^\circ$ phase shift in the transmitted signal, which disrupts phase-sensitive communications, radar, and phased array systems.

### 6.3 Coupler Bandwidth and Directivity Limitations
- The operational frequency range of a reflection attenuator is constrained by the bandwidth of the 3 dB hybrid coupler:
  - **Branch-Line Couplers:** Microstrip branch-line couplers offer moderate bandwidth ($\sim 10\%\text{ to }20\%$).
  - **Lange Couplers / Multi-Section Couplers:** Provide multi-octave bandwidth (e.g., $2\text{ to }18\text{ GHz}$) in MMIC and planar hybrid designs.
  - **Lumped-Element Quadrature Hybrids:** Used for VHF/UHF frequencies where transmission line structures would be prohibitively large.
- Finite coupler directivity and phase/amplitude imbalance limit the maximum achievable attenuation and cause slight degradation of input/output VSWR.

---

## 7. Reference

- **everything RF Reflection Attenuator Calculator:**  
  [https://www.everythingrf.com/rf-calculators/reflection-attenuator-calculator](https://www.everythingrf.com/rf-calculators/reflection-attenuator-calculator)
