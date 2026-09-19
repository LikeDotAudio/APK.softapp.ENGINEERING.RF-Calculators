# Spurious-Free Dynamic Range (SFDR) Calculator

A comprehensive RF engineering guide and calculator reference for determining the third-order Spurious-Free Dynamic Range (SFDR), receiver noise floor, maximum input power, and intermodulation distortion limits in RF front-ends, amplifiers, and high-speed analog-to-digital converters (ADCs).

---

## 1. Overview & Physical Principles

**Spurious-Free Dynamic Range (SFDR)** is one of the most critical figures of merit for RF receivers, spectrum analyzers, radar front-ends, and ADCs. It quantifies the usable dynamic range between the weakest detectable signal (the receiver noise floor) and the strongest input signal that can be processed without generating non-linear spurious tones or intermodulation products that exceed the noise floor.

In any weakly non-linear RF system stimulated by two closely spaced sinusoidal tones at frequencies $f_1$ and $f_2$:
- The third-order non-linear terms generate intermodulation distortion (IMD3) products at $2f_1 - f_2$ and $2f_2 - f_1$.
- Because these frequencies fall inside or immediately adjacent to the operating passband, they cannot be filtered out.
- For every $1\text{ dB}$ increase in fundamental input power, the third-order IMD products increase by $3\text{ dB}$ (a $3:1$ slope).
- The theoretical intersection of the extended fundamental response and IMD3 response defines the **Third-Order Intercept Point (IP3)**.

---

## 2. Mathematical Formulas & Derivations

### Receiver Noise Floor ($N_{\text{floor}}$ or MDS)
The thermal noise floor in an equivalent noise bandwidth $B$ is:

$$N_{\text{floor}}\text{ (dBm)} = 10 \log_{10}(k T_0 B) + NF\text{ (dB)}$$

At the standard IEEE reference temperature ($T_0 = 290\text{ K}$, where $k T_0 = -173.98\text{ dBm/Hz} \approx -174\text{ dBm/Hz}$):

$$N_{\text{floor}}\text{ (dBm)} = -174\text{ dBm/Hz} + 10 \log_{10}(B\text{ [Hz]}) + NF\text{ (dB)}$$

