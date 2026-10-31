# Rectangular Waveguide Calculator

## Overview

A rectangular waveguide is a hollow metallic pipe with a rectangular cross-section of inner width $a$ (broad wall) and inner height $b$ (narrow wall), typically configured with an aspect ratio of $a : b = 2 : 1$. Because hollow rectangular waveguides comprise a single contiguous conductor, they support Transverse Electric ($\text{TE}_{mn}$) and Transverse Magnetic ($\text{TM}_{mn}$) modes, but cannot support Transverse Electromagnetic ($\text{TEM}$) propagation.

Rectangular waveguides are the industry-standard transmission medium for high-power microwave and millimeter-wave systems, including radar transmitters, satellite transponders, terrestrial point-to-point microwave links, and high-frequency test equipment. The fundamental mode with the lowest cutoff frequency is the **$\text{TE}_{10}$** mode.

---

## Theory and Governing Equations

Electromagnetic wave propagation within an ideal, perfectly conducting rectangular waveguide aligned with the $z$-axis ($0 \le x \le a$, $0 \le y \le b$) is derived from Maxwell's equations and the scalar Helmholtz equation:

$$\left( \frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} + k_c^2 \right) \psi = 0$$

where $\psi = H_z(x, y)$ for $\text{TE}$ modes ($E_z = 0$) and $\psi = E_z(x, y)$ for $\text{TM}$ modes ($H_z = 0$).

```
                      y
                      ^
                      │    Broad wall (a)
                      ├──────────────────────────┐
                      │                          │
        Narrow wall   │                          │
            (b)       │                          │
                      │                          │
                      └──────────────────────────┴────> x
                     (0,0)         a
                     
                     Propagation along z-axis (out of page)
```

Applying the conducting wall boundary conditions:
- Tangential electric field components must vanish on all inner metallic walls: $E_z = 0$ and $E_\tau = 0$ at $x = 0, a$ and $y = 0, b$.
- The transverse cutoff wavenumber $k_{c,mn}$ is:

$$k_{c,mn} = \sqrt{k_x^2 + k_y^2} = \sqrt{\left(\frac{m \pi}{a}\right)^2 + \left(\frac{n \pi}{b}\right)^2}$$

where $m$ and $n$ represent the number of half-wavelength field variations along the $x$ (width) and $y$ (height) dimensions, respectively.

---

### 1. Cutoff Frequencies ($f_c$)

#### General $\text{TE}_{mn}$ and $\text{TM}_{mn}$ Modes
For any mode defined by modal indices $(m, n)$:

$$f_{c,mn} = \frac{c}{2 \pi \sqrt{\mu_r \epsilon_r}} k_{c,mn} = \frac{c}{2 \sqrt{\mu_r \epsilon_r}} \sqrt{\left(\frac{m}{a}\right)^2 + \left(\frac{n}{b}\right)^2}$$

where:
- $c \approx 2.99792 \times 10^8\text{ m/s}$ is the speed of light in vacuum.
- $\epsilon_r$ and $\mu_r$ are the relative permittivity and permeability of the dielectric filling medium.
- For $\text{TE}_{mn}$ modes: $m, n = 0, 1, 2, \dots$ (with $m$ and $n$ not both zero).
- For $\text{TM}_{mn}$ modes: $m, n = 1, 2, 3, \dots$ (neither index can be zero, so $\text{TM}_{11}$ is the lowest TM mode).

#### Dominant $\text{TE}_{10}$ Mode
When $a > b$, setting $m = 1$ and $n = 0$ yields the lowest cutoff frequency:

$$f_{c,10} = \frac{c}{2 a \sqrt{\mu_r \epsilon_r}}$$

For an air-filled guide ($\epsilon_r = 1, \mu_r = 1$):

$$f_{c,10} = \frac{c}{2 a} \approx \frac{149.896}{a\text{ [mm]}}\text{ GHz}$$

