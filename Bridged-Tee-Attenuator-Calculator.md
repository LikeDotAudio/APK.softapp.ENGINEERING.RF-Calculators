# Bridged-Tee Attenuator Calculator

A comprehensive design and analysis guide for the bridged-Tee (bridged-T) resistive attenuator topology in RF and microwave systems.

---

## 1. Overview and Description

The **Bridged-Tee Attenuator** is a symmetrical two-port resistive network derived from the standard Tee attenuator. It consists of two fixed series resistors equal to the characteristic system impedance ($R_3 = R_4 = Z_0$), an upper bridging resistor ($R_1$) that bridges directly from input to output across both series resistors, and a central shunt resistor ($R_2$) connected from the node between the two fixed resistors to ground.

```
                           ┌─────────────[ R1 ]─────────────┐
                           │          (Bridge)              │
                           ▼                                ▼
        Port 1 (In) ───────┬────────[ R3 = Zo ]─┬─[ R4 = Zo ]───────┬─────── Port 2 (Out)
                                                │
                                               [ ]  R2 (Shunt)
                                                │
                                               GND
```

### Key Characteristics
- **Constant Characteristic Impedance:** The two internal series resistors remain fixed at $Z_0$ regardless of the attenuation setting.
- **Dual-Variable Tuning ($R_1 \cdot R_2 = Z_0^2$):** Only **two** resistors ($R_1$ and $R_2$) need to vary to control attenuation over a continuous dynamic range, while maintaining a perfect impedance match ($Z_{\text{in}} = Z_{\text{out}} = Z_0$).
- **Dominant Architecture for Variable Attenuators:** Because only two variable resistive elements are required (unlike Pi or Tee pads, which require three simultaneously matched resistors), the bridged-Tee is the industry-standard architecture for continuous voltage-variable attenuators (VVAs) utilizing PIN diodes or MESFET/CMOS transistors.

---

## 2. Mathematical Formulas and Derivation

The design equations calculate the bridging resistor ($R_1$) and shunt resistor ($R_2$) given the desired attenuation $A_{\text{dB}}$ (in decibels) and characteristic impedance $Z_0$ (in ohms).

### 2.1 Attenuation Ratios

The linear voltage attenuation factor $K$ is defined as:

$$K = \frac{V_{\text{in}}}{V_{\text{out}}} = 10^{\frac{A_{\text{dB}}}{20}}$$

The power attenuation ratio is:

$$\frac{P_{\text{in}}}{P_{\text{out}}} = 10^{\frac{A_{\text{dB}}}{10}} = K^2$$

Where:
- $A_{\text{dB}} \ge 0\text{ dB}$ is the attenuation in decibels.
- $K \ge 1$ is the dimensionless voltage attenuation factor.

---

### 2.2 Resistor Calculations

For a symmetrical bridged-Tee network matching characteristic impedance $Z_0$:

#### Fixed Series Resistors ($R_3$ and $R_4$)

$$R_3 = R_4 = Z_0$$

These two resistors are fixed constants and do not change with attenuation.

#### Bridging Resistor ($R_1$)

$$R_1 = Z_0 (K - 1)$$

#### Shunt Resistor ($R_2$)

$$R_2 = \frac{Z_0}{K - 1}$$

---

### 2.3 Reciprocal / Dual Relationship

A fundamental property of the bridged-Tee attenuator is the reciprocal dual relationship between the bridging resistor and the shunt resistor:

$$R_1 \cdot R_2 = Z_0^2 \implies R_2 = \frac{Z_0^2}{R_1}$$

As long as the condition $R_1 \cdot R_2 = Z_0^2$ is satisfied:
1. The input impedance $Z_{\text{in}}$ into a matched load $Z_0$ is **identically equal to $Z_0$**.
2. The output impedance $Z_{\text{out}}$ from a matched source $Z_0$ is **identically equal to $Z_0$**.
3. The voltage attenuation ratio is $K = 1 + \frac{R_1}{Z_0} = 1 + \frac{Z_0}{R_2}$.

---

### 2.4 Scattering Parameters

When terminated with $Z_0$ at both ports:

