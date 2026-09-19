# Circular Waveguide Calculator

## Overview

A circular waveguide is a hollow, cylindrical metallic transmission line capable of supporting transverse electric ($\text{TE}_{nm}$) and transverse magnetic ($\text{TM}_{nm}$) electromagnetic wave modes. Unlike coaxial transmission lines, a hollow circular waveguide consists of a single conducting boundary and therefore cannot support a transverse electromagnetic ($\text{TEM}$) mode. 

Circular waveguides are widely employed in antenna feed systems, radar rotary joints, dual-polarized satellite feeds, and millimeter-wave communication links due to their cylindrical symmetry, mechanical rigidity, and low transmission loss. The fundamental mode with the lowest cutoff frequency is the $\text{TE}_{11}$ mode.

---

## Theory and Governing Equations

Electromagnetic wave propagation inside a perfectly conducting cylindrical pipe of inner radius $a$ (inner diameter $d = 2a$) filled with a uniform dielectric ($\epsilon = \epsilon_0 \epsilon_r$, $\mu = \mu_0 \mu_r$) is governed by the Helmholtz wave equation in cylindrical coordinates $(r, \phi, z)$:

$$\nabla^2 \psi + k^2 \psi = 0$$

where $\psi$ represents $H_z$ for $\text{TE}$ modes and $E_z$ for $\text{TM}$ modes, and $k = \omega \sqrt{\mu \epsilon} = \frac{2\pi f \sqrt{\mu_r \epsilon_r}}{c}$. The general field distributions involve Bessel functions of the first kind $J_n(k_c r)$ and their radial derivatives $J'_n(k_c r)$.

```
                     ┌──────────────────────────────┐
                     │    Circular Waveguide        │
                     │                              │
                     │          .--------.          │
                     │         /    ^     \         │
                     │        |   a |      |        │
                     │        |     +----->|        │
                     │        |     radius |        │
                     │         \          /         │
                     │          '--------'          │
                     │               |              │
                     │            Diameter d = 2a   │
                     │                              │
                     │    Propagation axis (z) ---> │
                     └──────────────────────────────┘
```

### 1. Cutoff Frequencies ($f_c$)

Propagation is only possible when the operating frequency $f$ is strictly greater than the cutoff frequency $f_c$ of the given mode.

#### Transverse Electric ($\text{TE}_{nm}$) Modes
For $\text{TE}$ modes ($E_z = 0$), the electric field boundary condition at the conducting wall requires:

$$\left. \frac{\partial H_z}{\partial r} \right|_{r = a} = 0 \implies J'_n(k_c a) = 0$$

