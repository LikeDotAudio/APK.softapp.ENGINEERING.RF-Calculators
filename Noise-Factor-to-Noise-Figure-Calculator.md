# Noise Factor to Noise Figure Calculator

## Description

The **Noise Factor to Noise Figure Calculator** converts the linear Noise Factor ($F$, a unitless power ratio) into the logarithmic Noise Figure ($\text{NF}$, expressed in decibels).

In RF and microwave system design, any active or passive network degrades the signal-to-noise ratio ($\text{SNR}$) of an incoming signal by adding internally generated thermal and semiconductor noise. Noise Factor ($F$) quantifies this degradation as a linear ratio of input $\text{SNR}$ to output $\text{SNR}$. Because cascaded system analysis (e.g., Friis' formula) requires linear mathematics, conversions between linear Noise Factor ($F$) and logarithmic Noise Figure ($\text{NF}$) are performed repeatedly during receiver chain architecture and simulation.

---

## Formula(s)

### Fundamental Definition of Noise Factor ($F$)

Noise Factor $F$ is defined as the ratio of available Signal-to-Noise Ratio at the input port to the available Signal-to-Noise Ratio at the output port:

$$F = \frac{\text{SNR}_{\text{in}}}{\text{SNR}_{\text{out}}} = \frac{S_{\text{in}} / N_{\text{in}}}{S_{\text{out}} / N_{\text{out}}}$$

Assuming an available linear power gain $G = \frac{S_{\text{out}}}{S_{\text{in}}}$ and standard input thermal noise $N_{\text{in}} = k T_0 B$:

$$F = \frac{N_{\text{out}}}{G \cdot N_{\text{in}}} = \frac{N_{\text{out}}}{G \cdot k T_0 B}$$

Where:
* $S_{\text{in}}, S_{\text{out}}$ = Available input and output signal power ($\text{W}$)
* $N_{\text{in}}, N_{\text{out}}$ = Available input and output noise power ($\text{W}$)
* $G$ = Available power gain of the stage (dimensionless linear ratio)
* $k = 1.380649 \times 10^{-23}\text{ J/K}$ (Boltzmann's constant)
* $T_0 = 290\text{ K}$ (Standard reference temperature)
* $B$ = System noise bandwidth ($\text{Hz}$)

### Conversion to Noise Figure ($\text{NF}$)

The logarithmic Noise Figure $\text{NF}_{\text{(dB)}}$ is obtained by taking $10$ times the base-10 logarithm of the linear Noise Factor:

$$\text{NF}_{\text{(dB)}} = 10 \log_{10}(F)$$

Using logarithmic properties with the $\text{SNR}$ definition:

$$\text{NF}_{\text{(dB)}} = 10 \log_{10}\left(\frac{\text{SNR}_{\text{in}}}{\text{SNR}_{\text{out}}}\right) = \text{SNR}_{\text{in(dB)}} - \text{SNR}_{\text{out(dB)}}$$

### Inverse Conversion

To recover linear Noise Factor from a datasheet Noise Figure specification:

$$F = 10^{\frac{\text{NF}_{\text{(dB)}}}{10}}$$

---

## Input Parameters

| Parameter | Symbol | Unit | Typical Range | Description |
| :--- | :---: | :---: | :---: | :--- |
| Noise Factor | $F$ | Dimensionless ratio | $\ge 1.0$ | Linear ratio of input SNR to output SNR. An ideal noiseless network has $F = 1.0$. Real components have $F > 1.0$. |

---

## Output Parameters

| Parameter | Symbol | Unit | Description |
| :--- | :---: | :---: | :--- |
| Noise Figure | $\text{NF}$ | $\text{dB}$ | Logarithmic expression of SNR degradation through the network. |
| Excess Noise Factor | $F - 1$ | Dimensionless | Fractional noise added exclusively by the internal network circuitry. |
| Equivalent Noise Temp | $T_e$ | $\text{K}$ | Equivalent noise temperature referred to input: $T_e = 290 \times (F - 1)$. |
| SNR Degradation | $\Delta\text{SNR}$ | $\text{dB}$ | Reduction in SNR incurred across the component ($\text{SNR}_{\text{in}} - \text{SNR}_{\text{out}}$). |

---

## Quick Reference Conversion Table

| Linear Noise Factor ($F$) | Logarithmic Noise Figure ($\text{NF}$) | Equivalent Noise Temp ($T_e$) | Notes / Typical Stage |
| :---: | :---: | :---: | :--- |
| $1.000$ | $0.00\text{ dB}$ | $0.0\text{ K}$ | Ideal theoretical noiseless component |
| $1.050$ | $0.21\text{ dB}$ | $14.5\text{ K}$ | State-of-the-art cryogenic LNA |
| $1.122$ | $0.50\text{ dB}$ | $35.4\text{ K}$ | Ultra-low-noise GaAs/GaN discrete FET front-end |
| $1.259$ | $1.00\text{ dB}$ | $75.1\text{ K}$ | High-performance sub-6 GHz commercial LNA MMIC |
| $1.413$ | $1.50\text{ dB}$ | $119.8\text{ K}$ | Standard low-noise cellular/Wi-Fi receiver front-end |
| $1.585$ | $2.00\text{ dB}$ | $169.6\text{ K}$ | Typical intermediate RF amplifier block |
| $2.000$ | $3.01\text{ dB}$ | $290.0\text{ K}$ | Added device noise equals standard room thermal noise |
| $3.162$ | $5.00\text{ dB}$ | $627.1\text{ K}$ | Integrated silicon CMOS RF receiver chain |
| $3.981$ | $6.00\text{ dB}$ | $864.5\text{ K}$ | Direct conversion mixer or lossy filter stage |
| $10.000$ | $10.00\text{ dB}$ | $2610.0\text{ K}$ | $10\text{ dB}$ passive attenuator or high-level mixer |
| $20.000$ | $13.01\text{ dB}$ | $5510.0\text{ K}$ | High-speed ADC front-end stage |

---

## Application Notes

1. **Friis' Formula for Cascaded Noise Figures:**
   While Noise Figures in $\text{dB}$ are standard for reports and datasheets, multi-stage cascade equations **must** be executed in linear units ($F$ and linear gain $G$):
   $$F_{\text{cascade}} = F_1 + \frac{F_2 - 1}{G_1} + \frac{F_3 - 1}{G_1 G_2} + \frac{F_4 - 1}{G_1 G_2 G_3} + \dots$$
   **Step-by-step workflow:**
   1. Convert each stage's $\text{NF}_i\text{ (dB)}$ to linear $F_i = 10^{\text{NF}_i / 10}$.
   2. Convert each stage's gain $G_{i\text{(dB)}}$ to linear $G_i = 10^{G_{i\text{(dB)}} / 10}$.
   3. Calculate total cascade noise factor $F_{\text{cascade}}$.
   4. Convert back to decibels: $\text{NF}_{\text{cascade(dB)}} = 10 \log_{10}(F_{\text{cascade}})$.

2. **Noise Match vs. Power Match in LNAs:**
   In RF amplifier design, the source reflection coefficient that yields maximum power gain ($\Gamma_S = \Gamma_{\text{in}}^*$, conjugate match) is generally **different** from the source reflection coefficient that minimizes the noise factor ($\Gamma_{\text{opt}}$):
   $$F = F_{\text{min}} + \frac{4 R_n}{Z_0} \frac{|\Gamma_S - \Gamma_{\text{opt}}|^2}{(1 - |\Gamma_S|^2) |1 + \Gamma_{\text{opt}}|^2}$$
   Where $F_{\text{min}}$ is the minimum achievable noise factor, $R_n$ is the equivalent noise resistance, and $\Gamma_{\text{opt}}$ is the optimum source reflection coefficient. RF designers use noise circles on Smith charts to trade off input return loss (VSWR) against minimum Noise Figure.

3. **Passive Lossy Networks at Room Temperature:**
   For a passive attenuator, filter, or cable with insertion loss $L$ ($L > 1$ linear, $L_{\text{dB}} > 0$) at ambient temperature $T_0 = 290\text{ K}$:
   $$F = L \implies \text{NF}_{\text{(dB)}} = L_{\text{dB}}$$
   A $3\text{ dB}$ attenuator has a linear noise factor $F = 2.0$, degrading the signal-to-noise ratio by exactly $3\text{ dB}$.

---

## References

* **everything RF Calculator:** [Noise Factor to Noise Figure Calculator on everything RF](https://www.everythingrf.com/rf-calculators/noise-factor-to-noise-figure)