$$S_{11} = S_{22} = 0 \quad (\text{Perfect match: } \mathrm{Return\ Loss} \to \infty\text{ dB})$$

$$S_{21} = S_{12} = \frac{1}{K} = 10^{-\frac{A_{\text{dB}}}{20}}$$

$$\mathrm{VSWR}_{\text{in}} = \mathrm{VSWR}_{\text{out}} = 1.0$$

---

### 2.5 Power Dissipation Analysis

For an input RF continuous-wave (CW) power $P_{\text{in}}$ (in Watts) into matched input $Z_0$:

$$V_{\text{in}} = \sqrt{P_{\text{in}} \cdot Z_0}, \quad V_{\text{out}} = \frac{V_{\text{in}}}{K}$$

At the internal junction node between $R_3$, $R_4$, and $R_2$, the node voltage $V_c$ is:

$$V_c = \frac{V_{\text{in}}}{K} = V_{\text{out}}$$

Because $V_c = V_{\text{out}}$, the voltage across the second series resistor $R_4$ is zero ($V_{R_4} = V_c - V_{\text{out}} = 0\text{ V}$). Thus:
- **Resistor $R_4$ carries zero current and dissipates zero power** under ideal matched load conditions!
- **Power in bridging resistor $R_1$:**

  $$P_{R_1} = \frac{(V_{\text{in}} - V_{\text{out}})^2}{R_1} = \frac{V_{\text{in}}^2 \left(1 - \frac{1}{K}\right)^2}{Z_0 (K - 1)} = P_{\text{in}} \left( \frac{K - 1}{K^2} \right)$$

- **Power in series resistor $R_3$:**

  $$P_{R_3} = \frac{(V_{\text{in}} - V_c)^2}{R_3} = \frac{V_{\text{in}}^2 \left(1 - \frac{1}{K}\right)^2}{Z_0} = P_{\text{in}} \left( \frac{K - 1}{K} \right)^2$$

- **Power in shunt resistor $R_2$:**

  $$P_{R_2} = \frac{V_c^2}{R_2} = \frac{V_{\text{in}}^2 / K^2}{Z_0 / (K - 1)} = P_{\text{in}} \left( \frac{K - 1}{K^2} \right)$$

- **Power in load ($Z_L = Z_0$):**

  $$P_{\text{load}} = \frac{P_{\text{in}}}{K^2}$$

Note that $P_{R_1} = P_{R_2}$, showing complete thermal symmetry between the variable elements.

---

## 3. Input Parameters

| Parameter | Symbol | Units | Description | Typical Value |
|:---|:---:|:---:|:---|:---|
| **Attenuation** | $A_{\text{dB}}$ | $\text{dB}$ | Target attenuation level | $0.5\text{ to }40.0\text{ dB}$ |
| **System Impedance** | $Z_0$ | $\Omega$ | Characteristic line impedance | $50\ \Omega\text{ (RF)}, 75\ \Omega\text{ (Cable/Video)}$ |
| **Incident RF Power** | $P_{\text{in}}$ | $\text{W}$ / $\text{dBm}$ | Input power level | $0.01\text{ to }10\text{ W}$ |

---

## 4. Output Parameters

| Parameter | Symbol | Units | Description |
|:---|:---:|:---:|:---|
| **Voltage Attenuation Ratio** | $K$ | Dimensionless | Ratio of input voltage to output voltage ($V_{\text{in}} / V_{\text{out}}$) |
| **Fixed Series Resistor 1** | $R_3$ | $\Omega$ | Fixed input-side series resistor ($R_3 = Z_0$) |
| **Fixed Series Resistor 2** | $R_4$ | $\Omega$ | Fixed output-side series resistor ($R_4 = Z_0$) |
| **Bridging Resistor** | $R_1$ | $\Omega$ | Variable resistor bridging input to output |
| **Shunt Resistor** | $R_2$ | $\Omega$ | Variable resistor connecting center junction to ground |
| **Resistor Product** | $R_1 \cdot R_2$ | $\Omega^2$ | Dual verification product ($= Z_0^2$) |
| **Power Dissipation $R_1$** | $P_{R_1}$ | $\text{W}$ | Power dissipated across bridging resistor $R_1$ |
| **Power Dissipation $R_3$** | $P_{R_3}$ | $\text{W}$ | Power dissipated across fixed series resistor $R_3$ |
| **Power Dissipation $R_2$** | $P_{R_2}$ | $\text{W}$ | Power dissipated across shunt resistor $R_2$ |

