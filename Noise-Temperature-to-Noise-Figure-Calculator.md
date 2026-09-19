# Noise Temperature to Noise Figure Calculator

## Description

The **Noise Temperature to Noise Figure Calculator** converts an equivalent input noise temperature ($T_e$, in Kelvin) into its corresponding logarithmic Noise Figure ($\text{NF}$, in decibels) and linear Noise Factor ($F$).

Noise temperature is widely used in radio astronomy, satellite communications, and cryogenic microwave engineering to quantify extremely low levels of internally generated noise. However, standard RF link budgets, cascade spreadsheets, RF component datasheets, and regulatory compliance standards typically require noise specifications to be expressed as a Noise Figure ($\text{dB}$). This calculator bridges this gap by converting Kelvin noise temperatures into standard decibel-based noise figures relative to the IEEE reference temperature $T_0 = 290\text{ K}$.

---

## Formula(s)

### Linear Noise Factor ($F$)

The linear noise factor $F$ expresses the ratio of total input-referred noise power to the thermal noise of a source resistor at standard reference temperature $T_0$:

$$F = 1 + \frac{T_e}{T_0}$$

Where:
* $T_e$ = Equivalent input noise temperature ($\text{K}$)
* $T_0$ = IEEE standard reference noise temperature ($290\text{ K} \approx 16.85^\circ\text{C} = 62.33^\circ\text{F}$)

### Noise Figure ($\text{NF}$) in Decibels

Converting the linear noise factor to a logarithmic decibel scale:

$$\text{NF}_{\text{(dB)}} = 10 \log_{10}(F) = 10 \log_{10}\left(1 + \frac{T_e}{T_0}\right)$$

### Generalized Reference Temperature Formula

When specifying noise figure relative to an arbitrary ambient or operational temperature $T_{\text{ref}}$:

$$\text{NF}_{\text{actual(dB)}} = 10 \log_{10}\left(1 + \frac{T_e}{T_{\text{ref}}}\right)$$

---

## Input Parameters

| Parameter | Symbol | Unit | Default | Description |
| :--- | :---: | :---: | :---: | :--- |
| Equivalent Noise Temp | $T_e$ | $\text{K}$ | — | Effective noise temperature of the device under test ($T_e \ge 0\text{ K}$). |
| Reference Temperature | $T_0$ | $\text{K}$ | $290\text{ K}$ | Baseline reference temperature standard ($290\text{ K}$ per IEEE). |

---

## Output Parameters

| Parameter | Symbol | Unit | Description |
| :--- | :---: | :---: | :--- |
| Noise Figure | $\text{NF}$ | $\text{dB}$ | Logarithmic noise figure referenced to $T_0$. |
| Linear Noise Factor | $F$ | Dimensionless | Linear ratio ($F \ge 1.0$). |
| Noise Temp in Celsius | $T_{(^\circ\text{C})}$ | $^\circ\text{C}$ | Equivalent physical temperature in Celsius ($T_e - 273.15$). |
| Input Thermal Noise Density | $N_0$ | $\text{dBm/Hz}$ | Input noise power spectral density ($10 \log_{10}(k T_e / 1\text{ mW})$). |

---

## Reference Table: Noise Temperature ($T_e$) to Noise Figure ($\text{NF}$) ($T_0 = 290\text{ K}$)

