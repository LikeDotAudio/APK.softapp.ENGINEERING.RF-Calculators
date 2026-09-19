# Coaxial Cable Calculator

A technical documentation and design reference for the electrical modeling and analysis of coaxial cables and cylindrical transmission lines.

---

## 1. Overview & Description

A **coaxial cable** is a two-conductor cylindrical transmission line consisting of a central circular inner conductor of outside diameter $d$, coaxially enclosed by a tubular outer shield conductor of inside diameter $D$. The annular cylindrical space between the inner and outer conductors is uniformly filled with a dielectric insulating material characterized by relative permittivity $\varepsilon_r$ and relative permeability $\mu_r$ (typically $\mu_r = 1.0$ for non-magnetic dielectrics).

Because the coaxial geometry possesses complete azimuthal symmetry and two separate conductors, it supports a pure **Transverse Electro-Magnetic (TEM) mode** as its fundamental propagation mode:
- **No Lower Cutoff Frequency:** The TEM mode propagates from direct current ($0\,\text{Hz}$) up into microwave frequencies.
- **Complete Electromagnetic Shielding:** Currents on the inner surface of the outer shield return the center conductor current, preventing electromagnetic fields from radiating externally and isolating signals from external noise.
- **Higher-Order Mode Limits:** At sufficiently high frequencies, waveguide-type higher-order modes (predominantly the $\text{TE}_{11}$ mode) can propagate, introducing multi-modal dispersion and signal distortion. The single-mode operating limit is governed by the $\text{TE}_{11}$ cutoff frequency ($f_c$).

```
                Cross-Sectional View
             ==========================
            /                          \
           /      Dielectric (er)       \
          |        +------------+        |
          |       /   Inner      \       |
          |      |  Conductor (d) |      |
          |       \              /       |
          |        +------------+        |
           \                            /
            \                          /
             ==========================
             <---------- D ----------->
             (Outer Conductor Inside Dia)
```

---

## 2. Theoretical Formulas & Equations

### 2.1 Characteristic Impedance ($Z_0$)
The exact wave impedance for a TEM cylindrical coaxial transmission line is derived from Maxwell's equations:

$$Z_0 = \frac{\eta}{2\pi} \, \ln\left( \frac{D}{d} \right) = \frac{1}{2\pi} \sqrt{\frac{\mu_0 \mu_r}{\varepsilon_0 \varepsilon_r}} \, \ln\left( \frac{D}{d} \right) \quad [\Omega]$$

For non-magnetic dielectric insulators ($\mu_r = 1.0$), using the free-space intrinsic impedance $\eta_0 \approx 376.7303 \, \Omega \approx 120\pi \, \Omega$:

$$Z_0 = \frac{59.958}{\sqrt{\varepsilon_r}} \, \ln\left( \frac{D}{d} \right) \quad [\Omega]$$

Converting the natural logarithm to base-10 logarithm ($\ln(x) = \ln(10) \cdot \log_{10}(x) \approx 2.302585 \cdot \log_{10}(x)$):

$$Z_0 = \frac{138.05}{\sqrt{\varepsilon_r}} \, \log_{10}\left( \frac{D}{d} \right) \approx \frac{138}{\sqrt{\varepsilon_r}} \, \log_{10}\left( \frac{D}{d} \right) \quad [\Omega]$$

---

### 2.2 Distributed Capacitance per Unit Length ($C$)
The electrostatic capacitance per unit length between the two concentric cylinders is:

$$C = \frac{2\pi \, \varepsilon_0 \, \varepsilon_r}{\ln(D/d)} \quad [\text{F/m}]$$

Using $\varepsilon_0 \approx 8.8541878 \times 10^{-12}\,\text{F/m}$:

$$C = \frac{55.632 \times 10^{-12} \, \varepsilon_r}{\ln(D/d)} \quad [\text{F/m}] = \frac{24.16 \, \varepsilon_r}{\log_{10}(D/d)} \quad [\text{pF/m}]$$

In imperial units:
$$C \approx \frac{7.36 \, \varepsilon_r}{\log_{10}(D/d)} \quad [\text{pF/ft}]$$

---

### 2.3 Distributed Inductance per Unit Length ($L$)
The external magnetostatic inductance per unit length is:

$$L = \frac{\mu_0 \, \mu_r}{2\pi} \, \ln\left( \frac{D}{d} \right) \quad [\text{H/m}]$$

Using $\mu_0 = 4\pi \times 10^{-7}\,\text{H/m}$ with $\mu_r = 1.0$:

$$L = 2 \times 10^{-7} \, \ln\left( \frac{D}{d} \right) \quad [\text{H/m}] = 0.2 \, \ln\left( \frac{D}{d} \right) \quad [\mu\text{H/m}]$$

In base-10 logarithmic form:
$$L = 0.4605 \, \log_{10}\left( \frac{D}{d} \right) \quad [\mu\text{H/m}] = 460.5 \, \log_{10}\left( \frac{D}{d} \right) \quad [\text{nH/m}]$$

