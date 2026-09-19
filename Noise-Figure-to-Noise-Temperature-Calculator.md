# Noise Figure to Noise Temperature Calculator

## Description

The **Noise Figure to Noise Temperature Calculator** converts a system's or component's logarithmic Noise Figure ($\text{NF}$, in decibels) into its equivalent input noise temperature ($T_e$, in Kelvin). 

In RF, microwave, and satellite receiver front-ends, internal noise generation determines the weakest detectable signal. While Noise Figure is commonly cited for general RF components operating near room temperature, equivalent noise temperature ($T_e$) is the preferred metric in satellite communications, deep-space exploration, radio astronomy, and cryogenically cooled low-noise amplifiers (LNAs). When noise figures drop below $1\text{ dB}$, fractional decibel increments represent dramatic percentage changes in receiver noise power, which are expressed with far greater fidelity in Kelvin.

---

## Formula(s)

### Linear Noise Factor ($F$)

The linear noise factor $F$ is first computed from the logarithmic Noise Figure $\text{NF}_{\text{(dB)}}$:

$$F = 10^{\frac{\text{NF}_{\text{(dB)}}}{10}}$$

### Equivalent Input Noise Temperature ($T_e$)

The equivalent input noise temperature $T_e$ represents the temperature of an imaginary matched resistor at the input of an otherwise ideal noiseless device that produces the same output noise power as the actual noisy device:

$$T_e = T_0 (F - 1) = T_0 \left(10^{\frac{\text{NF}_{\text{(dB)}}}{10}} - 1\right)$$

Where:
* $T_e$ = Equivalent input noise temperature ($\text{K}$)
* $\text{NF}_{\text{(dB)}}$ = Noise Figure ($\text{dB}$)
* $F$ = Linear noise factor ($F \ge 1$)
* $T_0$ = Standard IEEE reference temperature ($290\text{ K} \approx 16.85^\circ\text{C} = 62.33^\circ\text{F}$)

### Noise Power Spectral Density ($N_0$)

The added noise power per unit bandwidth generated internally by the device is:

$$N_0 = k \cdot T_e \quad [\text{W/Hz}]$$

$$N_{0\text{(dBm/Hz)}} = -174 + 10 \log_{10}\left(\frac{T_e}{290}\right)$$