| Equivalent Noise Temp ($T_e$) | Linear Noise Factor ($F$) | Noise Figure ($\text{NF}$) | Typical Application / Technology |
| :---: | :---: | :---: | :--- |
| $2.73\text{ K}$ | $1.0094$ | $0.041\text{ dB}$ | Cosmic Microwave Background (CMB) radiation floor |
| $10\text{ K}$ | $1.0345$ | $0.147\text{ dB}$ | Cryogenic liquid Helium (4.2 K) cooled MASER / SIS mixer |
| $25\text{ K}$ | $1.0862$ | $0.359\text{ dB}$ | Space-borne radiometer / Deep Space Network (DSN) 70m dish LNA |
| $50\text{ K}$ | $1.1724$ | $0.691\text{ dB}$ | Commercial satellite earth terminal X-band LNA |
| $75\text{ K}$ | $1.2586$ | $0.999\text{ dB}$ | Threshold for sub-1 dB commercial GaAs pHEMT LNA |
| $100\text{ K}$ | $1.3448$ | $1.287\text{ dB}$ | GPS / GNSS active antenna receiver front-end |
| $150\text{ K}$ | $1.5172$ | $1.811\text{ dB}$ | Cellular 5G NR mid-band massive MIMO transceiver |
| $200\text{ K}$ | $1.6897$ | $2.278\text{ dB}$ | Wi-Fi 6E/7 integrated RF front-end module (FEM) |
| $290\text{ K}$ | $2.0000$ | $3.010\text{ dB}$ | Input noise power equals standard room-temperature thermal noise |
| $500\text{ K}$ | $2.7241$ | $4.352\text{ dB}$ | Broadband RF amplifier (0.1 - 20 GHz) |
| $1000\text{ K}$ | $4.4483$ | $6.482\text{ dB}$ | Direct-conversion I/Q demodulator IC |
| $2900\text{ K}$ | $11.0000$ | $10.414\text{ dB}$ | High-level double-balanced diode mixer |

---

## Application Notes

1. **The Y-Factor Measurement Method:**
   Noise figure meters and microwave spectrum analyzers calculate Noise Figure by measuring noise temperature via the **Y-factor method**. A calibrated noise source is switched between a hot state ($T_{\text{hot}}$, noise diode ON) and a cold state ($T_{\text{cold}}$, noise diode OFF):
   $$Y = \frac{N_{\text{hot}}}{N_{\text{cold}}}$$
   The receiver's equivalent noise temperature $T_e$ is extracted directly from the physical temperatures:
   $$T_e = \frac{T_{\text{hot}} - Y \cdot T_{\text{cold}}}{Y - 1}$$
   Once $T_e$ is determined, this calculator's formula converts $T_e$ into the device's Noise Figure:
   $$\text{NF}_{\text{(dB)}} = 10 \log_{10}\left(1 + \frac{T_e}{290\text{ K}}\right)$$

2. **Minimum Detectable Signal (MDS) / Receiver Sensitivity:**
   Converting noise temperature to Noise Figure simplifies sensitivity estimation across arbitrary channel bandwidths ($B$):
   $$P_{\text{sens(dBm)}} = -174\text{ dBm/Hz} + 10 \log_{10}(B\text{ [Hz]}) + \text{NF}_{\text{(dB)}} + \text{SNR}_{\text{min(dB)}}$$
   Where $-174\text{ dBm/Hz}$ represents thermal noise density at $T_0 = 290\text{ K}$ ($10 \log_{10}(k T_0 \cdot 1000)$).

3. **Total Receiver Noise in Radio Astronomy & Deep Space:**
   When pointing an antenna at cold sky, the antenna temperature $T_A$ may be only $10\text{ to } 30\text{ K}$ (well below $290\text{ K}$). Computing the system sensitivity requires summing physical temperatures before calculating overall equivalent SNR:
   $$T_{\text{system}} = T_{\text{antenna}} + T_e$$
   Using Noise Figure directly in such ultra-cold environments can lead to errors if the engineer assumes the input noise source is at $290\text{ K}$.

4. **Temperature Drift in Field Deployments:**
   Active semiconductor devices exhibit degraded noise performance as temperature rises (typically $+0.01\text{ to }+0.02\text{ dB/}^\circ\text{C}$). If an LNA with $T_e = 75\text{ K}$ at $290\text{ K}$ operates inside an outdoor enclosure at $+65^\circ\text{C}$ ($338\text{ K}$), $T_e$ increases, resulting in a higher overall Noise Figure.

---

## References

* **everything RF Calculator:** [Noise Temperature to Noise Figure Calculator on everything RF](https://www.everythingrf.com/rf-calculators/noise-temperature-to-noise-figure)