In imperial units:
$$L \approx 140.4 \, \log_{10}\left( \frac{D}{d} \right) \quad [\text{nH/ft}]$$

*Consistency Check:*
$$Z_0 = \sqrt{\frac{L}{C}}, \quad v_p = \frac{1}{\sqrt{L \, C}} = \frac{c}{\sqrt{\varepsilon_r \, \mu_r}}$$

---

### 2.4 Propagation Velocity & Delay
- **Phase Velocity ($v_p$):**
  $$v_p = \frac{c}{\sqrt{\varepsilon_r \, \mu_r}} \quad [\text{m/s}]$$

- **Velocity Factor ($\text{VF}$):**
  $$\text{VF} = \frac{v_p}{c} = \frac{1}{\sqrt{\varepsilon_r \, \mu_r}} \times 100\%$$

- **Propagation Delay ($t_{pd}$):**
  $$t_{pd} = \frac{1}{v_p} = \frac{\sqrt{\varepsilon_r}}{c} \approx 3.3356 \sqrt{\varepsilon_r} \quad [\text{ns/m}] \approx 1.0167 \sqrt{\varepsilon_r} \quad [\text{ns/ft}]$$

---

### 2.5 Higher-Order Mode Cutoff Frequency ($f_{c,\text{TE}_{11}}$)
The first higher-order non-TEM waveguide mode excited in coaxial lines is the **$\text{TE}_{11}$ mode**. Below this cutoff frequency, only the desired TEM mode can propagate:

$$f_c \approx \frac{c}{\pi \, \left( \dfrac{D + d}{2} \right) \sqrt{\varepsilon_r}} = \frac{2 \, c}{\pi \, (D + d) \sqrt{\varepsilon_r}}$$

In practical engineering units:
- With diameters $D$ and $d$ in **millimeters ($\text{mm}$)**:
  $$f_c \approx \frac{190.986}{(D + d) \sqrt{\varepsilon_r}} \quad [\text{GHz}]$$

- With diameters $D$ and $d$ in **inches ($\text{in}$)**:
  $$f_c \approx \frac{7.519}{(D + d) \sqrt{\varepsilon_r}} \quad [\text{GHz}]$$

#### Maximum Recommended Usable Frequency ($f_{\text{usable}}$):
To provide a safety margin against phase distortion and resonance caused by manufacturing eccentricities:
$$f_{\text{usable}} = 0.90 \times f_c$$

---

## 3. Input Parameters

| Parameter | Symbol | Standard Units | Alternative Units | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Inner Conductor Diameter** | $d$ | $\text{mm}$ | $\text{inches}$ / $\text{mils}$ | Outside diameter of the central signal conductor |
| **Outer Conductor Inside Diameter** | $D$ | $\text{mm}$ | $\text{inches}$ / $\text{mils}$ | Inside diameter of the outer cylindrical shield |
| **Dielectric Constant** | $\varepsilon_r$ | Dimensionless | — | Relative permittivity of dielectric insulator |
| **Relative Permeability** | $\mu_r$ | Dimensionless | — | Relative magnetic permeability (defaults to $1.0$) |

---

## 4. Output Parameters

| Parameter | Symbol | Standard Units | Alternative Units | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Characteristic Impedance** | $Z_0$ | $\Omega$ | — | TEM mode characteristic impedance |
| **Capacitance per Unit Length** | $C$ | $\text{pF/m}$ | $\text{pF/ft}$ | Distributed shunt capacitance |
| **Inductance per Unit Length** | $L$ | $\text{nH/m}$ | $\text{nH/ft}$ | Distributed series inductance |
| **Velocity Factor** | $\text{VF}$ | $\%$ | Fraction | Ratio of propagation speed to light speed $c$ |
| **Propagation Velocity** | $v_p$ | $\text{m/s}$ | $\text{km/s}$ | Signal phase velocity along the cable |
| **Propagation Delay** | $t_{pd}$ | $\text{ns/m}$ | $\text{ns/ft}$ | Signal transit time per unit physical length |
| **$\text{TE}_{11}$ Cutoff Frequency** | $f_c$ | $\text{GHz}$ | $\text{MHz}$ | Theoretical upper frequency cutoff for single TEM mode |
| **Max Recommended Frequency** | $f_{\text{usable}}$ | $\text{GHz}$ | $\text{MHz}$ | $90\%$ of $f_c$ for distortion-free single-mode operation |

---

## 5. Application & Engineering Notes

### 5.1 The Origin of $50\,\Omega$ and $75\,\Omega$ Standards
Why are RF transmission systems standardized around $50\,\Omega$ and $75\,\Omega$? The geometry ratio $x = D/d$ optimizes different performance criteria:
1. **Minimum RF Attenuation ($76.7\,\Omega$):**  
   Conductor attenuation due to skin effect is proportional to:
   $$\alpha_c \propto \frac{\frac{1}{d} + \frac{1}{D}}{\ln(D/d)} = \frac{1 + x}{x \ln(x)}$$
   Minimizing this function yields $x = D/d \approx 3.5911$. In air ($\varepsilon_r = 1$), this yields:
   $$Z_0 = 60 \ln(3.5911) \approx 76.7 \, \Omega \approx 75 \, \Omega$$
   Consequently, $75\,\Omega$ is chosen for broadcast television, CATV, and long-haul links where lowest signal loss is paramount.
