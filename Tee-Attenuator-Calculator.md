# Tee (T) Attenuator Calculator

A comprehensive design and analysis guide for the symmetrical Tee (T-pad) resistive attenuator network in RF and microwave systems.

---

## 1. Overview and Description

The **Tee (T) attenuator** is a symmetrical, two-port passive resistive network configured in the shape of the letter **T**. It consists of two series resistors ($R_1$ and $R_3$) in the signal propagation path and a single shunt resistor ($R_2$) connecting the central junction node to system ground.

```
                    R1                       R3
        Port 1 (In) ───[   ]───┬────────────[   ]─── Port 2 (Out)
                               │
                              [ ]  R2
                               │
                              GND
```

### Key Characteristics
- **Bilateral Symmetry:** When matching equal source and load terminations ($Z_{\text{in}} = Z_{\text{out}} = Z_0$), the two series resistors are identical ($R_1 = R_3$).
- **Impedance Matching:** Presents an input and output impedance equal to $Z_0$ when terminated in a matched load of $Z_0$.
- **High Attenuation Performance:** Because the series resistors ($R_1, R_3$) remain relatively small compared to the series resistor in a Pi attenuator, the parasitic shunt capacitance across the series elements has less impact on high-frequency isolation. However, the shunt resistor $R_2$ becomes very small at high attenuation levels, making ground connection inductance critical.
- **RF Applications:** Used across RF and IF signal chains for fixed level reduction, receiver front-end protection, amplifier inter-stage isolation, and test bench pads.

---

## 2. Mathematical Formulas and Derivation

The component values are computed from the desired attenuation $A_{\text{dB}}$ (in decibels) and the characteristic system impedance $Z_0$ (in ohms).

### 2.1 Attenuation Ratios

The linear voltage attenuation ratio $K$ is defined as:

$$K = \frac{V_{\text{in}}}{V_{\text{out}}} = 10^{\frac{A_{\text{dB}}}{20}}$$

The linear power attenuation ratio is:

$$\frac{P_{\text{in}}}{P_{\text{out}}} = 10^{\frac{A_{\text{dB}}}{10}} = K^2$$

Where:
- $A_{\text{dB}} \ge 0\text{ dB}$ is the attenuation in decibels.
- $K \ge 1$ is the dimensionless voltage attenuation factor.

---

### 2.2 Resistor Calculations

For a symmetrical Tee network matching system impedance $Z_0$:

#### Series Resistors ($R_1$ and $R_3$)

$$R_1 = R_3 = Z_0 \left( \frac{K - 1}{K + 1} \right)$$

Alternatively expressed via hyperbolic functions:

$$R_1 = R_3 = Z_0 \tanh\left(\frac{\theta}{2}\right)$$

where $\theta = \frac{A_{\text{dB}} \ln(10)}{20}$ is the attenuation in nepers.

#### Shunt Resistor ($R_2$)

$$R_2 = Z_0 \left( \frac{2K}{K^2 - 1} \right)$$

Alternatively expressed via hyperbolic functions:

$$R_2 = \frac{Z_0}{\sinh(\theta)}$$

---

### 2.3 S-Parameters and Reflection

When both ports are terminated in $Z_0$:

$$S_{11} = S_{22} = 0 \quad (\text{Return Loss } \mathrm{RL} \to \infty\text{ dB})$$

$$S_{21} = S_{12} = \frac{1}{K} = 10^{-\frac{A_{\text{dB}}}{20}}$$

$$\mathrm{VSWR}_{\text{in}} = \mathrm{VSWR}_{\text{out}} = 1.0$$

---

### 2.4 Power Dissipation Analysis

For an input RF continuous-wave (CW) power $P_{\text{in}}$ (in Watts) into matched input $Z_0$:

$$V_{\text{in}} = \sqrt{P_{\text{in}} \cdot Z_0}$$

The input current entering the pad is $I_{\text{in}} = \frac{V_{\text{in}}}{Z_0} = \sqrt{\frac{P_{\text{in}}}{Z_0}}$.

1. **Power dissipated in input series resistor $R_1$:**
   Since $I_{\text{in}}$ flows entirely through $R_1$:

   $$P_{R_1} = I_{\text{in}}^2 \cdot R_1 = \left( \frac{P_{\text{in}}}{Z_0} \right) \cdot Z_0 \left( \frac{K - 1}{K + 1} \right) = P_{\text{in}} \left( \frac{K - 1}{K + 1} \right)$$

2. **Power dissipated in central shunt resistor $R_2$:**
   The voltage at the central junction node $V_c$ is:

   $$V_c = V_{\text{in}} - I_{\text{in}} R_1 = V_{\text{in}} \left(1 - \frac{K - 1}{K + 1}\right) = V_{\text{in}} \left( \frac{2}{K + 1} \right)$$

   $$P_{R_2} = \frac{V_c^2}{R_2} = \frac{V_{\text{in}}^2 \cdot \frac{4}{(K + 1)^2}}{Z_0 \left(\frac{2K}{K^2 - 1}\right)} = 2 P_{\text{in}} \left( \frac{K - 1}{K (K + 1)} \right)$$

3. **Power dissipated in output series resistor $R_3$:**
   The output load current is $I_{\text{out}} = \frac{V_{\text{out}}}{Z_0} = \frac{I_{\text{in}}}{K}$:

   $$P_{R_3} = I_{\text{out}}^2 \cdot R_3 = \frac{P_{\text{in}}}{K^2} \left( \frac{K - 1}{K + 1} \right)$$

