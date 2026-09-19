# Wavelength Calculator (Free-Space, Guided, and Waveguide)

## Overview

Wavelength ($\lambda$) is the spatial period of a propagating electromagnetic wave—the distance over which the wave's phase profile repeats in space. In RF, microwave, and optical systems, accurate determination of wavelength is critical for sizing radiating antenna elements, designing impedance matching networks, routing printed circuit board (PCB) transmission lines, calibrating slotted-line instrumentation, and engineering resonant cavities.

The physical wavelength of an electromagnetic wave depends fundamentally upon the **transmission medium** and the **boundary conditions** imposed by the guiding structure:
1. **Free-Space Propagation ($\lambda_0$):** Unbounded transverse electromagnetic ($\text{TEM}$) propagation through vacuum or atmosphere.
2. **Dielectric Medium / Transmission Line Propagation ($\lambda$):** Non-dispersive $\text{TEM}$ or quasi-$\text{TEM}$ propagation through uniform dielectrics (e.g., coaxial cables, striplines, and microstrips).
3. **Metallic Waveguide Propagation ($\lambda_g$):** Dispersive Transverse Electric ($\text{TE}$) or Transverse Magnetic ($\text{TM}$) propagation within hollow metallic conduits.

---

## Theory and Governing Equations

```
             FREE SPACE (TEM)                       METALLIC WAVEGUIDE (TE/TM)
             
       ┌───────────────────────────┐            ┌────────────────────────────────┐
       │      λ₀ = c / f           │            │  λg = λ / √(1 - (fc / f)²)     │
       │                           │            │                                │
       │  Phase Velocity: vp = c   │            │  Phase Velocity: vp > c        │
       │  Group Velocity: vg = c   │            │  Group Velocity: vg < c        │
       │  Non-dispersive           │            │  Dispersive                    │
       └───────────────────────────┘            └────────────────────────────────┘
```

---

### 1. Free-Space Wavelength ($\lambda_0$)

In a vacuum (or dry air with $\epsilon_r \approx 1.0006$, $\mu_r \approx 1.0$), electromagnetic waves travel at the speed of light in vacuum $c$:

$$\lambda_0 = \frac{c}{f}$$

where:
- $c = 299{,}792{,}458\text{ m/s} \approx 2.99792 \times 10^8\text{ m/s}$
- $f$ is the carrier frequency in Hertz ($\text{Hz}$)

#### Quick Practical Engineering Approximations:
$$\lambda_0\text{ [m]} \approx \frac{0.3}{f\text{ [GHz]}}$$
$$\lambda_0\text{ [cm]} \approx \frac{30}{f\text{ [GHz]}}$$
$$\lambda_0\text{ [mm]} \approx \frac{300}{f\text{ [GHz]}}$$

---

### 2. Wavelength in a Dielectric Medium ($\lambda$)

When an electromagnetic wave propagates through an unbounded dielectric medium or along a non-dispersive $\text{TEM}$ transmission line (e.g., ideal coaxial cable), its phase velocity decreases:

$$v = \frac{c}{\sqrt{\mu_r \epsilon_r}} = c \cdot \text{VF}$$

where:
- $\epsilon_r$ is the relative permittivity (dielectric constant) of the medium.
- $\mu_r$ is the relative permeability of the medium ($\mu_r = 1.0$ for non-magnetic dielectrics).
- $\text{VF} = \frac{1}{\sqrt{\mu_r \epsilon_r}}$ is the **Velocity Factor** ($0 < \text{VF} \le 1$).

The corresponding wavelength within the medium is:

$$\lambda = \frac{v}{f} = \frac{c}{f \sqrt{\mu_r \epsilon_r}} = \frac{\lambda_0}{\sqrt{\mu_r \epsilon_r}} = \lambda_0 \cdot \text{VF}$$