Where $k = 1.380649 \times 10^{-23}\text{ J/K}$ (Boltzmann's constant).

---

## Input Parameters

| Parameter | Symbol | Unit | Default | Description |
| :--- | :---: | :---: | :---: | :--- |
| Noise Figure | $\text{NF}$ | $\text{dB}$ | — | Logarithmic ratio of SNR at input to SNR at output ($\ge 0\text{ dB}$). |
| Reference Temperature | $T_0$ | $\text{K}$ | $290\text{ K}$ | Standard baseline noise temperature defined by IEEE. |

---

## Output Parameters

| Parameter | Symbol | Unit | Description |
| :--- | :---: | :---: | :--- |
| Equivalent Noise Temp | $T_e$ | $\text{K}$ | Fictitious input source temperature producing identical noise power. |
| Linear Noise Factor | $F$ | Dimensionless | Ratio of total available output noise power to that from input source. |
| Noise Temp in Celsius | $T_{e(^\circ\text{C})}$ | $^\circ\text{C}$ | Noise temperature expressed in degrees Celsius ($T_e - 273.15$). |
| Added Noise Density | $N_0$ | $\text{dBm/Hz}$ | Input-referred added thermal noise spectral density. |

---

## Reference Table: Noise Figure vs. Noise Temperature ($T_0 = 290\text{ K}$)

| Noise Figure ($\text{NF}$) | Linear Noise Factor ($F$) | Noise Temperature ($T_e$) | Common RF Domain / Component Type |
| :---: | :---: | :---: | :--- |
| $0.10\text{ dB}$ | $1.0233$ | $6.75\text{ K}$ | Cryogenically cooled InP HEMT (Radio Astronomy / DSN) |
| $0.20\text{ dB}$ | $1.0471$ | $13.67\text{ K}$ | High-performance cryogenic C/X-band space ground LNA |
| $0.35\text{ dB}$ | $1.0839$ | $24.34\text{ K}$ | High-end Ku/Ka-band satcom uncooled LNA / LNB |
| $0.50\text{ dB}$ | $1.1220$ | $35.39\text{ K}$ | Premium uncooled GaAs / GaN cellular base station LNA |
| $0.80\text{ dB}$ | $1.2023$ | $58.66\text{ K}$ | Commercial satellite TV LNB / GPS receiver front-end |
| $1.00\text{ dB}$ | $1.2589$ | $75.09\text{ K}$ | Standard low-noise cellular / Wi-Fi front-end amplifier |
| $1.50\text{ dB}$ | $1.4125$ | $119.64\text{ K}$ | Good general-purpose RF microwave amplifier |
| $2.00\text{ dB}$ | $1.5849$ | $169.62\text{ K}$ | Wideband microwave amplifier (DC - 18 GHz) |
| $3.00\text{ dB}$ | $1.9953$ | $288.63\text{ K}$ | Typical intermediate-stage gain block ($\approx 1\times T_0$) |
| $5.00\text{ dB}$ | $3.1623$ | $627.06\text{ K}$ | Integrated receiver RF transceiver chip (direct conversion) |
| $10.00\text{ dB}$ | $10.000$ | $2610.0\text{ K}$ | High linearity mixer or lossy passive stage |

---

## Application Notes

1. **Why Noise Temperature is Critical Below $1\text{ dB}$:**
   In low-noise applications such as deep space communication and earth exploration satellites, small fractions of a decibel in Noise Figure represent enormous performance differences. For example:
   * Improving $\text{NF}$ from $0.6\text{ dB}$ ($43.0\text{ K}$) to $0.3\text{ dB}$ ($20.7\text{ K}$) cuts added noise power in half ($\Delta T_e = 22.3\text{ K}$ reduction).
   * Evaluating components in Kelvin provides higher resolution and linearity for system modeling than decibels.

2. **Satellite Earth Station $G/T$ Calculation:**
   The primary figure of merit for an earth station receiving system is the gain-to-noise-temperature ratio ($G/T$ in $\text{dB/K}$):
   $$G/T = G_{\text{antenna(dBi)}} - 10 \log_{10}(T_{\text{sys}})$$
   Where the total system noise temperature ($T_{\text{sys}}$) combines antenna noise temperature ($T_{\text{ant}}$, from cosmic background, atmosphere, and ground spillover) and receiver noise temperature ($T_e$):
   $$T_{\text{sys}} = T_{\text{ant}} + T_e$$

3. **Cascaded Noise Temperature (Friis Formula):**
   In a multi-stage receiver chain, the overall noise temperature referred to the receiver input is computed linearly using stage gain ($G_i$, linear) and noise temperature ($T_{ei}$):
   $$T_{\text{cascade}} = T_{e1} + \frac{T_{e2}}{G_1} + \frac{T_{e3}}{G_1 G_2} + \dots + \frac{T_{en}}{\prod_{i=1}^{n-1} G_i}$$
   This demonstrates that the noise temperature of the first stage ($T_{e1}$) dominates total receiver sensitivity if the first-stage gain ($G_1$) is sufficiently high ($\ge 15\text{ to } 20\text{ dB}$).

4. **Passive Attenuator Noise Contribution:**
   For a passive attenuator or cable with insertion loss $L$ (where $L > 1$ linear, or $L_{\text{dB}} > 0$) operating at physical ambient temperature $T_{\text{phys}}$:
   $$T_{e,\text{attenuator}} = T_{\text{phys}} (L - 1)$$
   If $T_{\text{phys}} = T_0 = 290\text{ K}$, then $\text{NF} = L_{\text{dB}}$. A cable with just $0.5\text{ dB}$ loss placed *before* an LNA increases system noise temperature by $35.4\text{ K}$, devastating system sensitivity.

---

## References

* **everything RF Calculator:** [Noise Figure to Noise Temperature Calculator on everything RF](https://www.everythingrf.com/rf-calculators/noise-figure-to-noise-temperature)
