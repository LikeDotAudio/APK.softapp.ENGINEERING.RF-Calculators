# Wavelength to Frequency Calculator

## Description

The **Wavelength to Frequency Calculator** converts a physical or guided electromagnetic wavelength ($\lambda$) into its corresponding oscillation frequency ($f$). The calculation accounts for free-space propagation (vacuum or atmosphere) as well as propagation within dielectric substrates, transmission lines, and guided wave structures characterized by a velocity factor ($VF$) or relative permittivity ($\varepsilon_r$).

In RF design, test, and reverse-engineering, determining frequency from physical dimensions is routine. Resonant cavity dimensions, slotted-line standing wave patterns, periodic antenna array spacings, printed trace lengths, and optical waveguide dimensions directly dictate operating frequencies.

---

## Formula(s)

### Free Space Propagation

For electromagnetic waves propagating in vacuum or air:

$$f = \frac{c}{\lambda_0}$$

Where:
* $f$ = Frequency ($\text{Hz}$)
* $c = 299{,}792{,}458\text{ m/s}$ (speed of light in vacuum)
* $\lambda_0$ = Free-space wavelength ($\text{m}$)

### Propagation in Dielectric Media / Transmission Lines

When propagation occurs inside a dielectric medium or along a transmission line:

$$f = \frac{v_p}{\lambda_g} = \frac{c \cdot VF}{\lambda_g} = \frac{c}{\lambda_g \sqrt{\varepsilon_r \mu_r}}$$

Where:
* $\lambda_g$ = Guided wavelength inside the medium ($\text{m}$)
* $v_p$ = Phase velocity ($\text{m/s}$)
* $VF = \frac{v_p}{c}$ = Velocity factor ($0 < VF \le 1.0$)
* $\varepsilon_r$ = Relative permittivity (dielectric constant) of the medium

### Convenient Engineering Formulas

* **From meters to MHz (free space):**
  $$f\text{ [MHz]} = \frac{299.792}{\lambda\text{ [m]}} \approx \frac{300}{\lambda\text{ [m]}}$$

* **From millimeters to GHz (free space):**
  $$f\text{ [GHz]} = \frac{299.792}{\lambda\text{ [mm]}} \approx \frac{300}{\lambda\text{ [mm]}}$$

* **From inches to GHz (free space):**
  $$f\text{ [GHz]} \approx \frac{11.803}{\lambda\text{ [inches]}}$$

---

## Input Parameters

| Parameter | Symbol | Unit | Typical Range | Description |
| :--- | :---: | :---: | :---: | :--- |
| Wavelength | $\lambda$ | $\text{m, cm, mm, }\mu\text{m, nm}$ | $> 0$ | Spatial wavelength or physical resonant period. |
| Velocity Factor | $VF$ | Dimensionless | $0.1 \text{ to } 1.0$ (default $1.0$) | Ratio of medium phase velocity to vacuum light speed ($v_p / c$). |
| Relative Permittivity | $\varepsilon_r$ | Dimensionless | $\ge 1.0$ | Substrate dielectric constant; $VF = 1 / \sqrt{\varepsilon_r}$. |

---

## Output Parameters

| Parameter | Symbol | Unit | Description |
| :--- | :---: | :---: | :--- |
| Frequency | $f$ | $\text{Hz, kHz, MHz, GHz, THz}$ | Calculated electromagnetic frequency. |
| Angular Frequency | $\omega$ | $\text{rad/s}$ | Radian frequency: $\omega = 2\pi f$. |
| Wave Period | $T$ | $\text{s, ms, }\mu\text{s, ns, ps}$ | Temporal duration of one complete wave cycle: $T = \frac{1}{f}$. |
| Wavenumber (Free Space) | $k_0$ | $\text{rad/m}$ | Spatial propagation constant: $k_0 = \frac{2\pi}{\lambda_0} = \frac{\omega}{c}$. |

---

## Reference Table: Wavelengths Across Common RF & Optical Bands