#### Higher-Order Modes and Mode Hierarchy ($a = 2b$)
When standard dimensions $a = 2b$ are utilized:
- $f_{c,10} = \frac{c}{2a}$ ($\text{TE}_{10}$ dominant mode)
- $f_{c,20} = \frac{c}{a} = 2 f_{c,10}$ ($\text{TE}_{20}$ mode)
- $f_{c,01} = \frac{c}{2b} = \frac{c}{a} = 2 f_{c,10}$ ($\text{TE}_{01}$ mode)
- $f_{c,11} = \frac{c}{2} \sqrt{\frac{1}{a^2} + \frac{1}{b^2}} = \frac{c}{2a}\sqrt{1 + 4} = \sqrt{5}\,f_{c,10} \approx 2.236 f_{c,10}$ ($\text{TE}_{11}$ and $\text{TM}_{11}$ degenerate)

---

### 2. Cutoff Wavelength ($\lambda_c$)

The cutoff wavelength in the unbounded medium is:

$$\lambda_{c,mn} = \frac{2}{\sqrt{\left(\frac{m}{a}\right)^2 + \left(\frac{n}{b}\right)^2}}$$

For the dominant $\text{TE}_{10}$ mode:

$$\lambda_{c,10} = 2a$$

The cutoff wavelength depends purely on the physical geometry and is independent of the dielectric filling material.

---

### 3. Guide Wavelength ($\lambda_g$)

The spatial period along the propagation axis ($z$) is defined as the guide wavelength:

$$\lambda_g = \frac{\lambda}{\sqrt{1 - \left(\frac{f_c}{f}\right)^2}} = \frac{\lambda}{\sqrt{1 - \left(\frac{\lambda}{\lambda_c}\right)^2}}$$

where $\lambda = \frac{c}{f \sqrt{\mu_r \epsilon_r}}$ is the unbounded medium wavelength.

Because $f > f_c$ in the passband, $\sqrt{1 - (f_c/f)^2} < 1$, which dictates that:

$$\lambda_g > \lambda$$

As $f \to f_c^+$, $\lambda_g \to \infty$. As $f \gg f_c$, $\lambda_g \to \lambda$.

---

### 4. Wave Impedances ($Z_{\text{TE}}$ and $Z_{\text{TM}}$)

The ratio of transverse electric field to transverse magnetic field determines the wave impedance:

- **$\text{TE}_{mn}$ Modes:**
  $$Z_{\text{TE}} = \frac{\eta}{\sqrt{1 - \left(\frac{f_c}{f}\right)^2}} = \eta \frac{\lambda_g}{\lambda} > \eta$$

- **$\text{TM}_{mn}$ Modes:**
  $$Z_{\text{TM}} = \eta \sqrt{1 - \left(\frac{f_c}{f}\right)^2} = \eta \frac{\lambda}{\lambda_g} < \eta$$

where $\eta = \sqrt{\frac{\mu}{\epsilon}} \approx \frac{376.73\,\Omega}{\sqrt{\epsilon_r}}$ is the intrinsic impedance of the filling medium.

---

### 5. Phase Velocity, Group Velocity, and Dispersion

The phase constant along the waveguide axis is:

$$\beta = \frac{2\pi}{\lambda_g} = k \sqrt{1 - \left(\frac{f_c}{f}\right)^2} = \frac{2\pi f \sqrt{\mu_r \epsilon_r}}{c} \sqrt{1 - \left(\frac{f_c}{f}\right)^2}$$

- **Phase Velocity ($v_p$):**
  $$v_p = \frac{\omega}{\beta} = \frac{c}{\sqrt{\mu_r \epsilon_r} \sqrt{1 - (f_c/f)^2}} > \frac{c}{\sqrt{\mu_r \epsilon_r}}$$

- **Group Velocity ($v_g$):**
  $$v_g = \frac{d\omega}{d\beta} = \frac{c}{\sqrt{\mu_r \epsilon_r}} \sqrt{1 - \left(\frac{f_c}{f}\right)^2} < \frac{c}{\sqrt{\mu_r \epsilon_r}}$$

- **Velocity Relationship:**
  $$v_p \cdot v_g = v^2 = \frac{c^2}{\mu_r \epsilon_r}$$

Waveguides are inherently **dispersive**: phase velocity varies non-linearly with frequency, causing broadband pulses to broaden over distance.

---

### 6. Attenuation and Power Handling

#### Conductor Loss ($\alpha_c$)
For finite wall conductivity $\sigma$, the conductor attenuation for the $\text{TE}_{10}$ mode is:

