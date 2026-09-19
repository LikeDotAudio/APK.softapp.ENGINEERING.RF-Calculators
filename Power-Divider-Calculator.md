# Power Divider / Combiner Calculator

A comprehensive RF engineering guide and calculator reference for analyzing and synthesizing equal and unequal $N$-way reactive (lossless) and resistive power dividers and combiners.

---

## 1. Overview & Physical Principles

An RF **power divider** (or splitter) is a passive network that accepts an incoming signal at an input port and distributes its power among two or more output ports. Operating in reverse, the same network functions as a **power combiner**.

Power dividers fall broadly into two major categories:
1. **Reactive (Lossless) Dividers**: Use transmission line impedance transformers (e.g. Wilkinson dividers, hybrid rings) or reactive LC networks. In an ideal lossless network, the sum of output powers equals the input power ($\sum P_{\text{out}} = P_{\text{in}}$). These designs are frequency-dependent and band-limited.
2. **Resistive Dividers**: Use lumped resistors. They provide exceptionally broadband performance (typically from DC up to millimeter-wave frequencies, e.g. $50\text{ GHz}+$) and maintain excellent impedance matching across all ports. However, they dissipate a substantial portion of the input RF power internally as heat.

---

## 2. Mathematical Formulas & Derivations

### Ideal Lossless $N$-Way Equal Split
In a lossless power divider, the input power $P_1$ is divided equally among $N$ output ports:

$$P_i = \frac{P_1}{N} \quad \text{for each port } i \in [2, N+1]$$

Theoretical insertion loss from input to each output port:
$$\text{IL}_{\text{lossless}}\text{ (dB)} = 10 \log_{10}(N)$$

| Split ($N$) | Loss per Port ($\text{dB}$) | Power per Port ($\%$) |
| :--- | :--- | :--- |
| **2-way** | $10 \log_{10}(2) \approx \mathbf{3.01\text{ dB}}$ | $50.0\%$ |
| **3-way** | $10 \log_{10}(3) \approx \mathbf{4.77\text{ dB}}$ | $33.3\%$ |
| **4-way** | $10 \log_{10}(4) \approx \mathbf{6.02\text{ dB}}$ | $25.0\%$ |
| **8-way** | $10 \log_{10}(8) \approx \mathbf{9.03\text{ dB}}$ | $12.5\%$ |
| **16-way** | $10 \log_{10}(16) \approx \mathbf{12.04\text{ dB}}$ | $6.25\%$ |

---

### Unequal 2-Way Reactive Split
Let the power ratio between output Port 2 and output Port 3 be $K = \frac{P_2}{P_3}$:

Power fractions of total input $P_1$:
$$\alpha_2 = \frac{P_2}{P_1} = \frac{K}{1 + K}, \quad \alpha_3 = \frac{P_3}{P_1} = \frac{1}{1 + K}$$

Insertion loss to each port:
$$\text{IL}_2\text{ (dB)} = -10 \log_{10}\left(\frac{K}{1 + K}\right)$$

$$\text{IL}_3\text{ (dB)} = -10 \log_{10}\left(\frac{1}{1 + K}\right)$$

---

### Resistive Power Dividers

#### 1. Symmetrical $N$-Way Resistive Star Divider (3-Resistor for $N=2$)
In a star divider, each of the $N+1$ ports is connected to a central common junction through a matching resistor $R$.

To ensure every port is matched to system impedance $Z_0$:
$$R = Z_0 \left(\frac{N - 1}{N + 1}\right)$$

- For a **2-way divider** ($N = 2$ outputs, 3 total ports):
  $$R = Z_0 \left(\frac{2 - 1}{2 + 1}\right) = \frac{Z_0}{3}$$
  In a $50\,\Omega$ system: $R = \frac{50}{3} \approx 16.67\,\Omega$.
- For a **3-way divider** ($N = 3$):
  $$R = Z_0 \left(\frac{3 - 1}{3 + 1}\right) = \frac{Z_0}{2} = 25.0\,\Omega$$

Insertion loss to each port:
$$\text{IL}_{\text{star}}\text{ (dB)} = 20 \log_{10}(N)$$
For $N = 2$: $\text{IL} = 20 \log_{10}(2) \approx \mathbf{6.02\text{ dB}}$ (Half voltage, quarter power per port; remaining $50\%$ dissipated as heat).

Port isolation between outputs:
$$\text{Isolation}_{\text{star}}\text{ (dB)} = 20 \log_{10}(N) = 6.02\text{ dB} \quad (\text{for } N=2)$$

---

