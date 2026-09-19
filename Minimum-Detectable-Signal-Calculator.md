# Minimum Detectable Signal (MDS) Calculator

A comprehensive RF engineering guide and calculator reference for determining the Minimum Detectable Signal (MDS), receiver sensitivity floor, equivalent noise temperature, and input microvolt thresholds across various modulation and detection bandwidths.

---

## 1. Overview & Physical Principles

The **Minimum Detectable Signal (MDS)** defines the lowest input RF signal power that a receiver, spectrum analyzer, or radar front-end can detect and distinguish from background thermal noise.

At any temperature above absolute zero ($0\text{ K}$), random thermal agitation of charge carriers inside resistive conductors generates white noise known as Johnson-Nyquist thermal noise. As an RF signal traverses antennas, transmission lines, amplifiers, and frequency converters:
1. The ambient thermal noise power within the receiver's detection bandwidth ($B$) establishes an absolute theoretical physical floor.
2. The receiver components add internal electronic noise, parameterized by the **Noise Figure ($NF$)**.
3. The demodulator or human operator requires a minimum signal-to-noise ratio ($\text{SNR}_{\min}$) to extract information or confirm signal presence with a specified probability of detection and false-alarm rate.

---

## 2. Mathematical Formulas & Derivations

### Thermal Noise Floor ($P_N$ or $N_0$)
The available thermal noise power from a resistor in thermal equilibrium is given by Johnson's formula:

$$P_N = k T_0 B \quad [\text{Watts}]$$

In logarithmic decibel-milliwatts ($\text{dBm}$):
$$P_{N}\text{ (dBm)} = 10 \log_{10}\left(\frac{k T_0 \times 1\text{ Hz}}{1\text{ mW}}\right) + 10 \log_{10}(B\text{ [Hz]})$$

At standard room temperature ($T_0 = 290.0\text{ K}$):
$$k T_0 = (1.380649 \times 10^{-23}\text{ J/K}) \times (290\text{ K}) = 4.0039 \times 10^{-21}\text{ W/Hz} \equiv \mathbf{-173.98\text{ dBm/Hz}} \approx \mathbf{-174\text{ dBm/Hz}}$$

Thus, the available thermal noise floor is:
$$P_{N0}\text{ (dBm)} = -174\text{ dBm/Hz} + 10 \log_{10}(B\text{ [Hz]})$$

---

### Minimum Detectable Signal (MDS)
Factoring in receiver noise figure and minimum required output SNR:

$$\text{MDS (dBm)} = -174\text{ dBm/Hz} + 10 \log_{10}(B\text{ [Hz]}) + NF\text{ (dB)} + \text{SNR}_{\min}\text{ (dB)}$$

Where:
- $B$ = Predetection equivalent noise bandwidth ($\text{Hz}$)
- $NF$ = Total cascaded receiver noise figure ($\text{dB}$)
- $\text{SNR}_{\min}$ = Minimum signal-to-noise ratio required at the detector ($\text{dB}$)

*Note*: In radar and spectrum analyzer metrology, MDS is frequently defined at $\text{SNR}_{\min} = 0\text{ dB}$ (where signal power equals average noise floor). In communications systems, $\text{SNR}_{\min}$ is set to the threshold required for a target Bit Error Rate (e.g. $+10\text{ dB}$ for BER $= 10^{-5}$ uncoded BPSK).

---

### Sensitivity in Microvolts ($\mu\text{V}$ into $50\,\Omega$)
To convert the MDS power from $\text{dBm}$ to RMS voltage across a $50\,\Omega$ load:

$$P\text{ (W)} = 10^{\frac{\text{MDS(dBm)} - 30}{10}}$$

$$V_{\text{RMS}} = \sqrt{P\text{ (W)} \times Z_0} = \sqrt{10^{\frac{\text{MDS(dBm)} - 30}{10}} \times 50\,\Omega}$$

In microvolts ($\mu\text{V}$):
$$V_{\mu\text{V}} = 10^{\frac{\text{MDS(dBm)} + 107}{20}} \times \sqrt{\frac{50}{50}} = 10^{\frac{\text{MDS(dBm)} + 107}{20}} \times 0.2236 \dots \implies V_{\mu\text{V}} = 10^{\frac{\text{MDS(dBm)} + 106.99}{20}}$$

Quick reference benchmark:
$$-107\text{ dBm} \text{ in } 50\,\Omega \equiv \mathbf{1.0\,\mu\text{V RMS}} \quad (0\text{ dB}\mu\text{V})$$

---

### In Terms of Noise Temperature ($T_e$)
$$\text{MDS (Watts)} = k (T_A + T_e) B \cdot \text{SNR}_{\min,\text{linear}}$$
Where $T_A$ is antenna noise temperature and $T_e = T_0 (10^{NF/10} - 1)$.

---

## 3. Parameter Specifications

### Input Parameters

| Parameter | Symbol | Unit Options | Typical Values | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Noise Bandwidth** | $B$ | $\text{Hz, kHz, MHz}$ | $100\text{ Hz} \dots 20\text{ MHz}$ | Equivalent predetection filter noise bandwidth |
| **Noise Figure** | $NF$ | $\text{dB}$ | $1.5 \dots 10.0\text{ dB}$ | Front-end receiver noise figure |
| **Required SNR** | $\text{SNR}_{\min}$ | $\text{dB}$ | $0.0 \dots 15.0\text{ dB}$ | Demodulator threshold ($0\text{ dB}$ for pure MDS) |
| **System Temp** | $T_0$ | $\text{K}$ | $290.0\text{ K}$ | Ambient reference temperature |
| **System Impedance** | $Z_0$ | $\Omega$ | $50.0, 75.0\,\Omega$ | Input reference termination |