$$\alpha_{c,10} = \frac{R_s}{b \eta \sqrt{1 - (f_c/f)^2}} \left[ 1 + \frac{2b}{a} \left(\frac{f_c}{f}\right)^2 \right]\text{ [Np/m]}$$

where $R_s = \sqrt{\frac{\pi f \mu}{\sigma}}$ is the surface resistivity of the metal walls. To convert from $\text{Np/m}$ to $\text{dB/m}$, multiply by $8.686$.

#### Dielectric Loss ($\alpha_d$)
If the guide is filled with a lossy dielectric having loss tangent $\tan \delta$:

$$\alpha_d = \frac{k^2 \tan \delta}{2 \beta} = \frac{\pi f \sqrt{\epsilon_r} \tan \delta}{c \sqrt{1 - (f_c/f)^2}}\text{ [Np/m]}$$

#### Peak Power Handling Capacity ($P_{\text{peak}}$)
The maximum continuous wave or peak pulsed power limited by air dielectric breakdown ($E_{\text{breakdown}} \approx 30\text{ kV/cm} = 3 \times 10^6\text{ V/m}$ in dry STP air) with safety factor is:

$$P_{\text{max}} = \frac{a b}{4 \eta} E_{\text{max}}^2 \sqrt{1 - \left(\frac{f_c}{f}\right)^2} = \frac{a b}{4 Z_{\text{TE}}} E_{\text{max}}^2$$

---

## Standard EIA Rectangular Waveguide Sizes

| Standard EIA | Frequency Band | Inner Width $a$ (in / mm) | Inner Height $b$ (in / mm) | $f_{c,10}$ (GHz) | Recommended Operating Band (GHz) | Typical Flange Type |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **WR-284** | S-band | 2.840 in / 72.14 mm | 1.340 in / 34.04 mm | 2.078 | 2.60 – 3.95 | CPR-284, UG-584/U |
| **WR-187** | C-band | 1.872 in / 47.55 mm | 0.872 in / 22.15 mm | 3.152 | 3.95 – 5.85 | CPR-187, UG-149A/U |
| **WR-137** | C-band | 1.372 in / 34.85 mm | 0.622 in / 15.80 mm | 4.301 | 5.85 – 8.20 | CPR-137, UG-344/U |
| **WR-90** | X-band | 0.900 in / 22.86 mm | 0.400 in / 10.16 mm | 6.557 | 8.20 – 12.40 | CPR-90, UG-39/U |
| **WR-75** | Ku-band | 0.750 in / 19.05 mm | 0.375 in / 9.525 mm | 7.869 | 10.00 – 15.00 | WR-75 Cover |
| **WR-62** | Ku-band | 0.622 in / 15.80 mm | 0.311 in / 7.900 mm | 9.488 | 12.40 – 18.00 | UG-419/U |
| **WR-42** | K-band | 0.420 in / 10.67 mm | 0.170 in / 4.318 mm | 14.051 | 18.00 – 26.50 | UG-595/U |
| **WR-28** | Ka-band | 0.280 in / 7.112 mm | 0.140 in / 3.556 mm | 21.077 | 26.50 – 40.00 | UG-599/U |
| **WR-19** | U-band | 0.188 in / 4.775 mm | 0.094 in / 2.388 mm | 31.391 | 40.00 – 60.00 | UG-383/U |
| **WR-15** | V-band | 0.148 in / 3.759 mm | 0.074 in / 1.880 mm | 39.875 | 50.00 – 75.00 | UG-385/U |
| **WR-10** | W-band | 0.100 in / 2.540 mm | 0.050 in / 1.270 mm | 59.014 | 75.00 – 110.00 | UG-387/U |

---

## Input Parameters

