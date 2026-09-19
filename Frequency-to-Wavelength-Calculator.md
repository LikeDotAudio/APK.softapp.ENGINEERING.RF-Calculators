# Frequency to Wavelength Calculator

## Description

The **Frequency to Wavelength Calculator** converts an electromagnetic oscillation frequency ($f$) into its corresponding spatial wavelength ($\lambda$). Calculations are supported for propagation in free space (vacuum or air) as well as within guided transmission media (coaxial cables, microstrip lines, striplines, and waveguides) exhibiting a specific dielectric constant or velocity factor ($VF$).

Wavelength is one of the most fundamental physical parameters in RF, microwave, antenna, and optical engineering. Component dimensions, circuit layout topologies, parasitic interactions, radiating structures, and impedance-matching stubs are inherently scaled relative to the operating electrical wavelength.

---

## Formula(s)

### Free Space Propagation

In a vacuum (and to a very close approximation in dry air at standard atmospheric pressure), electromagnetic radiation travels at the speed of light in vacuum ($c$):

$$\lambda_0 = \frac{c}{f}$$

Where:
* $\lambda_0$ = Wavelength in free space ($\text{m}$)
* $c = 299{,}792{,}458\text{ m/s}$ (exact speed of light in vacuum)
* $f$ = Frequency ($\text{Hz}$)

### Propagation in Dielectric Media / Transmission Lines

When an EM wave propagates through a medium with relative permittivity (dielectric constant) $\varepsilon_r$ and relative magnetic permeability $\mu_r$ (where $\mu_r \approx 1$ for non-magnetic substrates):

$$v_p = \frac{c}{\sqrt{\varepsilon_r \mu_r}} = c \cdot VF$$

$$\lambda_g = \frac{v_p}{f} = \frac{c}{f \sqrt{\varepsilon_r}} = \lambda_0 \cdot VF$$

Where:
* $\lambda_g$ = Guided or medium wavelength ($\text{m}$)
* $v_p$ = Phase velocity ($\text{m/s}$)
* $VF = \frac{v_p}{c} = \frac{1}{\sqrt{\varepsilon_r}}$ = Velocity Factor ($0 < VF \le 1.0$)
* $\varepsilon_r$ = Relative permittivity (or effective dielectric constant $\varepsilon_{\text{eff}}$ for planar microstrip lines)

### Practical Engineering Approximations

* **Metric units:**
  $$\lambda_0\text{ [m]} \approx \frac{300}{f\text{ [MHz]}} = \frac{0.3}{f\text{ [GHz]}}$$
  $$\lambda_0\text{ [cm]} \approx \frac{30}{f\text{ [GHz]}}$$
  $$\lambda_0\text{ [mm]} \approx \frac{300}{f\text{ [GHz]}}$$

* **Imperial units:**
  $$\lambda_0\text{ [inches]} \approx \frac{11.803}{f\text{ [GHz]}} = \frac{11803}{f\text{ [MHz]}}$$

---

## Input Parameters

| Parameter | Symbol | Unit | Default | Description |
| :--- | :---: | :---: | :---: | :--- |
| Frequency | $f$ | $\text{Hz, kHz, MHz, GHz}$ | — | Frequency of the electromagnetic signal. |
| Velocity Factor | $VF$ | Dimensionless ($0 < VF \le 1$) | $1.0$ (vacuum) | Ratio of propagation velocity to the speed of light in vacuum ($v_p / c$). |
| Relative Permittivity | $\varepsilon_r$ or $\varepsilon_{\text{eff}}$ | Dimensionless ($\ge 1.0$) | $1.0$ (vacuum) | Dielectric constant of the medium ($VF = 1 / \sqrt{\varepsilon_r}$). |

---

## Output Parameters

| Parameter | Symbol | Unit | Description |
| :--- | :---: | :---: | :--- |
| Full Wavelength | $\lambda$ | $\text{m, cm, mm}$ | Physical distance over which the wave phase repeats by $360^\circ$ ($2\pi\text{ rad}$). |
| Half Wavelength | $\lambda / 2$ | $\text{m, cm, mm}$ | Half-wave dimension, fundamental for center-fed dipoles and resonant cavities. |
| Quarter Wavelength | $\lambda / 4$ | $\text{m, cm, mm}$ | Quarter-wave dimension, used for monopole antennas, stubs, and impedance transformers. |
| Phase Constant | $\beta$ | $\text{rad/m}$ | Spatial rate of change of phase: $\beta = \frac{2\pi}{\lambda} = \frac{\omega}{v_p}$. |
| Propagation Delay | $t_{pd}$ | $\text{ns/m}$ | Propagation time per meter: $t_{pd} = \frac{1}{v_p} = \frac{\sqrt{\varepsilon_r}}{c}$. |

---

## Frequency vs. Free-Space Wavelength Spectrum Table

