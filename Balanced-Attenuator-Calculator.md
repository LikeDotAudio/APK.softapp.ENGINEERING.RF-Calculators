# Balanced Attenuator (H-Pad) Calculator

A comprehensive design and analysis guide for symmetrical balanced (H-pad / balanced-T) resistive attenuator networks used in differential and balanced RF/audio transmission lines.

---

## 1. Overview and Description

The **Balanced Attenuator**, widely known as an **H-pad** or **balanced-T attenuator**, is a symmetrical four-terminal passive resistive network designed specifically for balanced (differential) transmission lines. 

In an unbalanced Tee attenuator, the series resistance resides solely in the active conductor while the return conductor remains at common ground. In balanced lines (such as twisted pair, twin-lead, or differential PCB traces), placing resistance in only one conductor introduces severe line asymmetry, ruining the common-mode rejection ratio (CMRR) and converting common-mode noise into differential signals. 

The balanced H-pad solves this by **bisecting the series resistance equally** between both conductors (the non-inverting Leg A and inverting Leg B), preserving differential symmetry.

```
                     R1a                                 R3a
    Port 1 (+) ───────[   ]──────────┬────────────────────[   ]─────── Port 2 (+)
                                     │
                                    [ ]  R2 (Shunt)
                                     │
    Port 1 (-) ───────[   ]──────────┴────────────────────[   ]─────── Port 2 (-)
                     R1b                                 R3b
```

### Key Characteristics
- **Differential Line Symmetry:** Preserves equal impedance on both positive and negative legs with respect to ground, maintaining high CMRR and electromagnetic immunity.
- **Derived from Tee Network:** The differential impedance seen across the input terminals equals $Z_0$. The series resistance per leg is exactly half that of an equivalent single-ended Tee pad ($R_{1a} = R_{1b} = R_1 / 2$).
- **Applications:** High-speed differential transmission lines ($100\ \Omega$ LVDS/Ethernet), balanced RF antenna feeds ($300\ \Omega$ twin-lead, folded dipoles), digital audio ($110\ \Omega$ AES3/EBU), and professional balanced audio systems ($600\ \Omega$).

---

## 2. Mathematical Formulas and Derivation

The design equations determine the four series branch resistors ($R_{1a}, R_{1b}, R_{3a}, R_{3b}$) and the central shunt resistor ($R_2$) given the required attenuation $A_{\text{dB}}$ (in decibels) and the differential characteristic impedance $Z_0$ (in ohms).

### 2.1 Attenuation Factor

The linear voltage attenuation factor $K$ across the differential ports is:

$$K = \frac{V_{\text{in, diff}}}{V_{\text{out, diff}}} = 10^{\frac{A_{\text{dB}}}{20}}$$

The linear power ratio is:

$$\frac{P_{\text{in}}}{P_{\text{out}}} = 10^{\frac{A_{\text{dB}}}{10}} = K^2$$

Where:
- $A_{\text{dB}} \ge 0\text{ dB}$ is the attenuation in decibels.
- $K \ge 1$ is the dimensionless voltage attenuation factor.

---

### 2.2 Resistor Calculations

In an unbalanced Tee network matching $Z_0$, the total input and output series resistance is:

$$R_{\text{series, total}} = Z_0 \left( \frac{K - 1}{K + 1} \right)$$

In the balanced H-network, this total series resistance is divided equally between the top (leg A) and bottom (leg B) conductors:

#### Series Resistors ($R_{1a}, R_{1b}, R_{3a}, R_{3b}$)

$$R_{1a} = R_{1b} = R_{3a} = R_{3b} = \frac{Z_0}{2} \left( \frac{K - 1}{K + 1} \right)$$

Using hyperbolic notation with $\theta = \frac{A_{\text{dB}} \ln(10)}{20}$:

$$R_{1a} = R_{1b} = R_{3a} = R_{3b} = \frac{Z_0}{2} \tanh\left(\frac{\theta}{2}\right)$$

#### Central Shunt Resistor ($R_2$)

The shunt resistor connects across the two conductors at the midpoint:

$$R_2 = Z_0 \left( \frac{2K}{K^2 - 1} \right)$$