| Parameter | Symbol | Units | Default / Example | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Broad Wall Width** | $a$ | $\text{mm}$, $\text{cm}$, $\text{in}$ | $22.86\text{ mm}$ (WR-90) | Dimension along major transverse axis ($x$). Governs dominant mode $f_c$. |
| **Narrow Wall Height** | $b$ | $\text{mm}$, $\text{cm}$, $\text{in}$ | $10.16\text{ mm}$ (WR-90) | Dimension along minor transverse axis ($y$). Governs higher-order modes & breakdown. |
| **Operating Frequency** | $f$ | $\text{GHz}$, $\text{MHz}$ | $10.0\text{ GHz}$ | System operating carrier frequency. Must satisfy $f > f_c$. |
| **Mode Indices** | $m, n$ | integers | $m=1, n=0$ | Number of half-period variations along $a$ and $b$ ($m \ge 0, n \ge 0$). |
| **Relative Permittivity** | $\epsilon_r$ | dimensionless | $1.000$ | Relative dielectric constant of the medium inside the guide. |
| **Relative Permeability** | $\mu_r$ | dimensionless | $1.000$ | Relative magnetic permeability of the medium inside the guide. |
| **Wall Conductivity** | $\sigma$ | $\text{S/m}$ | $5.8 \times 10^7$ | Electrical conductivity of the metallic walls (annealed copper). |
| **Dielectric Loss Tangent** | $\tan \delta$ | dimensionless | $0.000$ | Loss factor of dielectric filling material. |

---

## Output Parameters

| Parameter | Symbol | Units | Description |
| :--- | :--- | :--- | :--- |
| **Dominant Cutoff Frequency** | $f_{c,10}$ | $\text{GHz}$ | Cutoff frequency of the fundamental $\text{TE}_{10}$ mode. |
| **Selected Mode Cutoff** | $f_{c,mn}$ | $\text{GHz}$ | Cutoff frequency of the specified $(m, n)$ mode. |
| **Next Higher-Order Cutoff** | $f_{c,\text{next}}$ | $\text{GHz}$ | Threshold frequency where mode multimoding begins ($\text{TE}_{20}$ or $\text{TE}_{01}$). |
| **Recommended Frequency Range** | $f_{\text{min}} - f_{\text{max}}$ | $\text{GHz}$ | Standard operating envelope ($1.25\,f_{c,10}$ to $1.90\,f_{c,10}$). |
| **Cutoff Wavelength** | $\lambda_c$ | $\text{mm}$ | Cutoff wavelength for the selected mode ($\lambda_{c,10} = 2a$). |
| **Free-Space / Medium Wavelength** | $\lambda$ | $\text{mm}$ | Wavelength in unconfined dielectric medium ($\lambda = c / (f \sqrt{\mu_r \epsilon_r})$). |
| **Guide Wavelength** | $\lambda_g$ | $\text{mm}$ | Wavelength of phase progression along guide axis ($\lambda_g > \lambda$). |
| **Phase Constant** | $\beta$ | $\text{rad/m}$ | Propagation phase shift per unit longitudinal distance. |
| **Phase Velocity** | $v_p$ | $\text{m/s}$ | Apparent velocity of constant phase planes ($v_p > c$). |
| **Group Velocity** | $v_g$ | $\text{m/s}$ | Velocity of energy packet propagation ($v_g < c$). |
| **Wave Impedance** | $Z_{\text{TE}} / Z_{\text{TM}}$ | $\Omega$ | Ratio of transverse electric field to transverse magnetic field. |
| **Conductor Attenuation** | $\alpha_c$ | $\text{dB/m}$ | Attenuation due to ohmic dissipation in metallic walls. |
| **Peak Power Rating** | $P_{\text{max}}$ | $\text{kW}$ or $\text{MW}$ | Theoretical maximum power threshold limited by dielectric breakdown. |

---

## Application and Engineering Notes

### 1. The 2:1 Aspect Ratio ($a = 2b$)
- Standard rectangular waveguides adopt a nominal width-to-height ratio of $a = 2b$.
- This aspect ratio maximizes the single-mode bandwidth:
  $$\frac{f_{c,20}}{f_{c,10}} = \frac{c/a}{c/(2a)} = 2.0$$
- It yields an octave of theoretical bandwidth before the second TE mode ($\text{TE}_{20}$) and first orthogonal mode ($\text{TE}_{01}$) can propagate.
- Decreasing $b$ reduces power handling and increases conductor attenuation; increasing $b$ beyond $a/2$ lowers the cutoff frequency of $\text{TE}_{01}$, prematurely truncating the single-mode range.