#### Effective Dielectric Constant in Planar Lines:
For quasi-$\text{TEM}$ planar transmission lines like microstrip, fields propagate partly in the substrate ($\epsilon_r$) and partly in the air above ($\epsilon_r = 1$). The wavelength is calculated using the **effective dielectric constant** ($\epsilon_{\text{eff}}$):

$$\lambda_{\text{microstrip}} = \frac{c}{f \sqrt{\epsilon_{\text{eff}}}} = \frac{\lambda_0}{\sqrt{\epsilon_{\text{eff}}}}$$

where $1 < \epsilon_{\text{eff}} < \epsilon_r$.

---

### 3. Waveguide Guide Wavelength ($\lambda_g$)

In hollow metallic waveguides (rectangular, circular, or elliptical), boundary conditions require non-zero transverse wavenumbers ($k_c \ne 0$). Propagation occurs via geometric reflections off the conductive sidewalls at an angle $\theta$:

$$\cos \theta = \sqrt{1 - \left(\frac{f_c}{f}\right)^2}$$

The spatial periodicity along the longitudinal propagation axis ($z$) is the **guide wavelength** ($\lambda_g$):

$$\lambda_g = \frac{\lambda}{\sqrt{1 - \left(\frac{f_c}{f}\right)^2}} = \frac{\lambda}{\sqrt{1 - \left(\frac{\lambda}{\lambda_c}\right)^2}}$$

where:
- $\lambda = \frac{c}{f \sqrt{\mu_r \epsilon_r}}$ is the unbounded medium wavelength.
- $f_c$ is the modal cutoff frequency of the specific waveguide mode ($\text{TE}_{10}$ for rectangular, $\text{TE}_{11}$ for circular).
- $\lambda_c = \frac{c}{f_c \sqrt{\mu_r \epsilon_r}}$ is the cutoff wavelength.

#### Fundamental Waveguide Dispersion Relationship:
The relationship between medium wavelength, guide wavelength, and cutoff wavelength forms a right-triangle reciprocal relation:

$$\frac{1}{\lambda^2} = \frac{1}{\lambda_g^2} + \frac{1}{\lambda_c^2}$$

#### Guide Wavelength Properties:
- In the propagating passband ($f > f_c$), $\sqrt{1 - (f_c/f)^2} < 1$, which strictly dictates:
  $$\lambda_g > \lambda \ge \lambda_0\text{ (in air-filled guides)}$$
- At the cutoff threshold ($f \to f_c^+$): $\lambda_g \to \infty$ (infinite spatial period, no longitudinal phase progression).
- At frequencies far above cutoff ($f \gg f_c$): $\lambda_g \to \lambda$ (asymptotic to unbounded medium wavelength).

---

### 4. Phase Velocity, Group Velocity, and Phase Constant

In hollow metallic waveguides, wave velocities depend directly on guide wavelength:

- **Longitudinal Phase Constant ($\beta$):**
  $$\beta = \frac{2\pi}{\lambda_g} = k \sqrt{1 - \left(\frac{f_c}{f}\right)^2} = \frac{2\pi f \sqrt{\mu_r \epsilon_r}}{c} \sqrt{1 - \left(\frac{f_c}{f}\right)^2}\text{ [rad/m]}$$

- **Phase Velocity ($v_p$):**
  The velocity at which constant-phase planes travel down the guide:
  $$v_p = \frac{\omega}{\beta} = f \cdot \lambda_g = \frac{c}{\sqrt{\mu_r \epsilon_r} \sqrt{1 - (f_c/f)^2}} > \frac{c}{\sqrt{\mu_r \epsilon_r}}$$
  *(Phase velocity exceeds the speed of light in the medium, which does not violate relativity because phase fronts carry no energy or information.)*

- **Group Velocity ($v_g$):**
  The velocity of signal modulation envelopes, information packets, and electromagnetic energy transport:
  $$v_g = \frac{d\omega}{d\beta} = \frac{c}{\sqrt{\mu_r \epsilon_r}} \sqrt{1 - \left(\frac{f_c}{f}\right)^2} < \frac{c}{\sqrt{\mu_r \epsilon_r}}$$