The cutoff wavenumber is $k_{c,nm} = \frac{p'_{nm}}{a}$, where $p'_{nm}$ is the $m$-th zero of the derivative of the $n$-th order Bessel function $J'_n(x)$.

The cutoff frequency is:

$$f_{c,\text{TE}_{nm}} = \frac{p'_{nm} c}{2 \pi a \sqrt{\mu_r \epsilon_r}} = \frac{p'_{nm} c}{\pi d \sqrt{\mu_r \epsilon_r}}$$

For the **dominant $\text{TE}_{11}$ mode**, $p'_{11} \approx 1.84118$ (commonly rounded to $1.8412$):

$$f_{c,\text{TE}_{11}} = \frac{1.8412 \cdot c}{2 \pi a \sqrt{\mu_r \epsilon_r}} \approx \frac{0.29303 \cdot c}{a \sqrt{\mu_r \epsilon_r}}$$

In a lossless air-filled guide ($\epsilon_r = 1, \mu_r = 1$):

$$f_{c,\text{TE}_{11}} = \frac{1.8412 \times 2.99792 \times 10^8}{2 \pi a} \approx \frac{8.7848 \times 10^7}{a}\text{ Hz} \approx \frac{87.848}{a\text{ [mm]}}\text{ GHz}$$

#### Transverse Magnetic ($\text{TM}_{nm}$) Modes
For $\text{TM}$ modes ($H_z = 0$), the tangential electric field must vanish at $r = a$:

$$\left. E_z \right|_{r = a} = 0 \implies J_n(k_c a) = 0$$

The cutoff wavenumber is $k_{c,nm} = \frac{p_{nm}}{a}$, where $p_{nm}$ is the $m$-th zero of the $n$-th order Bessel function $J_n(x)$.

The cutoff frequency is:

$$f_{c,\text{TM}_{nm}} = \frac{p_{nm} c}{2 \pi a \sqrt{\mu_r \epsilon_r}} = \frac{p_{nm} c}{\pi d \sqrt{\mu_r \epsilon_r}}$$

For the lowest-order $\text{TM}$ mode, **$\text{TM}_{01}$**, $p_{01} \approx 2.40483$:

$$f_{c,\text{TM}_{01}} = \frac{2.4048 \cdot c}{2 \pi a \sqrt{\mu_r \epsilon_r}} \approx \frac{0.38274 \cdot c}{a \sqrt{\mu_r \epsilon_r}}$$

---

### 2. Bessel Function Zeros for Circular Waveguide Modes

The roots $p'_{nm}$ and $p_{nm}$ determine the hierarchy of propagating modes:

| Mode | Type | Bessel Root | Numerical Value | Normalized $f_c / f_{c,\text{TE}_{11}}$ | Description / Significance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **$\text{TE}_{11}$** | TE | $p'_{11}$ | **1.8412** | **1.000** | **Dominant mode**; lowest cutoff frequency |
| **$\text{TM}_{01}$** | TM | $p_{01}$ | **2.4048** | **1.306** | Lowest TM mode; circularly symmetric |
| **$\text{TE}_{21}$** | TE | $p'_{21}$ | **3.0542** | **1.659** | Second higher-order TE mode |
| **$\text{TE}_{01}$** | TE | $p'_{01}$ | **3.8317** | **2.081** | Circular electric mode; ultra-low attenuation |
| **$\text{TM}_{11}$** | TM | $p_{11}$ | **3.8317** | **2.081** | Degenerate with $\text{TE}_{01}$ mode |
| **$\text{TE}_{31}$** | TE | $p'_{31}$ | **4.2012** | **2.282** | Higher-order azimuthal mode |
| **$\text{TM}_{21}$** | TM | $p_{21}$ | **5.1356** | **2.789** | Higher-order TM mode |
| **$\text{TE}_{12}$** | TE | $p'_{12}$ | **5.3314** | **2.896** | Second radial TE mode |

---

### 3. Guide Wavelength ($\lambda_g$)

The guide wavelength $\lambda_g$ is the distance along the longitudinal axis ($z$) over which the phase of the propagating wave changes by $2\pi$ radians:

$$\lambda_g = \frac{\lambda}{\sqrt{1 - \left(\frac{f_c}{f}\right)^2}} = \frac{\lambda}{\sqrt{1 - \left(\frac{\lambda}{\lambda_c}\right)^2}}$$

where:
- $\lambda = \frac{c}{f \sqrt{\mu_r \epsilon_r}}$ is the unbounded medium wavelength (free-space wavelength $\lambda_0$ when air-filled).
- $\lambda_c = \frac{2\pi a}{p'_{nm}}$ (for $\text{TE}$) or $\frac{2\pi a}{p_{nm}}$ (for $\text{TM}$) is the cutoff wavelength.
  - For dominant $\text{TE}_{11}$: $\lambda_{c,\text{TE}_{11}} = \frac{2\pi a}{1.8412} \approx 3.4126 \cdot a \approx 1.7063 \cdot d$.

Because $\sqrt{1 - (f_c/f)^2} < 1$ for propagating signals ($f > f_c$), the guide wavelength is always **longer** than the unbounded medium wavelength:

$$\lambda_g > \lambda$$

---

### 4. Propagation Constant and Phase Velocity

The longitudinal phase constant $\beta$ is given by:

$$\beta = \frac{2\pi}{\lambda_g} = k \sqrt{1 - \left(\frac{f_c}{f}\right)^2} = \frac{2\pi f \sqrt{\mu_r \epsilon_r}}{c} \sqrt{1 - \left(\frac{f_c}{f}\right)^2}$$

The phase velocity $v_p$ (apparent speed of constant-phase wavefronts):

$$v_p = \frac{\omega}{\beta} = \frac{c}{\sqrt{\mu_r \epsilon_r} \sqrt{1 - (f_c/f)^2}} > \frac{c}{\sqrt{\mu_r \epsilon_r}}$$

The group velocity $v_g$ (speed of energy and information transmission):

$$v_g = \frac{d\omega}{d\beta} = \frac{c}{\sqrt{\mu_r \epsilon_r}} \sqrt{1 - \left(\frac{f_c}{f}\right)^2} < \frac{c}{\sqrt{\mu_r \epsilon_r}}$$

Their product satisfies the fundamental relation:

$$v_p \cdot v_g = v^2 = \frac{c^2}{\mu_r \epsilon_r}$$

---

### 5. Wave Impedance ($Z$)

The intrinsic wave impedance of the propagating mode relates the transverse electric and magnetic field components:

- **For $\text{TE}_{nm}$ modes:**
  $$Z_{\text{TE}} = \frac{\eta}{\sqrt{1 - \left(\frac{f_c}{f}\right)^2}} = \frac{\eta \lambda_g}{\lambda} > \eta$$

- **For $\text{TM}_{nm}$ modes:**
  $$Z_{\text{TM}} = \eta \sqrt{1 - \left(\frac{f_c}{f}\right)^2} = \frac{\eta \lambda}{\lambda_g} < \eta$$

where $\eta = \sqrt{\frac{\mu}{\epsilon}} \approx \frac{376.73\,\Omega}{\sqrt{\epsilon_r}}$ is the intrinsic impedance of the filling medium.

---

### 6. Conductor Attenuation ($\alpha_c$)

Wall losses caused by finite conductor conductivity $\sigma$ produce an attenuation constant $\alpha_c$ ($\text{Np/m}$):

- **For $\text{TE}_{11}$ mode:**
  $$\alpha_{c,\text{TE}_{11}} = \frac{R_s}{a \eta \sqrt{1 - (f_c/f)^2}} \left[ \left(\frac{f_c}{f}\right)^2 + \frac{1}{(p'_{11})^2 - 1} \right] = \frac{R_s}{a \eta \sqrt{1 - (f_c/f)^2}} \left[ \left(\frac{f_c}{f}\right)^2 + 0.4185 \right]$$

- **For circular $\text{TE}_{01}$ mode:**
  $$\alpha_{c,\text{TE}_{01}} = \frac{R_s}{a \eta \sqrt{1 - (f_c/f)^2}} \left(\frac{f_c}{f}\right)^2$$

where $R_s = \sqrt{\frac{\pi f \mu_0}{\sigma}}$ is the surface resistivity of the waveguide metal walls.

> [!NOTE]
> For the $\text{TE}_{01}$ mode, wall currents are purely circumferential ($\phi$-directed), meaning there are no longitudinal currents crossing wall junctions. As frequency increases well above cutoff ($f \gg f_c$), $\alpha_{c,\text{TE}_{01}}$ decreases monotonically as $f^{-3/2}$, making it unique among microwave transmission structures for ultra-low-loss long-distance millimeter-wave transmission.

---

## Input Parameters

| Parameter | Symbol | Units | Default / Typical | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Inner Radius** | $a$ | $\text{mm}$, $\text{cm}$, $\text{in}$ | $10.0\text{ mm}$ | Internal radius of the circular cross-section ($a = d/2$). |
| **Inner Diameter** | $d$ | $\text{mm}$, $\text{cm}$, $\text{in}$ | $20.0\text{ mm}$ | Internal diameter of the circular cross-section ($d = 2a$). |
| **Operating Frequency** | $f$ | $\text{GHz}$, $\text{MHz}$ | $12.0\text{ GHz}$ | Excitation signal frequency. Must satisfy $f > f_c$. |
| **Selected Mode** | $\text{Mode}$ | — | $\text{TE}_{11}$ | Wave propagation mode ($\text{TE}_{11}$, $\text{TM}_{01}$, $\text{TE}_{21}$, $\text{TE}_{01}$, etc.). |
| **Relative Permittivity** | $\epsilon_r$ | dimensionless | $1.000$ | Dielectric constant of the filling material ($1.0$ for air/vacuum, $2.1$ for PTFE). |
| **Relative Permeability** | $\mu_r$ | dimensionless | $1.000$ | Magnetic permeability of the dielectric medium ($1.0$ for non-magnetic). |
| **Wall Conductivity** | $\sigma$ | $\text{S/m}$ | $5.8 \times 10^7\text{ S/m}$ | Conductivity of waveguide walls (e.g., copper $\approx 5.8 \times 10^7$, aluminum $\approx 3.7 \times 10^7$). |

---

## Output Parameters

| Parameter | Symbol | Units | Description |
| :--- | :--- | :--- | :--- |
| **Cutoff Frequency** | $f_c$ | $\text{GHz}$ | Lower frequency threshold below which wave decays evanescently. |
| **Cutoff Wavelength** | $\lambda_c$ | $\text{mm}$ | Unbounded wavelength corresponding to $f_c$ ($\lambda_c = 2\pi a / p$). |
| **Free-Space / Medium Wavelength** | $\lambda$ | $\text{mm}$ | Wavelength in an unbounded medium at operating frequency $f$. |
| **Guide Wavelength** | $\lambda_g$ | $\text{mm}$ | Spatial wavelength of the field pattern along the guide axis ($z$). |
| **Phase Constant** | $\beta$ | $\text{rad/m}$ | Propagation phase shift per unit length ($\beta = 2\pi / \lambda_g$). |
| **Phase Velocity** | $v_p$ | $\text{m/s}$ or $c$ | Velocity of wavefront phase progression along the waveguide ($v_p > c$). |
| **Group Velocity** | $v_g$ | $\text{m/s}$ or $c$ | Velocity of modulation envelope and energy transport ($v_g < c$). |
| **Wave Impedance** | $Z_w$ | $\Omega$ | Transverse wave impedance ($Z_{\text{TE}}$ or $Z_{\text{TM}}$). |
| **Single-Mode Bandwidth** | $\text{BW}_{\text{SM}}$ | $\text{GHz}$ | Useful frequency span between $f_{c,\text{TE}_{11}}$ and $f_{c,\text{TM}_{01}}$. |
| **Conductor Attenuation** | $\alpha_c$ | $\text{dB/m}$ | Loss per unit length due to finite metallic wall conductivity. |

---

## Application and Engineering Notes

### 1. Single-Mode Operating Range
- Unlike standard rectangular waveguides ($a = 2b$) which exhibit an octave ($2:1$) theoretical ratio between the dominant mode ($\text{TE}_{10}$) and the second mode ($\text{TE}_{20}$), a circular waveguide has a much narrower single-mode bandwidth:
  $$\frac{f_{c,\text{TM}_{01}}}{f_{c,\text{TE}_{11}}} = \frac{2.4048}{1.8412} \approx 1.306$$
- In practical systems, the recommended operating frequency range for the $\text{TE}_{11}$ mode is restricted to:
  $$1.05\,f_{c,\text{TE}_{11}} \le f \le 0.95\,f_{c,\text{TM}_{01}} \implies 1.05\,f_{c,\text{TE}_{11}} \le f \le 1.24\,f_{c,\text{TE}_{11}}$$
  This allows only about a **$20\%$ to $25\%$ bandwidth** before higher-order mode excitation occurs.

### 2. Polarization Degeneracy and Instability
- The dominant $\text{TE}_{11}$ mode possesses two degenerate orthogonal polarization states (horizontal and vertical).
- Any mechanical imperfection, elliptical eccentricity, seam weld, or internal bend can cause cross-coupling and rotate the polarization vector, leading to depolarization loss.
- For this reason, circular waveguides are ideal when circular polarization (CP) or dual-linear orthogonal polarizations are explicitly desired (e.g., in satellite communications feeds and orthomode transducers / OMTs).

### 3. Rotary Joints
- Radar antennas requiring continuous $360^\circ$ azimuth mechanical rotation frequently use circular waveguides operating in the radially symmetric **$\text{TM}_{01}$ mode** or **$\text{TE}_{01}$ mode**.
- Because these modes exhibit no azimuthal variations ($\partial / \partial \phi = 0$), mechanical rotation of one section relative to another introduces zero phase or amplitude modulation.

### 4. Horn Antennas and Feeds
- Conical horn antennas and scalar corrugated feed horns transition directly from circular waveguide sections.
- Adding circumferential corrugations (quarter-wavelength deep) along the circular boundary equalizes E-plane and H-plane boundary conditions, synthesizing the hybrid $\text{HE}_{11}$ mode with symmetric radiation patterns and near-zero cross-polarization.

---

## Worked Example

**Given:**
- Air-filled circular waveguide: inner radius $a = 11.5\text{ mm}$ (diameter $d = 23.0\text{ mm}$).
- Dielectric: $\epsilon_r = 1.0$, $\mu_r = 1.0$.
- Operating frequency: $f = 10.0\text{ GHz}$.

**Step 1: Calculate dominant mode ($\text{TE}_{11}$) cutoff frequency:**
$$f_{c,\text{TE}_{11}} = \frac{1.8412 \times 2.99792 \times 10^8\text{ m/s}}{2 \pi \times (11.5 \times 10^{-3}\text{ m})} = \frac{5.51977 \times 10^8}{0.072257} \approx 7.639\text{ GHz}$$

**Step 2: Calculate higher-order mode ($\text{TM}_{01}$) cutoff frequency:**
$$f_{c,\text{TM}_{01}} = \frac{2.4048 \times 2.99792 \times 10^8\text{ m/s}}{2 \pi \times (11.5 \times 10^{-3}\text{ m})} \approx 9.979\text{ GHz}$$

*Note: At $f = 10.0\text{ GHz}$, the $\text{TM}_{01}$ mode is just beginning to propagate, meaning single-mode operation requires $f < 9.98\text{ GHz}$.*

**Step 3: Unbounded free-space wavelength:**
$$\lambda = \frac{c}{f} = \frac{2.99792 \times 10^8}{10.0 \times 10^9} = 0.02998\text{ m} = 29.98\text{ mm}$$

**Step 4: Guide wavelength for $\text{TE}_{11}$ mode at $f = 10.0\text{ GHz}$:**
$$\sqrt{1 - \left(\frac{f_c}{f}\right)^2} = \sqrt{1 - \left(\frac{7.639}{10.0}\right)^2} = \sqrt{1 - 0.5835} = \sqrt{0.4165} \approx 0.6453$$

$$\lambda_g = \frac{29.98\text{ mm}}{0.6453} \approx 46.46\text{ mm}$$

**Step 5: Wave impedance ($Z_{\text{TE}}$):**
$$Z_{\text{TE}} = \frac{\eta_0}{\sqrt{1 - (f_c/f)^2}} = \frac{376.73\,\Omega}{0.6453} \approx 583.8\,\Omega$$

---

## Reference

- [everything RF Circular Waveguide Calculator](https://www.everythingrf.com/rf-calculators/circular-waveguide-calculator)
- Pozar, D. M., *Microwave Engineering*, 4th Edition, John Wiley & Sons, Section 3.4: "Circular Waveguide".
- Balanis, C. A., *Advanced Engineering Electromagnetics*, 2nd Edition, John Wiley & Sons.