Using hyperbolic notation:

$$R_2 = \frac{Z_0}{\sinh(\theta)}$$

---

### 2.3 Split-Shunt Center-Tapped Variant

When a ground or shield reference connection is required at the center node (to provide a DC path or common-mode return):

```
                     R1a                                 R3a
    Port 1 (+) ───────[   ]──────────┬────────────────────[   ]─────── Port 2 (+)
                                     │
                                    [ ]  R2a
                                     │
                                    GND
                                     │
                                    [ ]  R2b
                                     │
    Port 1 (-) ───────[   ]──────────┴────────────────────[   ]─────── Port 2 (-)
                     R1b                                 R3b
```

Where:

$$R_{2a} = R_{2b} = \frac{R_2}{2} = \frac{Z_0}{2} \left( \frac{2K}{K^2 - 1} \right)$$

---

### 2.4 Power Dissipation Analysis

For an incident differential CW power $P_{\text{in}}$ (in Watts) across differential impedance $Z_0$:

$$V_{\text{in, diff}} = \sqrt{P_{\text{in}} \cdot Z_0}$$

The differential loop current is $I_{\text{in}} = \sqrt{\frac{P_{\text{in}}}{Z_0}}$.

1. **Power dissipated in each input series resistor ($R_{1a}$ and $R_{1b}$):**

   $$P_{R_{1a}} = P_{R_{1b}} = I_{\text{in}}^2 \cdot R_{1a} = \frac{P_{\text{in}}}{2} \left( \frac{K - 1}{K + 1} \right)$$

   The combined power in both input resistors equals $P_{\text{in}} \left( \frac{K - 1}{K + 1} \right)$.

2. **Power dissipated in central shunt resistor $R_2$:**

   $$P_{R_2} = 2 P_{\text{in}} \left( \frac{K - 1}{K (K + 1)} \right)$$

3. **Power dissipated in each output series resistor ($R_{3a}$ and $R_{3b}$):**

   $$P_{R_{3a}} = P_{R_{3b}} = \frac{P_{\text{in}}}{2 K^2} \left( \frac{K - 1}{K + 1} \right)$$

4. **Power delivered to the differential load ($Z_L = Z_0$):**

   $$P_{\text{load}} = \frac{P_{\text{in}}}{K^2}$$

---

## 3. Input Parameters

| Parameter | Symbol | Units | Description | Typical Value |
|:---|:---:|:---:|:---|:---|
| **Attenuation** | $A_{\text{dB}}$ | $\text{dB}$ | Desired differential attenuation | $1.0\text{ to }40.0\text{ dB}$ |
| **Differential Impedance** | $Z_0$ | $\Omega$ | Characteristic differential line impedance | $100\ \Omega\text{ (Data)}, 110\ \Omega\text{ (AES3)}, 300\ \Omega\text{ (RF Twin-lead)}$ |
| **Incident RF Power** | $P_{\text{in}}$ | $\text{W}$ / $\text{dBm}$ | Differential input power level | $0.01\text{ to }50\text{ W}$ |

---

## 4. Output Parameters

| Parameter | Symbol | Units | Description |
|:---|:---:|:---:|:---|
| **Voltage Attenuation Ratio** | $K$ | Dimensionless | Ratio of input differential voltage to output differential voltage |
| **Input Upper Series Resistor** | $R_{1a}$ | $\Omega$ | Resistor in series on the positive input conductor |
| **Input Lower Series Resistor** | $R_{1b}$ | $\Omega$ | Resistor in series on the negative input conductor ($R_{1b} = R_{1a}$) |
| **Central Shunt Resistor** | $R_2$ | $\Omega$ | Resistor bridging between the positive and negative conductors |
| **Output Upper Series Resistor** | $R_{3a}$ | $\Omega$ | Resistor in series on the positive output conductor ($R_{3a} = R_{1a}$) |
| **Output Lower Series Resistor** | $R_{3b}$ | $\Omega$ | Resistor in series on the negative output conductor ($R_{3b} = R_{1a}$) |
| **Power Rating $R_{1a}, R_{1b}$** | $P_{R_{1a}}$ | $\text{W}$ | Continuous power dissipated per input series resistor |
| **Power Rating $R_2$** | $P_{R_2}$ | $\text{W}$ | Continuous power dissipated across the central shunt resistor |
| **Power Rating $R_{3a}, R_{3b}$** | $P_{R_{3a}}$ | $\text{W}$ | Continuous power dissipated per output series resistor |