- **Velocity Invariance Product:**
  $$v_p \cdot v_g = v^2 = \frac{c^2}{\mu_r \epsilon_r}$$

---

### 5. Critical Electrical Lengths

Many fundamental RF and microwave circuits are defined by specific fractions of the wavelength:

| Electrical Fraction | Length Formula | Primary Applications |
| :--- | :--- | :--- |
| **Full Wavelength ($\lambda$)** | $l = \lambda$ | Full-wave loop antennas, $360^\circ$ delay lines, rat-race hybrid rings ($1.5\lambda$). |
| **Half Wavelength ($\lambda/2$)** | $l = \frac{\lambda_g}{2}$ | Half-wave dipole antennas, cavity/stripline resonators, standing wave null intervals. |
| **Quarter Wavelength ($\lambda/4$)** | $l = \frac{\lambda_g}{4}$ | Quarter-wave impedance inverters ($Z_{\text{in}} = Z_0^2 / Z_L$), shorted stub RF chokes. |
| **Eighth Wavelength ($\lambda/8$)** | $l = \frac{\lambda_g}{8}$ | Pure reactive matching stubs ($|X| = Z_0$). |

The electrical phase shift $\theta$ of a physical length $l$ is:

$$\theta\text{ [rad]} = \beta \cdot l = \frac{2\pi l}{\lambda_g}, \qquad \theta\text{ [deg]} = \frac{360^\circ \cdot l}{\lambda_g}$$

---

## Input Parameters

| Parameter | Symbol | Units | Default / Typical | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Frequency** | $f$ | $\text{Hz}$, $\text{kHz}$, $\text{MHz}$, $\text{GHz}$, $\text{THz}$ | $10.0\text{ GHz}$ | Carrier or excitation signal frequency. |
| **Relative Permittivity** | $\epsilon_r$ or $\epsilon_{\text{eff}}$ | dimensionless | $1.000$ | Dielectric constant of the medium ($1.0$ for air, $2.1$ for PTFE, $4.4$ for FR4). |
| **Relative Permeability** | $\mu_r$ | dimensionless | $1.000$ | Relative magnetic permeability of the medium ($1.0$ for non-magnetic). |
| **Velocity Factor** | $\text{VF}$ | dimensionless or $\%$ | $1.000$ ($100\%$) | Ratio of propagation velocity to $c$ ($\text{VF} = 1/\sqrt{\epsilon_r}$). |
| **Waveguide Cutoff Frequency** | $f_c$ | $\text{GHz}$, $\text{MHz}$ | Optional ($0.0$) | Cutoff frequency of the specific waveguide mode (if waveguide mode selected). |
| **Physical Line Length** | $l$ | $\text{mm}$, $\text{cm}$, $\text{m}$, $\text{in}$ | Optional ($10.0\text{ mm}$) | Physical path length to compute electrical delay / phase shift. |

---

## Output Parameters

