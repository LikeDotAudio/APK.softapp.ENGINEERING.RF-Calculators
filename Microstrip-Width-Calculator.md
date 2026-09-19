# Microstrip Width Calculator

A comprehensive technical reference and synthesis guide for calculating the required physical conductor width ($W$) of a microstrip transmission line to achieve a specific target characteristic impedance ($Z_0$) on a dielectric substrate.

---

## 1. Overview & Description

In printed circuit board (PCB) RF design and high-speed digital layout, engineers frequently need to determine the required trace width $W$ for standard characteristic impedances (such as $50\,\Omega$ for single-ended RF lines or $75\,\Omega$ for video/CATV lines), given the substrate thickness $h$, dielectric constant $\varepsilon_r$, and copper foil thickness $t$.

This inverse process is known as **microstrip synthesis**. Because the closed-form analysis formulas for microstrip lines are transcendental, exact inversion requires numerical root-finding or analytical synthesis approximations. The most widely adopted closed-form synthesis model was developed by **E. O. Hammerstad (1975, 1977)** and refined by **Hammerstad & Jensen (1980)**, providing accuracy typically better than $1\%$ over practical microwave engineering dimensions.

```
                  Trace Conductor
                  <------W------>
                 +---------------+  ^
                 |  Copper Trace |  | t (Conductor Thickness)
  Air (er = 1)   +---------------+  v
======================================================
  Dielectric Substrate (er)                         ^
                                                    | h (Dielectric Height)
======================================================
  Continuous Reference Ground Plane                 v
```

---

## 2. Theoretical Formulas & Equations

### 2.1 Hammerstad Synthesis Model
The normalized width $u = W/h$ is determined based on whether the line is relatively narrow ($u \le 2$) or wide ($u > 2$).

#### Case 1: Narrow Lines ($W/h \le 2$ or $Z_0 > \frac{44 - 2\varepsilon_r}{\sqrt{\varepsilon_r + 1}}$)

First compute intermediate factor $A$:

$$A = \frac{Z_0}{60} \sqrt{\frac{\varepsilon_r + 1}{2}} + \frac{\varepsilon_r - 1}{\varepsilon_r + 1} \left( 0.23 + \frac{0.11}{\varepsilon_r} \right)$$

Then calculate the normalized width ratio:

$$\frac{W}{h} = \frac{8 \, e^A}{e^{2A} - 2}$$

#### Case 2: Wide Lines ($W/h > 2$ or $Z_0 \le \frac{44 - 2\varepsilon_r}{\sqrt{\varepsilon_r + 1}}$)

First compute intermediate factor $B$:

$$B = \frac{377 \, \pi}{2 \, Z_0 \sqrt{\varepsilon_r}} = \frac{60 \, \pi^2}{Z_0 \sqrt{\varepsilon_r}} \approx \frac{592.176}{Z_0 \sqrt{\varepsilon_r}}$$

Then calculate the normalized width ratio:

$$\frac{W}{h} = \frac{2}{\pi} \left[ B - 1 - \ln(2B - 1) + \frac{\varepsilon_r - 1}{2 \, \varepsilon_r} \left( \ln(B - 1) + 0.39 - \frac{0.61}{\varepsilon_r} \right) \right]$$

#### Physical Conductor Width ($W$):
$$W = \left( \frac{W}{h} \right) \times h$$

---

### 2.2 Conductor Thickness Correction (Wheeler Model)
Real PCB traces have finite copper thickness $t$. The vertical sidewalls add fringing capacitance to ground, which lowers line impedance. To account for finite thickness during synthesis, the ideal synthesized zero-thickness width $W_{\text{ideal}}$ must be offset:

$$W_{\text{actual}} = W_{\text{ideal}} - \Delta W$$

where Wheeler's thickness correction $\Delta W$ is defined as:

