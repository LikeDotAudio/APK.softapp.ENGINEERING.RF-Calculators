# PPM to Hz Calculator

## Description

The **PPM to Hz Calculator** converts frequency tolerance, stability, or offset specified in **Parts Per Million (PPM)** into absolute frequency deviation ($\Delta f$) expressed in Hertz ($\text{Hz}$), kilohertz ($\text{kHz}$), or megahertz ($\text{MHz}$).

In RF systems, clock distribution, digital signal processing, and audio/video synchronization (e.g., PTP IEEE 1588, Word Clock, AES67, Dante), frequency references such as quartz crystal oscillators (XOs), temperature-compensated crystal oscillators (TCXOs), and oven-controlled crystal oscillators (OCXOs) are rated by their frequency accuracy in PPM. Determining the absolute frequency error in Hertz is critical for analyzing carrier frequency offset (CFO), receiver intermediate frequency (IF) filter passbands, phase-locked loop (PLL) tracking ranges, and adjacent channel interference.

---

## Formula(s)

### Absolute Frequency Offset ($\Delta f$)

The frequency deviation in Hertz is calculated by multiplying the nominal center frequency ($f_0$) by the tolerance in parts per million:

$$\Delta f_{\text{(Hz)}} = f_0 \times \frac{\text{PPM}}{10^6}$$

Where:
* $\Delta f_{\text{(Hz)}}$ = Absolute frequency offset ($\text{Hz}$)
* $f_0$ = Nominal center/carrier frequency ($\text{Hz}$)
* $\text{PPM}$ = Frequency tolerance or offset in parts per million ($\text{PPM}$)

### Frequency Bounds

The permissible frequency limits resulting from a symmetrical $\pm\text{PPM}$ tolerance are:

$$f_{\text{max}} = f_0 + \Delta f = f_0 \left(1 + \frac{\text{PPM}}{10^6}\right)$$

$$f_{\text{min}} = f_0 - \Delta f = f_0 \left(1 - \frac{\text{PPM}}{10^6}\right)$$

### Inverse Relationship (Hz to PPM)

To determine the PPM offset from a measured frequency difference $\Delta f$:

$$\text{PPM} = \frac{\Delta f}{f_0} \times 10^6$$

### Related Unit Relationships

* **Parts Per Billion ($\text{PPB}$):**
  $$\text{PPB} = \text{PPM} \times 10^3 = \frac{\Delta f}{f_0} \times 10^9$$

* **Percentage Tolerance ($\%$):**
  $$\text{Tolerance}_{\text{(\%)}} = \frac{\text{PPM}}{10{,}000} = \frac{\text{PPM}}{10^4}$$
  *(e.g., $100\text{ PPM} = 0.01\%$, $10\text{ PPM} = 0.001\%$)*

---

## Input Parameters

| Parameter | Symbol | Unit | Typical Range | Description |
| :--- | :---: | :---: | :---: | :--- |
| Nominal Frequency | $f_0$ | $\text{Hz, kHz, MHz, GHz}$ | $> 0$ | Nominal center, carrier, or clock frequency. |
| Frequency Stability/Offset | $\text{PPM}$ | $\text{PPM}$ | $\pm 0.001 \text{ to } \pm 100\text{ PPM}$ | Relative frequency tolerance specified in parts per million. |

---

## Output Parameters

| Parameter | Symbol | Unit | Description |
| :--- | :---: | :---: | :--- |
| Frequency Deviation | $\Delta f$ | $\text{Hz, kHz, MHz}$ | Absolute maximum frequency deviation from nominal. |
| Maximum Frequency | $f_{\text{max}}$ | $\text{Hz, kHz, MHz, GHz}$ | Upper operational frequency limit ($f_0 + \Delta f$). |
| Minimum Frequency | $f_{\text{min}}$ | $\text{Hz, kHz, MHz, GHz}$ | Lower operational frequency limit ($f_0 - \Delta f$). |
| Tolerance in Percent | $\%$ | $\%$ | Frequency deviation expressed as a percentage of $f_0$. |
| Tolerance in PPB | $\text{PPB}$ | $\text{PPB}$ | Deviation expressed in parts per billion ($10^{-9}$). |

---

## Reference Table: Common Oscillator Accuracies Across Frequencies

