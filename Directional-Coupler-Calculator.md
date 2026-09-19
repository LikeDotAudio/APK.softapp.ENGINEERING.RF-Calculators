# Directional Coupler Calculator

A comprehensive RF engineering guide and calculator reference for determining coupling factor, directivity, isolation, transmitted through-line insertion loss, and power distributions in four-port directional couplers and dual directional couplers.

---

## 1. Overview & Physical Principles

A **directional coupler** is a passive, reciprocal four-port RF microwave component designed to sample a specified fraction of the RF power flowing in a transmission line in one direction while isolating power flowing in the reverse direction.

```
       Port 1 (Input) --------------> Port 2 (Through / Transmitted)
             |                               |
      (Coupled Line)                  (Coupled Line)
             |                               |
       Port 3 (Coupled) <------------ Port 4 (Isolated / Terminated)
```

The four standard ports are designated as follows:
1. **Port 1 (Input)**: Port where power enters the main line.
2. **Port 2 (Through / Transmitted)**: Main line output where the majority of power exits.
3. **Port 3 (Coupled)**: Coupled line output that samples forward-traveling power.
4. **Port 4 (Isolated)**: Port where reverse power would exit; in a 3-port directional coupler, Port 4 is permanently internally terminated with a matched $Z_0$ load.

---

## 2. Mathematical Formulas & Derivations

### Coupling Factor ($C$)
The coupling factor specifies the fraction of input power transferred to the coupled port:

$$C\text{ (dB)} = 10 \log_{10}\left(\frac{P_1}{P_3}\right) = -10 \log_{10}\left(\frac{P_3}{P_1}\right) = -20 \log_{10}(|S_{31}|)$$

Linear coupling ratio:
$$k^2 = \frac{P_3}{P_1} = 10^{-\frac{C\text{ (dB)}}{10}}$$

### Isolation ($I$)
Isolation specifies the ratio of input power to the unwanted power appearing at the isolated port when power is fed into Port 1:

$$I\text{ (dB)} = 10 \log_{10}\left(\frac{P_1}{P_4}\right) = -10 \log_{10}\left(\frac{P_4}{P_1}\right) = -20 \log_{10}(|S_{41}|)$$

### Directivity ($D$)
Directivity measures the ability of the coupler to distinguish between forward and reverse traveling waves:

$$D\text{ (dB)} = 10 \log_{10}\left(\frac{P_3}{P_4}\right) = I\text{ (dB)} - C\text{ (dB)}$$

$$I\text{ (dB)} = C\text{ (dB)} + D\text{ (dB)}$$

An ideal coupler has infinite directivity ($D \to \infty$, meaning $P_4 = 0$). Practical couplers offer directivity between $15\text{ dB}$ and $35\text{ dB}$.

### Main-Line Insertion Loss ($\text{IL}$)
Main line loss consists of two distinct components:
1. **Coupling Loss ($\text{IL}_{\text{theoretical}}$)**: The mandatory energy conservation loss due to power extracted into the coupled line.
2. **Dissipative Loss ($\text{Loss}_{\text{diss}}$)**: Heat lost due to conductor and dielectric attenuation.

#### Theoretical Coupling Loss (Lossless Coupler):
$$\text{IL}_{\text{theoretical}}\text{ (dB)} = -10 \log_{10}\left(1 - \frac{P_3}{P_1}\right) = -10 \log_{10}\left(1 - 10^{-\frac{C\text{ (dB)}}{10}}\right)$$

#### Total Main Line Insertion Loss:
$$\text{IL}_{\text{total}}\text{ (dB)} = \text{IL}_{\text{theoretical}}\text{ (dB)} + \text{Loss}_{\text{diss}}\text{ (dB)}$$

Through Port Power:
$$P_2 = P_1 \times 10^{-\frac{\text{IL}_{\text{total}}}{10}}$$

---

## 3. Parameter Specifications

### Input Parameters

| Parameter | Symbol | Unit Options | Typical Range | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Input Power** | $P_1$ | $\text{W}$ or $\text{dBm}$ | $+10 \dots +60\text{ dBm}$ | Incident RF power entering Port 1 |
| **Nominal Coupling** | $C$ | $\text{dB}$ | $3, 6, 10, 20, 30, 40\text{ dB}$ | Fraction of power diverted to coupled Port 3 |
| **Directivity** | $D$ | $\text{dB}$ | $15 \dots 35\text{ dB}$ | Discrimination between forward and reverse |
| *or* **Isolation** | $I$ | $\text{dB}$ | $25 \dots 65\text{ dB}$ | Attenuation to isolated Port 4 |
| **Dissipative Loss** | $L_{\text{diss}}$ | $\text{dB}$ | $0.05 \dots 0.5\text{ dB}$ | Ohmic and dielectric heat loss on the through path |

### Output Parameters