$$\Delta W = \begin{cases}
\dfrac{t}{\pi} \left[ 1 + \ln\left( \dfrac{4\pi W_{\text{ideal}}}{t} \right) \right] & \text{for } \dfrac{W}{h} \le \dfrac{1}{2\pi} \\[1.5ex]
\dfrac{t}{\pi} \left[ 1 + \ln\left( \dfrac{2h}{t} \right) \right] & \text{for } \dfrac{W}{h} > \dfrac{1}{2\pi}
\end{cases}$$

An optional substrate correction reduces $\Delta W$ slightly for high permittivity:

$$\Delta W_{\text{corr}} = \Delta W \left[ 1 - \frac{1}{2} \left( \frac{t/h}{\varepsilon_r + 1} \right) \right]$$

---

### 2.3 Resulting Effective Permittivity & Electrical Length
Once $W/h$ is synthesized, the effective relative permittivity $\varepsilon_{\text{eff}}$ can be calculated via the standard quasi-TEM relation:

$$\varepsilon_{\text{eff}} = \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2} \frac{1}{\sqrt{1 + 12 \, (h/W)}}$$

- **Propagation Velocity ($v_p$):**
  $$v_p = \frac{c}{\sqrt{\varepsilon_{\text{eff}}}} \quad [\text{m/s}]$$

- **Propagation Delay ($t_{pd}$):**
  $$t_{pd} = \frac{1}{v_p} = \frac{\sqrt{\varepsilon_{\text{eff}}}}{c} \approx 84.72 \sqrt{\varepsilon_{\text{eff}}} \quad [\text{ps/in}]$$

- **Guided Wavelength ($\lambda_g$ at frequency $f_0$):**
  $$\lambda_g = \frac{v_p}{f_0} = \frac{c}{f_0 \sqrt{\varepsilon_{\text{eff}}}}$$

- **Quarter-Wave Transformer Length ($\lambda_g / 4$):**
  $$\ell_{\lambda/4} = \frac{\lambda_g}{4} = \frac{c}{4 f_0 \sqrt{\varepsilon_{\text{eff}}}}$$

---

## 3. Input Parameters

| Parameter | Symbol | Standard Units | Alternative Units | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Target Characteristic Impedance** | $Z_0$ | $\Omega$ | — | Desired transmission line impedance (typically $50\,\Omega$ or $75\,\Omega$) |
| **Dielectric Constant** | $\varepsilon_r$ | Dimensionless | — | Relative permittivity of PCB laminate (e.g., $4.2$ for FR-4, $3.48$ for RO4350B) |
| **Substrate Height** | $h$ | $\text{mm}$ | $\text{mils}$ | Thickness of dielectric core or prepreg layer |
| **Trace Thickness** | $t$ | $\text{mm}$ | $\text{mils}$ / $\text{oz Cu}$ | Conductor thickness (optional, defaults to zero or $1\,\text{oz} \approx 35\,\mu\text{m}$) |
| **Design Frequency** | $f_0$ | $\text{GHz}$ | $\text{MHz}$ | Optional operating frequency for wavelength and delay calculations |

---

## 4. Output Parameters

| Parameter | Symbol | Standard Units | Alternative Units | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Synthesized Trace Width** | $W$ | $\text{mm}$ | $\text{mils}$ | Calculated trace width required to meet target $Z_0$ |
| **Width-to-Height Ratio** | $W/h$ | Dimensionless | Dimensionless | Normalized trace aspect ratio |
| **Effective Dielectric Constant** | $\varepsilon_{\text{eff}}$ | Dimensionless | Dimensionless | Resulting quasi-TEM effective permittivity |
| **Propagation Velocity** | $v_p$ | $\text{m/s}$ | $\%$ of $c$ | Phase velocity along the synthesized line |
| **Propagation Delay** | $t_{pd}$ | $\text{ps/mm}$ | $\text{ps/in}$ | Signal transit time per unit length |
| **Guided Wavelength** | $\lambda_g$ | $\text{mm}$ | $\text{mils}$ | Electrical wavelength at design frequency $f_0$ |
| **Quarter-Wavelength ($\lambda/4$)** | $\ell_{\lambda/4}$| $\text{mm}$ | $\text{mils}$ | Length of quarter-wave matching stub or transformer |