| Band Designation | Typical Frequency ($f$) | Free-Space $\lambda_0$ | Quarter-Wave ($\lambda_0/4$) | Common Applications |
| :--- | :---: | :---: | :---: | :--- |
| **HF** (High Frequency) | $14.1\text{ MHz}$ | $21.26\text{ m}$ | $5.32\text{ m}$ | Amateur radio 20m band, ionospheric skywave |
| **VHF** (Very High Frequency) | $100\text{ MHz}$ | $3.00\text{ m}$ | $75.0\text{ cm}$ | Commercial FM broadcasting, aircraft navigation |
| **UHF** (Ultra High Frequency) | $433\text{ MHz}$ | $69.24\text{ cm}$ | $17.31\text{ cm}$ | ISM telemetry, garage door openers, LPD433 |
| **UHF / L-Band** | $915\text{ MHz}$ | $32.76\text{ cm}$ | $8.19\text{ cm}$ | US ISM band, RFID, LoRaWAN |
| **L-Band** | $1.575\text{ GHz}$ | $19.03\text{ cm}$ | $4.76\text{ cm}$ | GPS L1 carrier frequency |
| **S-Band** | $2.45\text{ GHz}$ | $12.24\text{ cm}$ | $3.06\text{ cm}$ | Wi-Fi 802.11b/g/n, Bluetooth, microwave ovens |
| **C-Band** | $5.80\text{ GHz}$ | $5.17\text{ cm}$ | $1.29\text{ cm}$ | Wi-Fi 5/6, 5.8 GHz ISM, satellite downlinks |
| **X-Band** | $10.0\text{ GHz}$ | $3.00\text{ cm}$ | $7.50\text{ mm}$ | Weather radar, marine navigation radar |
| **Ku-Band** | $12.0\text{ GHz}$ | $2.50\text{ cm}$ | $6.25\text{ mm}$ | Satellite direct-to-home (DTH) TV broadcast |
| **Ka-Band** | $30.0\text{ GHz}$ | $10.0\text{ mm}$ | $2.50\text{ mm}$ | High-throughput satellite (HTS), Starlink |
| **V-Band / mmWave** | $60.0\text{ GHz}$ | $5.00\text{ mm}$ | $1.25\text{ mm}$ | IEEE 802.11ad/ay, high-capacity short-range links |
| **E-Band / mmWave** | $77.0\text{ GHz}$ | $3.90\text{ mm}$ | $0.97\text{ mm}$ | Automotive collision avoidance radar |

---

## Application Notes

1. **Antenna Design and End Effects:**
   While the theoretical half-wavelength dipole length is $\ell = \lambda / 2$, real-world metallic conductors have finite thickness causing capacitive fringing ("end effects"). Consequently, practical resonant dipoles are slightly shortened by an empirical velocity/length factor $k \approx 0.95$:
   $$\ell_{\text{dipole}} \approx 0.95 \cdot \frac{\lambda_0}{2} \approx \frac{142.5}{f\text{ [MHz]}}\text{ meters}$$

2. **Transmission Lines and Velocity Factors:**
   Signals travel slower in transmission line dielectrics than in free space. When cutting transmission lines or designing printed circuit board (PCB) traces:
   * **Solid Polyethylene (PE) Coax (e.g., RG-58):** $VF \approx 0.66$ ($\varepsilon_r \approx 2.3$)
   * **Foamed Polyethylene (Foam PE):** $VF \approx 0.80 \text{ to } 0.85$
   * **Solid PTFE (Teflon):** $VF \approx 0.70$ ($\varepsilon_r \approx 2.1$)
   * **FR-4 Epoxy-Glass PCB Substrate:** $\varepsilon_r \approx 4.4 \implies \varepsilon_{\text{eff}} \approx 3.2 \text{ (microstrip)} \implies VF \approx 0.56$
   * *Example:* At $2.45\text{ GHz}$, free-space $\lambda_0 = 122.4\text{ mm}$. On an FR-4 microstrip line with $VF = 0.56$, $\lambda_g = 122.4 \times 0.56 = 68.5\text{ mm}$.

3. **Lumped vs. Distributed Circuit Boundary:**
   Circuit components can be treated as lumped elements only when their physical dimensions ($D$) are small compared to the wavelength:
   * If $D < \frac{\lambda}{10}$ (often conservative: $\frac{\lambda}{20}$), lumped element analysis (Kirchhoff's laws) is valid.
   * If $D \ge \frac{\lambda}{10}$, distributed element transmission line effects (wave propagation, phase delay, reflections) must be accounted for.

4. **Quarter-Wave Transformers:**
   Quarter-wavelength ($\lambda_g / 4$) transmission lines transform an arbitrary load impedance $Z_L$ into an input impedance $Z_{\text{in}}$ according to:
   $$Z_{\text{in}} = \frac{Z_0^2}{Z_L}$$
   This principle is widely used in RF matching networks, bias tees, and DC injection chokes (RF short transformed to an open circuit).

---

## References

* **everything RF Calculator:** [Frequency to Wavelength Calculator on everything RF](https://www.everythingrf.com/rf-calculators/frequency-to-wavelength)