#### 2. Two-Resistor (Delta / Power Splitter) Divider
Used in precision leveling loops and ratio-metric measurement setups:
- Two resistors of value $R = Z_0 = 50\,\Omega$ connected directly from the input node to the two output ports.
- Input port is matched only when both outputs are terminated. Output ports see $Z_0$ looking back into the generator when the source is matched.
- Insertion loss to each port: $6.02\text{ dB}$.

---

## 3. Parameter Specifications

### Input Parameters

| Parameter | Symbol | Unit | Typical Values | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Number of Outputs** | $N$ | integer | $2, 3, 4, 8$ | Number of output split ports |
| **Divider Architecture** | Type | enum | Reactive, Star, Delta | Physical network implementation |
| **System Impedance** | $Z_0$ | $\Omega$ | $50.0, 75.0$ | Characteristic port impedance |
| **Input Power** | $P_{\text{in}}$ | $\text{dBm}$ / $\text{W}$ | $+20\text{ dBm}$ ($100\text{ mW}$) | Total incident power at Port 1 |
| **Split Ratio (Unequal)** | $K = P_2/P_3$ | linear or $\text{dB}$ | $1.0$ ($0\text{ dB}$) | Output power ratio for 2-way unequal |

### Output Parameters

| Parameter | Symbol | Unit | Description | Derivation / Formula |
| :--- | :--- | :--- | :--- | :--- |
| **Insertion Loss** | $\text{IL}$ | $\text{dB}$ | Attenuation from input to each output | $10 \log_{10}(N)$ (reactive) or $20 \log_{10}(N)$ (resistive) |
| **Output Power** | $P_{\text{out},i}$ | $\text{dBm}$ / $\text{W}$ | Absolute power at each output port | $P_{\text{in}} - \text{IL}$ |
| **Dissipated Power** | $P_{\text{diss}}$ | $\text{W}$ / $\%$ | Power lost as thermal heat in resistors | $P_{\text{in}} - \sum P_{\text{out},i}$ |
| **Star Resistor** | $R_{\text{star}}$ | $\Omega$ | Internal star resistance | $Z_0(N-1)/(N+1)$ |
| **Port Isolation** | $I_{23}$ | $\text{dB}$ | Isolation between output branches | Specific to topology |

---

## 4. Architecture Comparison Matrix

| Feature | Lossless Reactive Divider | Resistive Star Divider | Resistive Delta (2-Resistor) |
| :--- | :--- | :--- | :--- |
| **Bandwidth** | Narrow to Octave ($\approx 20\text{--}100\%$) | Ultra-broadband (DC to $> 50\text{ GHz}$) | Ultra-broadband (DC to $> 50\text{ GHz}$) |
| **Insertion Loss (2-way)** | $\approx 3.01\text{ dB}$ | $6.02\text{ dB}$ | $6.02\text{ dB}$ |
| **Internal Power Loss** | $\approx 0\text{ dB}$ (Ohmic only) | $3.01\text{ dB}$ ($50\%$ heat) | $3.01\text{ dB}$ ($50\%$ heat) |
| **Output Port Isolation** | High ($> 20\text{ dB}$, with isolation R) | Poor ($6.02\text{ dB}$) | Poor ($6.02\text{ dB}$) |
| **All-Port Match** | Yes (all ports matched) | Yes (all ports matched) | Output ports matched only |
| **Best Application** | Transmitters, PAs, Antenna Arrays | DC-coupled instrumentation, Clock distribution | Precision ALC source leveling |

---

## 5. Application & Engineering Notes

### Resistive Divider Limitations as Power Combiners
- While a resistive divider works as a combiner, any out-of-phase power or amplitude mismatch between the combining signals is dissipated directly in the internal resistors.
- If two coherent in-phase signals of equal power ($P$) are combined in a 2-way 3-resistor star combiner, the output power is $P$ (not $2P$); half the total power ($P$) is dissipated in the resistors.
- For high-efficiency power combining in high-power solid-state transmitters, **reactive combiners** (such as Wilkinson or Gysel combiners) are essential.

### Power Dissipation in Resistors
When using resistive power dividers at elevated RF power:
- Each star resistor must be rated for:
  $$P_{R} = \frac{P_{\text{in}}}{N(N+1)}$$
- For a 2-way star divider at $P_{\text{in}} = 10\text{ W}$, each $16.67\,\Omega$ resistor dissipates $\approx 1.67\text{ W}$. Surface mount resistors must have adequate heat sinking to prevent thermal failure or resistance value drift.

---

## 6. Reference

- **everything RF Calculator**: [everythingrf.com/rf-calculators/power-divider-calculator](https://www.everythingrf.com/rf-calculators/power-divider-calculator)
