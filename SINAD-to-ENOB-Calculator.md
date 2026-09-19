# SINAD to ENOB Calculator

## Description

The **SINAD to ENOB Calculator** converts the Signal-to-Noise and Distortion ratio ($\text{SINAD}$, also designated as $\text{SNDR}$) into the **Effective Number of Bits (ENOB)** for Analog-to-Digital Converters (ADCs), Digital-to-Analog Converters (DACs), and digital RF receiver digitizers.

While data converter datasheets prominently advertise nominal physical resolution (e.g., $12\text{-bit}$, $14\text{-bit}$, or $16\text{-bit}$), no physical converter exhibits ideal theoretical quantization performance across its entire Nyquist bandwidth. Non-linearities, circuit thermal noise, sampling clock aperture jitter, and harmonic spurs degrade dynamic performance. ENOB provides an objective measure of true converter fidelity by mapping the measured SINAD of a real converter to the resolution of an ideal, distortion-free quantization system.

---

## Formula(s)

### Ideal ADC Signal-to-Noise Ratio Derivation

For an ideal $N$-bit quantizer excited by a full-scale sinusoidal input spanning $-V_{\text{FS}}/2$ to $+V_{\text{FS}}/2$:

* The root-mean-square (RMS) signal voltage is:
  $$V_{\text{signal,RMS}} = \frac{V_{\text{FS}}}{2\sqrt{2}}$$
* The quantization step size is $q = \frac{V_{\text{FS}}}{2^N}$.
* Assuming uniform quantization error distributed over $[-q/2, +q/2]$, the RMS quantization noise voltage is:
  $$V_{\text{noise,RMS}} = \frac{q}{\sqrt{12}} = \frac{V_{\text{FS}}}{2^N \sqrt{12}}$$
* Taking the ratio of signal power to quantization noise power:
  $$\text{SNR}_{\text{ideal}} = \frac{V_{\text{signal,RMS}}^2}{V_{\text{noise,RMS}}^2} = \frac{V_{\text{FS}}^2 / 8}{V_{\text{FS}}^2 / (12 \cdot 2^{2N})} = \frac{12 \cdot 2^{2N}}{8} = 1.5 \times 2^{2N}$$
* Expressed in decibels ($\text{dB}$):
  $$\text{SNR}_{\text{ideal(dB)}} = 10 \log_{10}(1.5 \times 2^{2N}) = 10 \log_{10}(1.5) + 20 \log_{10}(2) \cdot N$$
  $$\text{SNR}_{\text{ideal(dB)}} \approx 1.761 + 6.0206 \cdot N \approx 6.02 \cdot N + 1.76$$

### ENOB from Measured SINAD

Substituting the measured converter $\text{SINAD}$ in place of ideal $\text{SNR}$ and solving for $N$:

$$\text{ENOB} = \frac{\text{SINAD}_{\text{(dB)}} - 1.76}{6.02}$$

Where:
* $\text{ENOB}$ = Effective Number of Bits (bits)
* $\text{SINAD}_{\text{(dB)}}$ = Measured Signal-to-Noise and Distortion ratio ($\text{dB}$ or $\text{dBFS}$)
* $6.02 \approx 20 \log_{10}(2)$ = $\text{dB}$ per bit of dynamic range
* $1.76 \approx 10 \log_{10}(1.5)$ = Correction factor for full-scale sinusoidal input

### Inverse Formula (SINAD from ENOB)

$$\text{SINAD}_{\text{(dB)}} = 6.02 \cdot \text{ENOB} + 1.76$$

### Composition of SINAD

$\text{SINAD}$ accounts for both wideband noise and harmonic distortion components:

$$\text{SINAD} = \frac{P_{\text{signal}} + P_{\text{noise}} + P_{\text{distortion}}}{P_{\text{noise}} + P_{\text{distortion}}}$$

In terms of independent $\text{SNR}$ and Total Harmonic Distortion ($\text{THD}$ in $\text{dBc}$):

$$\text{SINAD}_{\text{(dB)}} = -10 \log_{10}\left(10^{-\frac{\text{SNR}}{10}} + 10^{\frac{\text{THD}}{10}}\right)$$

---

## Input Parameters

| Parameter | Symbol | Unit | Typical Range | Description |
| :--- | :---: | :---: | :---: | :--- |
| SINAD / SNDR | $\text{SINAD}$ | $\text{dB}$ / $\text{dBFS}$ / $\text{dBc}$ | $10 \text{ to } 120\text{ dB}$ | Ratio of fundamental signal power to the combined power of all noise and harmonic distortion spectral bins up to Nyquist. |

---

## Output Parameters

| Parameter | Symbol | Unit | Description |
| :--- | :---: | :---: | :--- |
| Effective Number of Bits | $\text{ENOB}$ | $\text{bits}$ | Equivalent resolution of a theoretically ideal quantizer. |
| Effective Quantization Levels | $2^{\text{ENOB}}$ | Discrete levels | Number of discrete output steps resolved ($2^{\text{ENOB}}$). |
| Theoretical Dynamic Range | $\text{DR}$ | $\text{dB}$ | Approximate usable full-scale dynamic range ($6.02 \cdot \text{ENOB}$). |
| Effective Resolution Ratio | $\%$ | $\%$ | Ratio of effective levels to nominal levels ($2^{\text{ENOB}} / 2^N \times 100\%$). |