| Wavelength ($\lambda$) | Velocity Factor ($VF$) | Calculated Frequency ($f$) | Wave Period ($T$) | Typical Application |
| :---: | :---: | :---: | :---: | :--- |
| $100\text{ m}$ | $1.0$ | $3.00\text{ MHz}$ | $333.3\text{ ns}$ | HF marine / aeronautical communication |
| $3.0\text{ m}$ | $1.0$ | $100.0\text{ MHz}$ | $10.0\text{ ns}$ | Commercial FM broadcasting band |
| $1.0\text{ m}$ | $1.0$ | $300.0\text{ MHz}$ | $3.33\text{ ns}$ | VHF military aircraft communications |
| $32.76\text{ cm}$ | $1.0$ | $915.0\text{ MHz}$ | $1.09\text{ ns}$ | 915 MHz ISM band / RFID / LoRa |
| $12.24\text{ cm}$ | $1.0$ | $2.45\text{ GHz}$ | $408.2\text{ ps}$ | 2.4 GHz Wi-Fi / Bluetooth |
| $6.85\text{ cm}$ | $0.56$ (FR-4) | $2.45\text{ GHz}$ | $408.2\text{ ps}$ | 2.4 GHz microstrip transmission line on FR-4 |
| $3.00\text{ cm}$ | $1.0$ | $10.0\text{ GHz}$ | $100.0\text{ ps}$ | X-band radar |
| $1.00\text{ cm}$ | $1.0$ | $30.0\text{ GHz}$ | $33.3\text{ ps}$ | Ka-band satellite communication |
| $5.00\text{ mm}$ | $1.0$ | $60.0\text{ GHz}$ | $16.7\text{ ps}$ | 60 GHz V-band (WiGig) |
| $3.90\text{ mm}$ | $1.0$ | $77.0\text{ GHz}$ | $13.0\text{ ps}$ | Automotive 77 GHz radar sensors |
| $1550\text{ nm}$ | $0.68$ (Silica fiber) | $193.4\text{ THz}$ | $5.17\text{ fs}$ | Optical telecommunications C-band laser carrier |

---

## Application Notes

1. **Slotted-Line Standing Wave Measurements:**
   In microwave laboratories, slotted transmission lines measure Voltage Standing Wave Ratio (VSWR). The physical distance between two consecutive voltage minima (or maxima) is equal to half the guided wavelength:
   $$\Delta x = \frac{\lambda_g}{2} \implies \lambda_g = 2 \Delta x$$
   Using the known velocity factor of the line, the source frequency can be accurately calculated:
   $$f = \frac{c \cdot VF}{2 \Delta x}$$

2. **Waveguide Cutoff Frequencies:**
   In rectangular waveguides of broad dimension $a$, the cutoff wavelength for the fundamental dominant mode ($\text{TE}_{10}$) is:
   $$\lambda_{c,\text{TE}_{10}} = 2a$$
   The cutoff frequency $f_c$ below which wave propagation cannot occur is:
   $$f_c = \frac{c}{2a}$$
   *Example:* For standard WR-90 waveguide ($a = 0.900\text{ in} = 22.86\text{ mm}$):
   $$\lambda_c = 45.72\text{ mm} \implies f_c = \frac{299.792\times 10^6}{0.04572} \approx 6.557\text{ GHz}$$

3. **Antenna Aperture & Reverse Engineering:**
   When analyzing an unknown printed or wire antenna:
   * A quarter-wave monopole physical height $h \approx \frac{\lambda}{4} \implies \lambda \approx 4h$.
   * A half-wave dipole tip-to-tip length $\ell \approx 0.95 \frac{\lambda}{2} \implies \lambda \approx \frac{2\ell}{0.95}$.
   * These relations allow rapid estimation of the intended operating frequency band from mechanical measurements.

4. **Optical-to-RF Frequency Conversions:**
   In optical communications and microwave photonics, laser specifications are traditionally cited in wavelength ($\mu\text{m}$ or $\text{nm}$). Converting to frequency (THz) is critical for determining channel spacing in Dense Wavelength Division Multiplexing (DWDM) grids adhering to ITU-T standards:
   $$\Delta f \approx \frac{c}{\lambda_0^2} \Delta \lambda$$
   At $\lambda_0 = 1550\text{ nm}$, a channel spacing of $\Delta \lambda = 0.8\text{ nm}$ corresponds to $\Delta f \approx 100\text{ GHz}$.

---

## References

* **everything RF Calculator:** [Wavelength to Frequency Calculator on everything RF](https://www.everythingrf.com/rf-calculators/wavelength-to-frequency)