4. **Power delivered to load ($Z_L = Z_0$):**

   $$P_{\text{load}} = \frac{P_{\text{in}}}{K^2}$$

Total dissipated power equals $P_{\text{in}} - P_{\text{load}} = P_{\text{in}} \left(1 - \frac{1}{K^2}\right) = P_{R_1} + P_{R_2} + P_{R_3}$.

---

## 3. Input Parameters

| Parameter | Symbol | Units | Description | Typical Value |
|:---|:---:|:---:|:---|:---|
| **Attenuation** | $A_{\text{dB}}$ | $\text{dB}$ | Target attenuation of the network | $1.0\text{ to }40.0\text{ dB}$ |
| **System Impedance** | $Z_0$ | $\Omega$ | Characteristic source and load impedance | $50\ \Omega\text{ (RF)}, 75\ \Omega\text{ (Cable/Video)}$ |
| **Incident RF Power** | $P_{\text{in}}$ | $\text{W}$ / $\text{dBm}$ | RF power delivered to Port 1 | $0.1\text{ to }100\text{ W}$ |

---

## 4. Output Parameters

| Parameter | Symbol | Units | Description |
|:---|:---:|:---:|:---|
| **Voltage Attenuation Ratio** | $K$ | Dimensionless | Ratio of input voltage to output voltage ($V_{\text{in}} / V_{\text{out}}$) |
| **Input Series Resistor** | $R_1$ | $\Omega$ | Resistor in series with the input line |
| **Center Shunt Resistor** | $R_2$ | $\Omega$ | Resistor connecting the center junction to ground |
| **Output Series Resistor** | $R_3$ | $\Omega$ | Resistor in series with the output line ($R_3 = R_1$) |
| **Power Rating $R_1$** | $P_{R_1}$ | $\text{W}$ | Power dissipated across input series resistor $R_1$ |
| **Power Rating $R_2$** | $P_{R_2}$ | $\text{W}$ | Power dissipated across central shunt resistor $R_2$ |
| **Power Rating $R_3$** | $P_{R_3}$ | $\text{W}$ | Power dissipated across output series resistor $R_3$ |

---

## 5. Reference Design Values ($Z_0 = 50\ \Omega$)

Standard calculations for common attenuation values, including nearest standard 1% (E96) resistor values:

| Attenuation ($A_{\text{dB}}$) | Ratio ($K$) | Calculated $R_1, R_3\ (\Omega)$ | E96 $R_1, R_3\ (\Omega)$ | Calculated $R_2\ (\Omega)$ | E96 $R_2\ (\Omega)$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **$1\text{ dB}$** | $1.1220$ | $2.88$ | $2.87$ | $433.34$ | $432$ |
| **$2\text{ dB}$** | $1.2589$ | $5.73$ | $5.76$ | $215.24$ | $215$ |
| **$3\text{ dB}$** | $1.4125$ | $8.55$ | $8.66$ | $141.93$ | $143$ |
| **$6\text{ dB}$** | $1.9953$ | $16.61$ | $16.5$ | $66.93$ | $66.5$ |
| **$10\text{ dB}$** | $3.1623$ | $25.97$ | $26.1$ | $35.14$ | $34.8$ |
| **$20\text{ dB}$** | $10.0000$ | $40.91$ | $41.2$ | $10.10$ | $10.0$ |
| **$30\text{ dB}$** | $31.6228$ | $46.93$ | $47.0$ | $3.16$ | $3.16$ |

---

## 6. Application Notes and Technical Considerations

### 6.1 Comparison with Pi ($\pi$) Attenuators
- **High-Frequency Resistor Parasitics:** In a Tee attenuator, the series resistors are much smaller than $Z_0$ for moderate attenuation values ($< 20\text{ dB}$). As a result, capacitive end-to-end parasitic feedthrough across the series elements is less problematic than in high-value Pi series resistors.
- **Ground Return Inductance Risk:** At high attenuation values ($A_{\text{dB}} \ge 20\text{ dB}$), the shunt resistor $R_2$ becomes very small ($10.1\ \Omega$ at $20\text{ dB}$, $3.16\ \Omega$ at $30\text{ dB}$). Any parasitic via inductance to ground adds series impedance with $R_2$, significantly degrading return loss and causing attenuation roll-off at microwave frequencies.

### 6.2 Power Handling Considerations
- **Thermal Stress on $R_1$:** Notice that $P_{R_1} = P_{\text{in}} \left(\frac{K - 1}{K + 1}\right)$. At $20\text{ dB}$ ($K = 10$), $R_1$ dissipates approximately $81.8\%$ of the total incident power! When designing high-power pads (e.g., $10\text{ W}$ or $50\text{ W}$ transmitters), $R_1$ must have substantial power handling or be constructed from parallel power-film resistors mounted on a heat sink.

### 6.3 PCB Layout Guidelines
- **Symmetrical Traces:** Keep the input and output microstrip traces identical in line width and geometry to preserve nominal $Z_0$.
- **Shunt Resistor Grounding:** Place multiple ground vias in parallel directly adjacent to the ground terminal of $R_2$ to minimize parasitic ground inductance ($L_{\text{via}} \approx 0.2\text{ to }0.5\text{ nH}$ per via).
- **Pad Overlap Minimization:** Avoid oversized solder pads underneath SMD resistors, which create stray shunt capacitance to ground that alters the characteristic line impedance.

---

## 7. Reference

- **everything RF Tee Attenuator Calculator:**  
  [https://www.everythingrf.com/rf-calculators/tee-attenuator-calculator](https://www.everythingrf.com/rf-calculators/tee-attenuator-calculator)