| Parameter | Symbol | Units | Description |
| :--- | :--- | :--- | :--- |
| **Free-Space Wavelength** | $\lambda_0$ | $\text{m}$, $\text{cm}$, $\text{mm}$ | Wavelength in unconfined vacuum/air ($\lambda_0 = c/f$). |
| **Medium Wavelength** | $\lambda$ | $\text{m}$, $\text{cm}$, $\text{mm}$ | Wavelength in dielectric medium ($\lambda = \lambda_0 / \sqrt{\epsilon_r}$). |
| **Guide Wavelength** | $\lambda_g$ | $\text{m}$, $\text{cm}$, $\text{mm}$ | Longitudinal wavelength in waveguide ($\lambda_g = \lambda / \sqrt{1 - (f_c/f)^2}$). |
| **Phase Velocity** | $v_p$ | $\text{m/s}$, $\times 10^8\text{ m/s}$, or $c$ | Velocity of constant phase fronts ($v_p = \omega/\beta$). |
| **Group Velocity** | $v_g$ | $\text{m/s}$, $\times 10^8\text{ m/s}$, or $c$ | Velocity of envelope/information propagation ($v_g = d\omega/d\beta$). |
| **Phase Constant** | $\beta$ | $\text{rad/m}$, $\text{deg/cm}$ | Spatial phase accumulation per unit length ($\beta = 2\pi / \lambda$). |
| **Quarter-Wavelength ($\lambda/4$)** | $l_{\lambda/4}$ | $\text{mm}$, $\text{in}$ | Critical dimension for impedance inverters and matching transformers. |
| **Half-Wavelength ($\lambda/2$)** | $l_{\lambda/2}$ | $\text{mm}$, $\text{in}$ | Critical dimension for dipole antennas and half-wave resonators. |
| **Electrical Length** | $\theta$ | $\text{degrees}$, $\text{radians}$ | Phase accumulation over specified physical distance $l$. |
| **Time Delay / Latency** | $\tau$ | $\text{ps}$, $\text{ns}$ | Group transit time across specified physical length ($\tau = l / v_g$). |

---

## RF and Microwave Frequency Bands Quick Reference

| Band Name | Frequency Range | Free-Space Wavelength ($\lambda_0$) | Common Guide Standard |
| :--- | :--- | :--- | :--- |
| **HF** | $3 - 30\text{ MHz}$ | $100\text{ m} - 10\text{ m}$ | Coaxial / Open-wire feeder |
| **VHF** | $30 - 300\text{ MHz}$ | $10\text{ m} - 1\text{ m}$ | Coaxial cable |
| **UHF** | $300 - 3000\text{ MHz}$ | $1\text{ m} - 10\text{ cm}$ | Coaxial cable / WR-1500 to WR-430 |
| **L-band** | $1 - 2\text{ GHz}$ | $30.0\text{ cm} - 15.0\text{ cm}$ | WR-650, WR-430 |
| **S-band** | $2 - 4\text{ GHz}$ | $15.0\text{ cm} - 7.50\text{ cm}$ | WR-284 |
| **C-band** | $4 - 8\text{ GHz}$ | $7.50\text{ cm} - 3.75\text{ cm}$ | WR-187, WR-137 |
| **X-band** | $8 - 12\text{ GHz}$ | $3.75\text{ cm} - 2.50\text{ cm}$ | WR-90 |
| **Ku-band** | $12 - 18\text{ GHz}$ | $2.50\text{ cm} - 1.67\text{ cm}$ | WR-75, WR-62 |
| **K-band** | $18 - 26.5\text{ GHz}$ | $16.7\text{ mm} - 11.3\text{ mm}$ | WR-42 |
| **Ka-band** | $26.5 - 40\text{ GHz}$ | $11.3\text{ mm} - 7.50\text{ mm}$ | WR-28 |
| **V-band** | $50 - 75\text{ GHz}$ | $6.00\text{ mm} - 4.00\text{ mm}$ | WR-15 |
| **W-band** | $75 - 110\text{ GHz}$ | $4.00\text{ mm} - 2.73\text{ mm}$ | WR-10 |

---

## Application and Engineering Notes

### 1. Slotted Line Measurements
- In a waveguide slotted line used to measure Voltage Standing Wave Ratio ($\text{VSWR}$) and unknown complex impedances, a probe samples the electric field along a longitudinal slot.
- **The distance between adjacent standing wave minima (nulls) is strictly equal to $\lambda_g / 2$, NOT $\lambda_0 / 2$:**
  $$d_{\text{min-to-min}} = \frac{\lambda_g}{2} \implies \lambda_g = 2 \cdot d_{\text{min-to-min}}$$
- Measuring the physical separation between minima provides a direct, highly accurate determination of operating frequency and guide wavelength.

### 2. Quarter-Wave Matching Transformers
- A transmission line section of length $l = \lambda_g / 4$ and characteristic impedance $Z_T$ acts as an impedance inverter:
  $$Z_{\text{in}} = \frac{Z_T^2}{Z_L} \implies Z_T = \sqrt{Z_{\text{in}} Z_L}$$