---

## Quick Reference Conversion Table

| Measured SINAD | Calculated ENOB | Effective Quantization Levels | Nominal ADC Class | Typical Application |
| :---: | :---: | :---: | :---: | :--- |
| $30.0\text{ dB}$ | $4.69\text{ bits}$ | $26$ | $6\text{-bit}$ Ultra-high-speed | 56+ GSps SerDes / optical PAM4 receiver |
| $40.0\text{ dB}$ | $6.35\text{ bits}$ | $81$ | $8\text{-bit}$ Flash ADC | Wideband digital storage oscilloscopes (DSO) |
| $50.0\text{ dB}$ | $8.01\text{ bits}$ | $258$ | $10\text{-bit}$ High-speed | Radar IF digitizer, satellite receiver baseband |
| $60.0\text{ dB}$ | $9.67\text{ bits}$ | $815$ | $12\text{-bit}$ RF ADC | Direct RF sampling SDR, cellular sub-6 GHz |
| $70.0\text{ dB}$ | $11.34\text{ bits}$ | $2{,}592$ | $14\text{-bit}$ Comm ADC | Base station LTE / 5G NR DDC receiver |
| $78.0\text{ dB}$ | $12.66\text{ bits}$ | $6{,}330$ | $16\text{-bit}$ High-speed | High-linearity radar receiver / spectrum analyzer |
| $92.0\text{ dB}$ | $14.99\text{ bits}$ | $31{,}800$ | $16\text{-bit}$ Precision Audio | Standard pro audio ADC ($48\text{ kHz} / 96\text{ kHz}$) |
| $105.0\text{ dB}$ | $17.15\text{ bits}$ | $145{,}000$ | $24\text{-bit}$ Audio $\Delta\Sigma$ | High-end mastering audio interface / studio DAC |
| $118.0\text{ dB}$ | $19.31\text{ bits}$ | $649{,}000$ | $24\text{-bit}$ High-end $\Delta\Sigma$ | Flagship audiophile converter / precision metrology |

---

## Application Notes

1. **ENOB Rolloff with Input Frequency:**
   Converter datasheets typically show ENOB declining at higher input frequencies ($f_{\text{in}}$). The primary contributor to high-frequency SINAD degradation is **sampling clock aperture jitter** ($t_j$). The SNR limit imposed by clock jitter is:
   $$\text{SNR}_{\text{jitter(dB)}} = -20 \log_{10}\left(2\pi f_{\text{in}} t_j\right)$$
   *Example:* If a $14\text{-bit}$ ADC has a total aperture jitter $t_j = 200\text{ fs}$ and digitizes an input carrier at $f_{\text{in}} = 1.0\text{ GHz}$:
   $$\text{SNR}_{\text{jitter}} = -20 \log_{10}\left(2\pi \times 10^9 \times 200 \times 10^{-15}\right) \approx 58.0\text{ dB}$$
   $$\text{ENOB}_{\text{max}} = \frac{58.0 - 1.76}{6.02} \approx 9.34\text{ bits}$$
   Regardless of having $14$ physical bits, jitter limits the effective resolution to under $9.4$ bits at $1\text{ GHz}$.

2. **Oversampling & Decimation (Processing Gain):**
   When an ADC samples a narrowband signal of bandwidth $B$ at a high sample rate $f_s \gg 2B$, digital filtering and decimation improve in-band SNR by spreading quantization noise over a wider bandwidth ($f_s / 2$):
   $$\text{SNR}_{\text{gain(dB)}} = 10 \log_{10}\left(\frac{f_s}{2B}\right)$$
   $$\Delta\text{ENOB} = \frac{\text{SNR}_{\text{gain(dB)}}}{6.02} \approx 0.5 \log_2\left(\frac{f_s}{2B}\right)$$
   Every $4\times$ oversampling factor yields $+1\text{ bit}$ of effective resolution ($+6.02\text{ dB}$ of $\text{SNR}$).

3. **SINAD vs. SFDR in RF Receiver Architectures:**
   In Direct RF sampling Software Defined Radios (SDR), Spurious-Free Dynamic Range ($\text{SFDR}$) and $\text{SINAD}$ describe distinct performance limits:
   * $\text{SINAD}$ integrates all spectral bins, determining the overall noise-and-distortion floor and bit fidelity.
   * $\text{SFDR}$ measures the amplitude difference between the carrier and the single highest harmonic or intermodulation spur. A receiver may maintain adequate $\text{ENOB}$ while failing adjacent channel selectivity due to a single large spur.

4. **Testing Standards:**
   IEEE Standard 1241 (*IEEE Standard for Terminology and Test Methods for Analog-to-Digital Converters*) specifies that SINAD and ENOB must be tested using a pure low-distortion sine wave filtered with steep bandpass filters, driven to $-0.5\text{ dBFS}$ or $-1.0\text{ dBFS}$ to prevent clipping while exercising the full dynamic range.

---

## References

* **everything RF Calculator:** [SINAD to ENOB Calculator on everything RF](https://www.everythingrf.com/rf-calculators/sinad-to-enob)