---

## 5. Reference Design Values

### Case A: $100\ \Omega$ Differential Systems (e.g., Ethernet, LVDS, Differential RF)

| Attenuation ($A_{\text{dB}}$) | Ratio ($K$) | Calculated $R_{1a}, R_{1b}, R_{3a}, R_{3b}\ (\Omega)$ | E96 Standard $(\Omega)$ | Calculated $R_2\ (\Omega)$ | E96 Standard $(\Omega)$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **$1\text{ dB}$** | $1.1220$ | $2.88$ | $2.87$ | $866.68$ | $866$ |
| **$2\text{ dB}$** | $1.2589$ | $5.73$ | $5.76$ | $430.48$ | $432$ |
| **$3\text{ dB}$** | $1.4125$ | $8.55$ | $8.66$ | $283.86$ | $287$ |
| **$6\text{ dB}$** | $1.9953$ | $16.61$ | $16.5$ | $133.86$ | $133$ |
| **$10\text{ dB}$** | $3.1623$ | $25.97$ | $26.1$ | $70.28$ | $69.8$ |
| **$20\text{ dB}$** | $10.0000$ | $40.91$ | $41.2$ | $20.20$ | $20.0$ |

### Case B: $110\ \Omega$ Balanced Systems (e.g., AES3 / EBU Digital Audio)

| Attenuation ($A_{\text{dB}}$) | Ratio ($K$) | Calculated $R_{1a}, R_{1b}, R_{3a}, R_{3b}\ (\Omega)$ | Calculated $R_2\ (\Omega)$ |
|:---:|:---:|:---:|:---:|
| **$6\text{ dB}$** | $1.9953$ | $18.27\ \Omega$ | $147.24\ \Omega$ |
| **$10\text{ dB}$** | $3.1623$ | $28.57\ \Omega$ | $77.31\ \Omega$ |
| **$20\text{ dB}$** | $10.0000$ | $45.00\ \Omega$ | $22.22\ \Omega$ |

---

## 6. Application Notes and Technical Considerations

### 6.1 Resistor Matching and Common-Mode Rejection Ratio (CMRR)
- **Critical Pairing:** The balance of the circuit hinges on $R_{1a} = R_{1b}$ and $R_{3a} = R_{3b}$. Any percentage tolerance discrepancy between the upper and lower series branches creates mode conversion, turning common-mode noise into differential noise.
- **Tolerance Recommendation:** Use precision resistors with $\le 0.1\%$ tolerance, or matched resistor network arrays on a single ceramic substrate, which provide superior thermal tracking and matching ($\pm 0.05\%$).

### 6.2 Common-Mode Impedance vs. Differential Impedance
- The floating H-pad configuration (single $R_2$) sets only the differential impedance ($Z_{\text{diff}} = Z_0$). It presents an open circuit to purely common-mode signals passing between the two lines, leaving common-mode termination dependent on external common-mode chokes or center-tap terminations.
- If a defined common-mode impedance ($Z_{\text{cm}}$) is required, use the split-shunt configuration ($R_{2a}$ and $R_{2b}$ connected to ground).

### 6.3 PCB Layout and High-Speed Routing
- **Coupled Differential Pairs:** Maintain strict length and delay matching between Leg A and Leg B traces. Keep symmetrical spacing to reference planes.
- **Parasitic Capacitance:** Ensure identical ground plane cutouts under both series resistors to prevent phase skew between differential signals.
- **Symmetry:** Avoid routing vias on one leg without identical vias on the other leg.

---

## 7. Reference

- **everything RF Balanced Attenuator Calculator:**  
  [https://www.everythingrf.com/rf-calculators/balanced-attenuator-calculator](https://www.everythingrf.com/rf-calculators/balanced-attenuator-calculator)