---

## 5. Reference Design Values ($Z_0 = 50\ \Omega$)

Standard calculations for common attenuation values:

| Attenuation ($A_{\text{dB}}$) | Ratio ($K$) | Fixed $R_3, R_4\ (\Omega)$ | Calculated $R_1\ (\Omega)$ | E96 Standard $(\Omega)$ | Calculated $R_2\ (\Omega)$ | E96 Standard $(\Omega)$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **$1\text{ dB}$** | $1.1220$ | $50.0$ | $6.10$ | $6.04$ | $409.77$ | $412$ |
| **$2\text{ dB}$** | $1.2589$ | $50.0$ | $12.95$ | $13.0$ | $193.11$ | $191$ |
| **$3\text{ dB}$** | $1.4125$ | $50.0$ | $20.63$ | $20.5$ | $121.21$ | $121$ |
| **$6\text{ dB}$** | $1.9953$ | $50.0$ | $49.76$ | $49.9$ | $50.24$ | $49.9$ |
| **$10\text{ dB}$** | $3.1623$ | $50.0$ | $108.11$ | $107$ | $23.12$ | $23.2$ |
| **$15\text{ dB}$** | $5.6234$ | $50.0$ | $231.17$ | $232$ | $10.81$ | $10.7$ |
| **$20\text{ dB}$** | $10.0000$ | $50.0$ | $450.00$ | $453$ | $5.56$ | $5.62$ |
| **$30\text{ dB}$** | $31.6228$ | $50.0$ | $1531.14$ | $1540$ | $1.63$ | $1.62$ |

---

## 6. Application Notes and Technical Considerations

### 6.1 Variable Attenuator Implementation
- **PIN Diode Variable Attenuators:** In solid-state RF attenuators, PIN diodes replace $R_1$ and $R_2$. As forward bias DC current is increased through diode $D_1$ (reducing its resistance $R_1$), a complementary bias circuit decreases the current through diode $D_2$ (increasing $R_2$). By maintaining the product $R_1(I_1) \cdot R_2(I_2) \approx Z_0^2$, the attenuator achieves continuous, analog voltage-controlled attenuation with excellent return loss.
- **Minimum Insertion Loss State ($A \to 0\text{ dB}$):** As attenuation approaches $0\text{ dB}$, $K \to 1$, requiring $R_1 \to 0\ \Omega$ (direct RF bypass) and $R_2 \to \infty\ \Omega$ (open circuit). In practice, PIN diode series resistance ($R_s \approx 0.5\text{ to }1.5\ \Omega$) sets the residual insertion loss floor.
- **Maximum Isolation State ($A \to \infty$):** At high attenuation, $R_1 \to \infty$ and $R_2 \to 0\ \Omega$. Off-state diode capacitance ($C_j \approx 0.05\text{ to }0.2\text{ pF}$) across $R_1$ causes high-frequency RF leakage, degrading maximum isolation at microwave frequencies.

### 6.2 Microwave Layout Best Practices
- **Isolation Barrier:** Place the physical bridging resistor $R_1$ far enough from the central node to minimize parasitic capacitive coupling between the input terminal and output terminal.
- **Low Inductance Grounding on $R_2$:** At $20\text{ dB}$, $R_2$ drops to $5.56\ \Omega$. A standard ground via with $0.5\text{ nH}$ inductance presents $j3.14\ \Omega$ of reactive impedance at $1\text{ GHz}$, representing a $>50\%$ error in the shunt branch impedance. Place multiple vias in parallel immediately at the grounded terminal of $R_2$.

---

## 7. Reference

- **everything RF Bridged-Tee Attenuator Calculator:**  
  [https://www.everythingrf.com/rf-calculators/bridged-tee-attenuator-calculator](https://www.everythingrf.com/rf-calculators/bridged-tee-attenuator-calculator)