Where:
- $k = 1.380649 \times 10^{-23}\text{ J/K}$ (Boltzmann's constant)
- $B$ = Equivalent noise bandwidth ($\text{Hz}$)
- $NF$ = System noise figure ($\text{dB}$)

---

### Third-Order SFDR ($\text{SFDR}_3$)
Third-order SFDR is reached when the two-tone IMD3 product power equals the receiver noise floor ($P_{\text{IMD3}} = N_{\text{floor}}$):

$$\text{SFDR}_3\text{ (dB)} = \frac{2}{3} \left(\text{IIP3}\text{ (dBm)} - N_{\text{floor}}\text{ (dBm)}\right)$$

$$\text{SFDR}_3\text{ (dB)} = \frac{2}{3} \left[\text{IIP3} - \left(-174 + 10 \log_{10}(B) + NF\right)\right]$$

Where $\text{IIP3}$ is the Input Third-Order Intercept Point in $\text{dBm}$.

#### Output-Referenced Formulation:
$$\text{SFDR}_3\text{ (dB)} = \frac{2}{3} \left(\text{OIP3} - P_{\text{out, noise}}\right)$$
Where $\text{OIP3} = \text{IIP3} + G\text{ (dB)}$ and $P_{\text{out, noise}} = N_{\text{floor}} + G\text{ (dB)}$. The resulting $\text{SFDR}_3$ is identical whether referenced to input or output.

---

### Maximum Spurious-Free Input Power ($P_{\text{in, max}}$)
The maximum fundamental input power per tone before IMD3 products rise above the noise floor:

$$P_{\text{in, max}}\text{ (dBm)} = \frac{2 \times \text{IIP3} + N_{\text{floor}}}{3} = N_{\text{floor}} + \text{SFDR}_3$$

---

### ADC Spurious-Free Dynamic Range
In data converters, SFDR is defined as the decibel ratio between the RMS amplitude of the primary carrier signal and the RMS amplitude of the single highest spur (harmonic, intermodulation tone, or clock feedthrough) in the Nyquist bandwidth:

$$\text{SFDR}_{\text{ADC}}\text{ (dBc)} = 20 \log_{10}\left(\frac{V_{\text{signal, rms}}}{V_{\text{spur, max, rms}}}\right)$$

When referenced to converter full-scale ($\text{dBFS}$):
$$\text{SFDR}\text{ (dBFS)} = \text{SFDR}\text{ (dBc)} + |P_{\text{signal}}\text{ (dBFS)}|$$

---

## 3. Parameter Specifications

### Input Parameters

| Parameter | Symbol | Unit Options | Typical Range | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Input IP3** | $\text{IIP3}$ | $\text{dBm}$ | $-15.0 \dots +35.0\text{ dBm}$ | Input 3rd-order intercept point |
| *or* **Output IP3** | $\text{OIP3}$ | $\text{dBm}$ | $+5.0 \dots +50.0\text{ dBm}$ | Output 3rd-order intercept point |
| **Noise Figure** | $NF$ | $\text{dB}$ | $1.0 \dots 15.0\text{ dB}$ | Cascaded receiver noise figure |
| **Bandwidth** | $B$ | $\text{Hz, kHz, MHz}$ | $1\text{ kHz} \dots 100\text{ MHz}$ | Channel or resolution bandwidth |
| **System Gain** | $G$ | $\text{dB}$ | $0.0 \dots 40.0\text{ dB}$ | Available power gain of the stage/chain |
| **Temperature** | $T_0$ | $\text{K}$ | $290.0\text{ K}$ | Absolute noise temperature |

### Output Parameters

| Parameter | Symbol | Unit | Description | Derivation / Formula |
| :--- | :--- | :--- | :--- | :--- |
| **Spurious-Free Dyn. Range** | $\text{SFDR}_3$ | $\text{dB}$ | Max dynamic range free of IMD3 | $\frac{2}{3}(\text{IIP3} - N_{\text{floor}})$ |
| **Noise Floor** | $N_{\text{floor}}$ | $\text{dBm}$ | Integrated thermal noise floor | $-174 + 10\log_{10}(B) + NF$ |
| **Max Input Power** | $P_{\text{in, max}}$ | $\text{dBm}$ | Input level where spur hits floor | $N_{\text{floor}} + \text{SFDR}_3$ |
| **Max Output Power** | $P_{\text{out, max}}$ | $\text{dBm}$ | Fundamental power at output at SFDR limit | $P_{\text{in, max}} + G$ |
| **IMD3 Power Level** | $P_{\text{IMD3}}$ | $\text{dBm}$ | Level of 3rd order product at $P_{\text{in, max}}$ | Equals $N_{\text{floor}}$ |

---

## 4. Worked Calculation Example

Consider a high-performance SDR receiver front-end:
- **Bandwidth ($B$)**: $200\text{ kHz}$ (FM / Cellular channel)
- **Noise Figure ($NF$)**: $3.5\text{ dB}$
- **$\text{IIP3}$**: $+10.0\text{ dBm}$
- **Gain ($G$)**: $+18.0\text{ dB}$

### Calculation:
1. **Noise Floor ($N_{\text{floor}}$)**:
   $$10 \log_{10}(B) = 10 \log_{10}(200{,}000) = 53.01\text{ dB}$$
   $$N_{\text{floor}} = -174 + 53.01 + 3.5 = \mathbf{-117.49\text{ dBm}}$$

2. **Spurious-Free Dynamic Range ($\text{SFDR}_3$)**:
   $$\Delta_{\text{IP3}} = \text{IIP3} - N_{\text{floor}} = +10.0 - (-117.49) = 127.49\text{ dB}$$
   $$\text{SFDR}_3 = \frac{2}{3} \times 127.49 = \mathbf{85.0\text{ dB}}$$

3. **Maximum Input Power per Tone ($P_{\text{in, max}}$)**:
   $$P_{\text{in, max}} = N_{\text{floor}} + \text{SFDR}_3 = -117.49 + 85.0 = \mathbf{-32.49\text{ dBm}}$$

---

## 5. Application & Engineering Notes

### Receiver Front-End Trade-Offs: Gain vs. Linearity vs. Noise
Designing an RF receiver involves balancing competing parameters:
- Increasing LNA gain lowers cascaded noise figure ($NF \downarrow$), which lowers the noise floor ($N_{\text{floor}} \downarrow$).
- However, higher gain drives downstream stages (mixers, ADCs) harder, drastically lowering cascaded IIP3 ($\text{IIP3}_{\text{cascade}} \approx \text{IIP3}_{\text{mixer}} - G_{\text{LNA}}$).
- Because SFDR depends equally on both terms with factor $2/3$, excessive LNA gain often degrades overall system SFDR.

### Bandwidth Scaling Behavior
Because $N_{\text{floor}}$ scales with $10 \log_{10}(B)$, SFDR contracts as channel bandwidth expands:
$$\Delta \text{SFDR} = -\frac{20}{3} \log_{10}\left(\frac{B_2}{B_1}\right) \approx -6.67\text{ dB per decade of bandwidth}$$
Narrowband communication links inherently exhibit far higher SFDR than wideband microwave links.

### Dithering to Improve ADC SFDR
In digital receivers, non-linearities in the ADC flash or pipelined stages produce discrete repetitive harmonic spurs. Injecting out-of-band pseudo-random thermal noise (**dither**) before quantization breaks the periodic quantization errors, randomizing coherent spurs into broadband white noise and increasing ADC SFDR by $10\text{ to }15\text{ dB}$.

---

## 6. Reference

- **everything RF Calculator**: [everythingrf.com/rf-calculators/sfdr-calculator](https://www.everythingrf.com/rf-calculators/sfdr-calculator)