### Output Parameters

| Parameter | Symbol | Unit | Description | Derivation / Formula |
| :--- | :--- | :--- | :--- | :--- |
| **MDS (Sensitivity)** | $\text{MDS}$ | $\text{dBm}$ | Minimum detectable input signal | $-174 + 10\log_{10}(B) + NF + \text{SNR}_{\min}$ |
| **Noise Floor** | $N_0$ | $\text{dBm}$ | Integrated receiver noise floor | $-174 + 10\log_{10}(B) + NF$ |
| **Input RMS Voltage** | $V_{\text{RMS}}$ | $\mu\text{V}$ | Equivalent input voltage into $Z_0$ | $\sqrt{P_{\text{Watts}} \times Z_0} \times 10^6$ |
| **Decibel-Microvolts** | $V_{\text{dB}\mu\text{V}}$ | $\text{dB}\mu\text{V}$ | Voltage referenced to $1\,\mu\text{V}$ | $\text{MDS(dBm)} + 107\text{ (for } 50\,\Omega\text{)}$ |
| **Noise Power** | $P_{\text{noise}}$ | $\text{fW}$ or $\text{pW}$ | Absolute noise power | $10^{(N_0 - 30)/10}\text{ W}$ |

---

## 4. Sensitivity Across Common Wireless Standards

| Standard / System | Channel Bandwidth ($B$) | Typical $NF$ | Required $\text{SNR}_{\min}$ | Calculated MDS | Sensitivity in $\mu\text{V}$ ($50\,\Omega$) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CW Morse Code (Amateur)** | $500\text{ Hz}$ ($27.0\text{ dB}$) | $3.0\text{ dB}$ | $0.0\text{ dB}$ | **$-144.0\text{ dBm}$** | $0.014\,\mu\text{V}$ |
| **Marine / Aviation VHF (AM)** | $6\text{ kHz}$ ($37.8\text{ dB}$) | $6.0\text{ dB}$ | $+10.0\text{ dB}$ | **$-120.2\text{ dBm}$** | $0.219\,\mu\text{V}$ |
| **Land Mobile Radio (NBFM)** | $12.5\text{ kHz}$ ($41.0\text{ dB}$) | $5.0\text{ dB}$ | $+12.0\text{ dB}$ | **$-116.0\text{ dBm}$** | $0.355\,\mu\text{V}$ |
| **Bluetooth LE (1 Mbps)** | $1.0\text{ MHz}$ ($60.0\text{ dB}$) | $5.0\text{ dB}$ | $+10.0\text{ dB}$ | **$-99.0\text{ dBm}$** | $2.51\,\mu\text{V}$ |
| **GPS L1 C/A (Pre-spread)** | $2.046\text{ MHz}$ ($63.1\text{ dB}$) | $2.5\text{ dB}$ | $-16\text{ dB}$ (Spread) | **$-124.4\text{ dBm}$** | $0.135\,\mu\text{V}$ |
| **LTE / 5G NR (10 MHz)** | $9.0\text{ MHz}$ ($69.5\text{ dB}$) | $6.0\text{ dB}$ | $+2.0\text{ dB}$ (QPSK) | **$-96.5\text{ dBm}$** | $3.35\,\mu\text{V}$ |
| **Wi-Fi 6 (80 MHz)** | $78.0\text{ MHz}$ ($78.9\text{ dB}$) | $6.5\text{ dB}$ | $+5.0\text{ dB}$ (BPSK) | **$-83.6\text{ dBm}$** | $14.8\,\mu\text{V}$ |

---

## 5. Application & Engineering Notes

### Impact of Bandwidth Reduction
Because thermal noise is directly proportional to bandwidth:
- Halving the receiver bandwidth improves sensitivity by $3.01\text{ dB}$ ($10 \log_{10}(0.5)$).
- Reducing bandwidth by a factor of $10\times$ (one decade) improves MDS by **$10\text{ dB}$**.
- Narrowband systems (such as LoRa and Sigfox) achieve extreme sensitivity (down to $-140\text{ dBm}$) primarily by restricting bandwidth to $100\text{ Hz}\dots 125\text{ kHz}$.

### Processing Gain in Spread Spectrum Systems
In direct-sequence spread spectrum (DSSS) and chirp spread spectrum (LoRa):
- The signal is spread over a wide RF bandwidth ($BW_{\text{RF}}$) while conveying data at a lower bit rate ($R_b$).
- The receiver correlator recovers data with **Processing Gain ($G_p$)**:
  $$G_p\text{ (dB)} = 10 \log_{10}\left(\frac{BW_{\text{RF}}}{R_b}\right)$$
- This enables receivers to successfully demodulate signals that arrive **below the noise floor** ($\text{SNR}_{\text{predetection}} < 0\text{ dB}$).

---

## 6. Reference

- **everything RF Calculator**: [everythingrf.com/rf-calculators/minimum-detectable-signal-calculator](https://www.everythingrf.com/rf-calculators/minimum-detectable-signal-calculator)