| Parameter | Symbol | Unit | Description | Derivation / Formula |
| :--- | :--- | :--- | :--- | :--- |
| **Coupled Power** | $P_3$ | $\text{dBm}$ / $\text{W}$ | RF power delivered to Port 3 | $P_{1,\text{dBm}} - C$ |
| **Through Power** | $P_2$ | $\text{dBm}$ / $\text{W}$ | RF power exiting Port 2 | $P_{1,\text{dBm}} - \text{IL}_{\text{total}}$ |
| **Isolated Power** | $P_4$ | $\text{dBm}$ / $\text{W}$ | Leakage power at Port 4 | $P_{1,\text{dBm}} - I$ |
| **Directivity** | $D$ | $\text{dB}$ | Coupler directional purity | $I - C$ |
| **Coupling Loss** | $\text{IL}_{\text{coup}}$ | $\text{dB}$ | Minimum theoretical main-line drop | $-10 \log_{10}(1 - 10^{-C/10})$ |
| **Total Insertion Loss** | $\text{IL}_{\text{total}}$ | $\text{dB}$ | Net attenuation from Port 1 to Port 2 | $\text{IL}_{\text{coup}} + L_{\text{diss}}$ |

---

## 4. Coupling Factor Benchmark Comparison

| Nominal Coupling ($C$) | Coupling Ratio ($P_3/P_1$) | Theoretical Coupling Loss ($\text{IL}_{\text{theo}}$) | Through Power ($P_2/P_1$) | Power Split Ratio |
| :--- | :--- | :--- | :--- | :--- |
| **$3.01\text{ dB}$** | $50.0\%$ | $3.01\text{ dB}$ | $50.0\%$ | $3\text{ dB}$ Hybrid / Equal Split |
| **$6.00\text{ dB}$** | $25.1\%$ | $1.26\text{ dB}$ | $74.9\%$ | $1:3$ Split |
| **$10.0\text{ dB}$** | $10.0\%$ | $0.46\text{ dB}$ | $90.0\%$ | $1:9$ Split |
| **$13.0\text{ dB}$** | $5.01\%$ | $0.22\text{ dB}$ | $94.99\%$ | $1:19$ Split |
| **$20.0\text{ dB}$** | $1.00\%$ | $0.044\text{ dB}$ | $99.00\%$ | Transceiver power monitoring |
| **$30.0\text{ dB}$** | $0.10\%$ | $0.0043\text{ dB}$ | $99.90\%$ | High power transmitter feedback |
| **$40.0\text{ dB}$** | $0.01\%$ | $0.0004\text{ dB}$ | $99.99\%$ | Kilowatt broadcast sampling |

---

## 5. Application & Engineering Notes

### Forward & Reverse Power Monitoring (Reflectometers)
A **Dual Directional Coupler** incorporates two back-to-back coupled sections:
- Section A couples the forward wave ($P_{\text{fwd}} = P_1 - C$).
- Section B couples the reverse wave ($P_{\text{rev}} = P_{\text{refl}} - C$).
- This enables precise calculation of load reflection coefficient $|\Gamma| = \sqrt{P_{\text{rev}} / P_{\text{fwd}}}$ and load VSWR directly while the transmitter operates online at full power.

### Effect of Coupler Directivity on VSWR Measurement Accuracy
Coupler directivity ($D$) limits the minimum reflection coefficient that can be accurately resolved:
- If an antenna has a return loss of $20\text{ dB}$ ($|\Gamma| = 0.10$) and the coupler has a directivity of only $20\text{ dB}$, the leakage from the forward wave into the reflected port is equal in magnitude to the actual reflected signal!
- Depending on their relative phase, the measured reflected power can vary between:
  $$|\Gamma_{\text{measured}}| = |\Gamma| \pm 10^{-\frac{D}{20}} = 0.10 \pm 0.10 \implies 0.00 \le |\Gamma_{\text{meas}}| \le 0.20$$
  The measured VSWR could appear anywhere between $1.0:1$ and $1.5:1$.
- **Design Rule**: For accurate VSWR monitoring, coupler directivity should exceed the anticipated load return loss by at least $10\text{ dB}$ to $15\text{ dB}$.

### Coupler Implementation Types
1. **Coupled Microstrip Lines**: Simple planar design on PCB; bandwidth is typically limited to $\approx 15\text{--}25\%$ for a single quarter-wave section due to unequal even- and odd-mode phase velocities.
2. **Stripline Lange Coupler**: Uses interdigital bonded fingers to achieve tight $3\text{ dB}$ coupling over octave bandwidths.
3. **Broadside Coupled Lines**: Microstrip traces stacked on adjacent dielectric layers; provides very tight coupling without tight sub-mil track gaps.
4. **Lumped Element Couplers**: Employ ferrite transformers; compact for HF/VHF applications up to $500\text{ MHz}$.

---

## 6. Reference

- **everything RF Calculator**: [everythingrf.com/rf-calculators/directional-coupler-calculator](https://www.everythingrf.com/rf-calculators/directional-coupler-calculator)