- To match a load $Z_L$ to an input line $Z_{\text{in}}$, the transformer physical length must be calibrated precisely to one quarter of the **guide wavelength** ($\lambda_g / 4$) at the design carrier frequency.

### 3. Dispersion and Pulse Distortion
- Because waveguide phase velocity $v_p(f)$ and group velocity $v_g(f)$ vary non-linearly with frequency, wideband signals (such as high-resolution radar chirps or ultra-high-speed digital bitstreams) experience **chromatic dispersion**.
- Higher-frequency spectral components propagate at different group velocities than lower-frequency components, causing temporal pulse spreading and inter-symbol interference ($\text{ISI}$). Wideband systems must either operate far above cutoff ($f \gg f_c$) where $v_g$ plateaus or implement digital dispersion compensation.

---

## Worked Example

**Problem:**
A microwave engineer is designing an X-band radar component operating at $f = 9.50\text{ GHz}$ using WR-90 air-filled rectangular waveguide ($a = 22.86\text{ mm}$, dominant mode cutoff $f_c = 6.557\text{ GHz}$).
Calculate:
1. Free-space wavelength ($\lambda_0$)
2. Guide wavelength ($\lambda_g$)
3. Phase velocity ($v_p$) and group velocity ($v_g$)
4. Physical length of a quarter-wave ($\lambda_g / 4$) impedance transformer section

**Step 1: Free-Space Wavelength:**
$$\lambda_0 = \frac{c}{f} = \frac{2.99792 \times 10^8\text{ m/s}}{9.50 \times 10^9\text{ Hz}} = 0.031557\text{ m} = 31.557\text{ mm}$$

**Step 2: Guide Wavelength ($\lambda_g$):**
$$\frac{f_c}{f} = \frac{6.557}{9.50} \approx 0.69021$$

$$\left(\frac{f_c}{f}\right)^2 = 0.69021^2 \approx 0.47639$$

$$\sqrt{1 - \left(\frac{f_c}{f}\right)^2} = \sqrt{1 - 0.47639} = \sqrt{0.52361} \approx 0.72361$$

$$\lambda_g = \frac{\lambda_0}{\sqrt{1 - (f_c/f)^2}} = \frac{31.557\text{ mm}}{0.72361} \approx 43.611\text{ mm}$$

*Notice that $\lambda_g$ ($43.61\text{ mm}$) is $38.2\%$ longer than $\lambda_0$ ($31.56\text{ mm}$).*

**Step 3: Velocities:**
$$v_p = \frac{c}{0.72361} \approx 1.38196 \times c \approx 4.143 \times 10^8\text{ m/s}$$

$$v_g = c \times 0.72361 \approx 0.72361 \times c \approx 2.169 \times 10^8\text{ m/s}$$

Check invariant:
$$v_p \cdot v_g = (1.38196\,c) \times (0.72361\,c) = 1.000\,c^2$$

**Step 4: Quarter-Wave Section Length:**
$$l_{\lambda/4} = \frac{\lambda_g}{4} = \frac{43.611\text{ mm}}{4} \approx 10.903\text{ mm}$$

If the designer had mistakenly used free-space wavelength $\lambda_0 / 4 = 31.557 / 4 = 7.889\text{ mm}$, the matching transformer would be mistuned by over $27\%$, causing high reflection and loss.

---

## Reference

- [everything RF Wavelength Calculator](https://www.everythingrf.com/rf-calculators/wavelength-calculator)
- Pozar, D. M., *Microwave Engineering*, 4th Edition, John Wiley & Sons, Section 1.4: "Fields in Media and Boundary Conditions" & Chapter 3: "Transmission Lines and Waveguides".
- Kraus, J. D. and Marhefka, R. J., *Antennas for All Applications*, 3rd Edition, McGraw-Hill.