| Oscillator Technology | Typical Stability | Dev at $10\text{ MHz}$ | Dev at $24.576\text{ MHz}$ (Audio) | Dev at $915\text{ MHz}$ (ISM) | Dev at $2.45\text{ GHz}$ (Wi-Fi) | Dev at $28\text{ GHz}$ (5G mmW) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Standard Quartz (XO)** | $\pm 50\text{ PPM}$ | $\pm 500\text{ Hz}$ | $\pm 1228.8\text{ Hz}$ | $\pm 45.75\text{ kHz}$ | $\pm 122.5\text{ kHz}$ | $\pm 1.40\text{ MHz}$ |
| **Tight Tolerance XO** | $\pm 20\text{ PPM}$ | $\pm 200\text{ Hz}$ | $\pm 491.5\text{ Hz}$ | $\pm 18.30\text{ kHz}$ | $\pm 49.0\text{ kHz}$ | $\pm 560.0\text{ kHz}$ |
| **Standard TCXO** | $\pm 2.5\text{ PPM}$ | $\pm 25\text{ Hz}$ | $\pm 61.4\text{ Hz}$ | $\pm 2.29\text{ kHz}$ | $\pm 6.13\text{ kHz}$ | $\pm 70.0\text{ kHz}$ |
| **Precision TCXO** | $\pm 0.5\text{ PPM}$ | $\pm 5.0\text{ Hz}$ | $\pm 12.3\text{ Hz}$ | $\pm 457.5\text{ Hz}$ | $\pm 1.23\text{ kHz}$ | $\pm 14.0\text{ kHz}$ |
| **Standard OCXO** | $\pm 0.05\text{ PPM}$ ($50\text{ PPB}$) | $\pm 0.5\text{ Hz}$ | $\pm 1.23\text{ Hz}$ | $\pm 45.8\text{ Hz}$ | $\pm 122.5\text{ Hz}$ | $\pm 1.40\text{ kHz}$ |
| **Precision OCXO** | $\pm 0.005\text{ PPM}$ ($5\text{ PPB}$) | $\pm 0.05\text{ Hz}$ | $\pm 0.12\text{ Hz}$ | $\pm 4.58\text{ Hz}$ | $\pm 12.25\text{ Hz}$ | $\pm 140.0\text{ Hz}$ |
| **Rubidium Atomic Clock** | $\pm 0.0001\text{ PPM}$ ($0.1\text{ PPB}$) | $\pm 1.0\text{ mHz}$ | $\pm 2.46\text{ mHz}$ | $\pm 91.5\text{ mHz}$ | $\pm 245.0\text{ mHz}$ | $\pm 2.80\text{ Hz}$ |

---

## Application Notes

1. **Carrier Frequency Offset (CFO) in Wireless Receivers:**
   In digital communications (OFDM, QAM, FSK), if the transmitter oscillator is at $+20\text{ PPM}$ and the receiver oscillator is at $-20\text{ PPM}$, the net Carrier Frequency Offset is $40\text{ PPM}$:
   $$\Delta f_{\text{worst-case}} = 2.45\text{ GHz} \times \frac{40}{10^6} = 98\text{ kHz}$$
   In OFDM systems (e.g., Wi-Fi 802.11ax), subcarrier spacing can be as narrow as $78.125\text{ kHz}$. A $98\text{ kHz}$ CFO exceeds the subcarrier spacing, causing severe Inter-Carrier Interference (ICI) and total demodulation failure unless automatic frequency correction (AFC) tracking loops can acquire the offset.

2. **Network Audio & PTP Synchronization (AES67 / Dante / ST 2110-30):**
   Professional digital audio systems sample at rates such as $48\text{ kHz}$ or $96\text{ kHz}$, derived from master clock oscillators running at $24.576\text{ MHz}$ ($512 \times 48\text{ kHz}$).
   * A clock drift of $\pm 20\text{ PPM}$ corresponds to $\Delta f = \pm 0.96\text{ Hz}$ at $48\text{ kHz}$.
   * Over time, an uncoordinated $20\text{ PPM}$ difference between two audio devices causes a slip of $20\text{ microseconds}$ per second—leading to buffer overrun/underrun clicks and pops every $50\text{ seconds}$ without sample rate conversion or PTP (IEEE 1588-2008) grandmaster lock.

3. **PLL Tracking and Loop Bandwidth:**
   Phase-Locked Loops (PLLs) require an initial frequency error within their pull-in and capture range. Calculating $\Delta f$ allows the RF synthesizer architect to ensure that the loop bandwidth and phase detector range accommodate the worst-case initial oscillator deviation across temperature and aging.

4. **Narrowband IoT and LoRaWAN Limits:**
   In narrowband long-range systems like LoRa (using bandwidths as narrow as $125\text{ kHz}$ or $7.8\text{ kHz}$) and NB-IoT, carrier drift must remain well within a fraction of the receiver channel bandwidth. At $915\text{ MHz}$, a standard $\pm 20\text{ PPM}$ crystal drifts $\pm 18.3\text{ kHz}$, which exceeds the narrowest LoRa bandwidths. Consequently, LoRa designs typically require TCXOs rated at $\le \pm 1.5\text{ PPM}$.

---

## References

* **everything RF Calculator:** [PPM to Hz Calculator on everything RF](https://www.everythingrf.com/rf-calculators/ppm-to-hz)