---

## 5. Application & Engineering Notes

### 5.1 Common Substrate Benchmarks for $50\,\Omega$ Lines
For standard $50\,\Omega$ microstrip designs across prevalent RF laminates:
- **FR-4 Standard ($\varepsilon_r \approx 4.2$):** $W/h \approx 1.90$.
  - Substrate $h = 1.6\,\text{mm}$ ($62\,\text{mil}$) $\implies W \approx 3.0\,\text{mm}$ ($118\,\text{mil}$).
  - Multi-layer prepreg $h = 0.2\,\text{mm}$ ($8\,\text{mil}$) $\implies W \approx 0.38\,\text{mm}$ ($15\,\text{mil}$).
- **Rogers RO4350B ($\varepsilon_r \approx 3.66$):** $W/h \approx 2.15$.
  - Substrate $h = 0.508\,\text{mm}$ ($20\,\text{mil}$) $\implies W \approx 1.10\,\text{mm}$ ($43\,\text{mil}$).
- **Rogers RO4003C ($\varepsilon_r \approx 3.55$):** $W/h \approx 2.21$.
  - Substrate $h = 0.813\,\text{mm}$ ($32\,\text{mil}$) $\implies W \approx 1.80\,\text{mm}$ ($71\,\text{mil}$).
- **RT/duroid 5880 ($\varepsilon_r \approx 2.20$):** $W/h \approx 3.10$.
  - Substrate $h = 0.787\,\text{mm}$ ($31\,\text{mil}$) $\implies W \approx 2.44\,\text{mm}$ ($96\,\text{mil}$).

### 5.2 DRC Rules & Manufacturing Constraints
- **Minimum Etchable Feature Size:** Standard low-cost PCB processes generally support down to $4\,\text{mil}$ ($0.1\,\text{mm}$) trace and space widths. Advanced HDI processes support down to $2 - 3\,\text{mil}$ ($50 - 75\,\mu\text{m}$). If synthesis yields $W < W_{\min}$, select a thinner substrate layer $h$.
- **Etch Factor & Trapezoidal Cross-Section:** During chemical etching, copper traces etch faster at the top than the bottom, producing a trapezoidal cross-section with a typical top-to-bottom narrowing of $\sim 0.5 - 1.0 \times t$. PCB manufacturers routinely apply width compensation (etch compensation) to Gerber data to deliver the specified nominal width at the trace midpoint.

### 5.3 High-Impedance vs. Low-Impedance Lines in RF Matching Networks
In distributed filter and matching network design (such as stepped-impedance low-pass filters):
- **High Impedance Lines ($Z_0 \approx 90 - 120\,\Omega$):** Act as equivalent series inductors ($L \approx Z_0 \ell / v_p$). The maximum achievable impedance is limited by the minimum manufacturable trace width $W_{\min}$ and current-carrying capability.
- **Low Impedance Lines ($Z_0 \approx 15 - 25\,\Omega$):** Act as equivalent shunt capacitors ($C \approx \ell / (Z_0 v_p)$). The minimum impedance is constrained by transverse resonance modes when the trace width approaches $\lambda_g / 2$.

### 5.4 Validity & Model Accuracy
Hammerstad's synthesis equations provide:
- Average accuracy: $< 0.5\%$
- Worst-case maximum error: $< 1\%$ across $0.05 \le W/h \le 20$ and $1 \le \varepsilon_r \le 128$.
For millimeter-wave designs above $20\,\text{GHz}$, frequency-dependent dispersion should be verified to confirm that effective permittivity $\varepsilon_{\text{eff}}(f)$ remains within system phase-margin budgets.

---

## 6. Reference Link

- **everything RF Microstrip Width Calculator:**  
  [https://www.everythingrf.com/rf-calculators/microstrip-width-calculator](https://www.everythingrf.com/rf-calculators/microstrip-width-calculator)