### 2. Practical Operating Band Rule ($1.25 f_c$ to $1.90 f_c$)
- Engineers do not operate a waveguide across the full theoretical band ($1.0 f_c$ to $2.0 f_c$):
  - **Near cutoff ($f < 1.25 f_c$):** Guide wavelength $\lambda_g \to \infty$, wave impedance $Z_{\text{TE}} \to \infty$, dispersion is severe ($\partial v_g / \partial f \gg 1$), and conductor attenuation $\alpha_c$ spikes dramatically.
  - **Near the upper band edge ($f > 1.90 f_c$):** Any dimensional tolerance, flange misalignment, bend, or discontinuity can convert power into unwanted $\text{TE}_{20}$ or $\text{TE}_{01}$ modes.
- Consequently, industry-standard operating bands (e.g., X-band $8.2 - 12.4\text{ GHz}$ for WR-90) are bounded strictly within:
  $$1.25\,f_{c,10} \le f_{\text{op}} \le 1.90\,f_{c,10}$$

### 3. Waveguide Flanges and Connections
- Waveguide sections connect via precision flanges. Misalignments or gaps produce inductive/capacitive discontinuities that increase VSWR.
- **Cover Flanges:** Flat contact surfaces providing direct metallic contact; require precision alignment pins.
- **Choke Flanges:** Include a quarter-wavelength deep annular trough located a quarter-wavelength from the inner wall. The shorted stub transforms into an open circuit at the joint seam, minimizing RF leakage and arcing even with slight mechanical gaps.

---

## Worked Example

**Given (WR-90 Waveguide):**
- Inner broad wall: $a = 0.900\text{ in} = 22.86\text{ mm} = 0.02286\text{ m}$.
- Inner narrow wall: $b = 0.400\text{ in} = 10.16\text{ mm} = 0.01016\text{ m}$.
- Medium: Air ($\epsilon_r = 1.0, \mu_r = 1.0$).
- Frequency: $f = 10.0\text{ GHz}$.

**Step 1: Dominant Mode Cutoff Frequency ($f_{c,10}$):**
$$f_{c,10} = \frac{c}{2a} = \frac{2.99792 \times 10^8\text{ m/s}}{2 \times 0.02286\text{ m}} = 6.557\text{ GHz}$$

**Step 2: Second Mode Cutoff Frequency ($f_{c,20}$ and $f_{c,01}$):**
$$f_{c,20} = \frac{c}{a} = 2 \times 6.557 = 13.114\text{ GHz}$$
$$f_{c,01} = \frac{c}{2b} = \frac{2.99792 \times 10^8}{2 \times 0.01016} = 14.754\text{ GHz}$$
At $f = 10.0\text{ GHz}$, only the $\text{TE}_{10}$ mode propagates.

**Step 3: Free-space and Guide Wavelengths:**
$$\lambda_0 = \frac{c}{f} = \frac{2.99792 \times 10^8}{10.0 \times 10^9} = 0.02998\text{ m} = 29.98\text{ mm}$$

$$\sqrt{1 - \left(\frac{f_c}{f}\right)^2} = \sqrt{1 - \left(\frac{6.557}{10.0}\right)^2} = \sqrt{1 - 0.4299} = \sqrt{0.5701} \approx 0.7550$$

$$\lambda_g = \frac{\lambda_0}{0.7550} = \frac{29.98\text{ mm}}{0.7550} \approx 39.71\text{ mm}$$

**Step 4: Wave Impedance ($Z_{\text{TE}}$):**
$$Z_{\text{TE}} = \frac{\eta_0}{\sqrt{1 - (f_c/f)^2}} = \frac{376.73\,\Omega}{0.7550} \approx 499.0\,\Omega$$

**Step 5: Velocities:**
$$v_p = \frac{c}{0.7550} = 1.3245\,c \approx 3.971 \times 10^8\text{ m/s}$$
$$v_g = c \times 0.7550 = 0.7550\,c \approx 2.263 \times 10^8\text{ m/s}$$

---

## Reference

- [everything RF Rectangular Waveguide Calculator](https://www.everythingrf.com/rf-calculators/rectangular-waveguide-calculator)
- Pozar, D. M., *Microwave Engineering*, 4th Edition, John Wiley & Sons, Section 3.3: "Rectangular Waveguide".
- EIA Standard RS-261-B: *Rectangular Waveguides*.