2. **Maximum Power Handling ($30.0\,\Omega$):**  
   Dielectric breakdown voltage is proportional to $d \ln(D/d)$. Power handling $P = V^2 / (2 Z_0) \propto d^2 \ln(D/d)$. Maximizing power handling yields $x = D/d \approx \sqrt{e} \approx 1.6487$. In air:
   $$Z_0 = 60 \ln(1.6487) \approx 30.0 \, \Omega$$
3. **The $50\,\Omega$ Compromise:**  
   $50\,\Omega$ was standardized as the optimum geometric compromise between maximum power-handling capability ($30\,\Omega$) and minimum attenuation ($77\,\Omega$), while also achieving convenient dimensions with polyethylene ($\varepsilon_r = 2.25$, $x \approx 3.5 \implies Z_0 \approx 50\,\Omega$) and PTFE ($\varepsilon_r = 2.05$).

### 5.2 Common Coaxial Cable Dielectrics

| Material | $\varepsilon_r$ | Velocity Factor ($\text{VF}$) | Loss Tangent ($\tan\delta$) | Common Applications |
| :--- | :---: | :---: | :---: | :--- |
| **Air / Vacuum** | $1.00$ | $100\%$ | $0.0$ | Rigid airline standards, high-power broadcast |
| **Foamed Polyethylene (FPE)** | $1.4 - 1.6$ | $79\% - 85\%$ | $0.0003$ | Low-loss CATV, LMR-400, wireless base stations |
| **PTFE / Teflon** | $2.05 - 2.10$ | $69\% - 70\%$ | $0.0002$ | RG-142, RG-316, RG-402, aerospace, high temp |
| **Solid Polyethylene (PE)** | $2.25 - 2.30$ | $66\%$ | $0.0004$ | Classic RG-58, RG-59, RG-213 |

### 5.3 Typical Standard Coaxial Cables

- **RG-58A/U:** $Z_0 = 50\,\Omega$, Solid PE ($\varepsilon_r = 2.26$), $d = 0.90\,\text{mm}$, $D = 2.95\,\text{mm}$, $f_c \approx 33\,\text{GHz}$.
- **RG-174/U:** $Z_0 = 50\,\Omega$, Solid PE ($\varepsilon_r = 2.25$), $d = 0.48\,\text{mm}$, $D = 1.52\,\text{mm}$, $f_c \approx 64\,\text{GHz}$.
- **RG-59B/U:** $Z_0 = 75\,\Omega$, Solid PE ($\varepsilon_r = 2.25$), $d = 0.58\,\text{mm}$, $D = 3.71\,\text{mm}$, $f_c \approx 30\,\text{GHz}$.
- **RG-6/U:** $Z_0 = 75\,\Omega$, Foamed PE ($\varepsilon_r \approx 1.55$), $d = 1.02\,\text{mm}$, $D = 4.57\,\text{mm}$, $f_c \approx 27\,\text{GHz}$.
- **Semi-Rigid RG-402 (.141"):** $Z_0 = 50\,\Omega$, Solid PTFE ($\varepsilon_r = 2.05$), $d = 0.91\,\text{mm}$, $D = 2.98\,\text{mm}$, $f_c \approx 34\,\text{GHz}$.
- **Semi-Rigid RG-405 (.086"):** $Z_0 = 50\,\Omega$, Solid PTFE ($\varepsilon_r = 2.05$), $d = 0.51\,\text{mm}$, $D = 1.68\,\text{mm}$, $f_c \approx 62\,\text{GHz}$.

### 5.4 High-Frequency Cutoff and Mode Excitation Prevention
If a coaxial line is driven above $f_{c,\text{TE}_{11}}$, the non-TEM mode propagates alongside the TEM mode. Because different modes have different phase velocities:
- Extreme pulse dispersion and ISI (Inter-Symbol Interference) occur in digital transmissions.
- High insertion loss spikes and impedance mismatches arise at connector junctions.
- *Connector sizing rule:* For microwave test applications up to $18\,\text{GHz}$, use Type-N or SMA ($3.5\,\text{mm}$ / $2.92\,\text{mm}$); up to $40\,\text{GHz}$, use $2.92\,\text{mm}$ (K); up to $50\,\text{GHz}$, use $2.4\,\text{mm}$; and up to $110\,\text{GHz}$, use $1.0\,\text{mm}$ coaxial connectors.

---

## 6. Reference Link

- **everything RF Coax Calculator:**  
  [https://www.everythingrf.com/rf-calculators/coax-calculator](https://www.everythingrf.com/rf-calculators/coax-calculator)
