# Embedded Microstrip Impedance Calculator

A technical documentation and design reference for calculating the characteristic impedance and transmission properties of embedded (buried/coated) microstrip lines on printed circuit boards (PCBs).

---

## 1. Overview & Description

An **embedded microstrip** (also referred to as a buried microstrip or coated microstrip) is a planar transmission line configuration where the conductor trace is deposited on a dielectric core substrate over a ground reference plane and subsequently covered by an overlying dielectric layer (such as a laminate prepreg, thick resin coating, or protective solder mask layer).

Unlike a standard surface microstrip—where the top side of the trace is exposed directly to air ($\varepsilon_r = 1.0$)—the embedded trace has a substantial portion of its fringing electric fields contained within the upper dielectric material. Consequently:
- The effective relative permittivity ($\varepsilon_{\text{eff}}$) is higher than that of an equivalent surface microstrip.
- The characteristic impedance ($Z_0$) is lower for identical trace dimensions ($W, H, T$).
- Radiative emissions (EMI) and sensitivity to external electromagnetic interference are notably decreased.

```
  Air (er = 1.0)
======================================================
  Upper Dielectric Superstrate / Cover (er or er2)   ^
              <--W-->                                | H1
              +-------+  ^                           |
              | Copper|  | T                         v
  Dielectric  +-------+  v   -------------------------
  Substrate                                          ^
  Core (er)                                          | H
======================================================
  Continuous Reference Ground Plane                  v
```

---

## 2. Theoretical Formulas & Equations

### 2.1 Empirical Impedance Formula (IPC-2141 / IPC-2251 Formulation)
The standard empirical closed-form model widely implemented for embedded microstrips calculates characteristic impedance $Z_0$ by applying a dielectric embedding factor:

$$Z_0 = \frac{56}{\sqrt{\varepsilon_r \left[ 1 - \exp\left( -1.55 \, \frac{H_1}{H} \right) \right]}} \, \ln\left( \frac{5.98 \, H}{0.8 \, W + T} \right) \quad [\Omega]$$

Alternatively, when formulated in terms of the single-ended surface microstrip impedance $Z_{0,\text{surface}}$:

$$Z_{0,\text{surface}} = \frac{87}{\sqrt{\varepsilon_r + 1.41}} \, \ln\left( \frac{5.98 \, H}{0.8 \, W + T} \right) \quad [\Omega]$$

$$Z_0 \approx Z_{0,\text{surface}} \times \sqrt{\frac{\varepsilon_r + 1.41}{\varepsilon_r \left[ 1 - \exp\left( -1.55 \, \frac{H_1}{H} \right) \right] + \varepsilon_{\text{air}}}} \quad [\Omega]$$

Where:
- $W$ = Trace width
- $T$ = Trace thickness (copper weight)
- $H$ = Height of dielectric between trace and reference ground plane
- $H_1$ = Thickness of dielectric overlay / superstrate layer above the trace
- $\varepsilon_r$ = Relative permittivity of the substrate material

### 2.2 Asymptotic Limiting Behavior
- **As $H_1 \to 0$ (Zero embedment):**  
  The exponential term $\exp(-1.55 H_1 / H) \to 1$, transitioning smoothly toward the conventional surface microstrip regime with air interface.
- **As $H_1 \to \infty$ (Deep embedment):**  
  The exponential term $\exp(-1.55 H_1 / H) \to 0$, yielding $\sqrt{\varepsilon_r}$ in the denominator, mirroring homogeneous stripline behavior without top ground shielding.

### 2.3 Effective Dielectric Permittivity ($\varepsilon_{\text{eff}}$)
For a two-layer composite dielectric (core permittivity $\varepsilon_{r1}$, overlay permittivity $\varepsilon_{r2}$):

$$\varepsilon_{\text{eff}} \approx \varepsilon_{\text{eff,bare}} + \eta \left( \frac{\varepsilon_{r1} + \varepsilon_{r2}}{2} - \frac{\varepsilon_{r1} + 1}{2} \right)$$

where $\eta$ is the filling/coating factor:

$$\eta = 1 - \exp\left( -1.55 \, \frac{H_1}{H} \right)$$

and $\varepsilon_{\text{eff,bare}}$ is the effective permittivity of the bare microstrip:

$$\varepsilon_{\text{eff,bare}} = \frac{\varepsilon_{r1} + 1}{2} + \frac{\varepsilon_{r1} - 1}{2} \left( 1 + \frac{10 \, H}{W} \right)^{-1/2}$$

### 2.4 Transmission Line Propagation Parameters
- **Phase Velocity ($v_p$):**
  $$v_p = \frac{c}{\sqrt{\varepsilon_{\text{eff}}}} \quad [\text{m/s}]$$

- **Propagation Delay ($t_{pd}$):**
  $$t_{pd} = \frac{1}{v_p} = \frac{\sqrt{\varepsilon_{\text{eff}}}}{c} \approx 3.3356 \times 10^{-9} \sqrt{\varepsilon_{\text{eff}}} \quad [\text{s/m}] \approx 84.72 \sqrt{\varepsilon_{\text{eff}}} \quad [\text{ps/in}]$$

- **Distributed Capacitance per Unit Length ($C_0$):**
  $$C_0 = \frac{\sqrt{\varepsilon_{\text{eff}}}}{c \, Z_0} = \frac{t_{pd}}{Z_0} \quad [\text{F/m}]$$

- **Distributed Inductance per Unit Length ($L_0$):**
  $$L_0 = Z_0^2 \, C_0 = Z_0 \, t_{pd} \quad [\text{H/m}]$$

---

## 3. Input Parameters

| Parameter | Symbol | Standard Units | Alternative Units | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Trace Width** | $W$ | $\text{mm}$ | $\text{mils}$ | Conductor trace width |
| **Trace Thickness** | $T$ | $\text{mm}$ | $\text{mils}$ / $\text{oz Cu}$ | Conductor copper thickness ($1\,\text{oz} \approx 1.37\,\text{mils} \approx 35\,\mu\text{m}$) |
| **Dielectric Height** | $H$ | $\text{mm}$ | $\text{mils}$ | Substrate core thickness between conductor and ground plane |
| **Embedment Depth** | $H_1$ | $\text{mm}$ | $\text{mils}$ | Thickness of dielectric material above conductor top edge |
| **Dielectric Constant** | $\varepsilon_r$ | Dimensionless | Dimensionless | Relative permittivity of dielectric substrate (e.g., $4.2$ for FR-4) |
| **Overlay Permittivity** | $\varepsilon_{r2}$ | Dimensionless | Dimensionless | Optional: Relative permittivity of cover layer (defaults to $\varepsilon_r$) |

---

## 4. Output Parameters

| Parameter | Symbol | Units | Typical Range | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Characteristic Impedance** | $Z_0$ | $\Omega$ | $40 - 75 \, \Omega$ | Calculated impedance of the embedded transmission line |
| **Effective Permittivity** | $\varepsilon_{\text{eff}}$ | Dimensionless | $2.8 - 4.5$ | Net dielectric constant factoring both core and overlay |
| **Propagation Delay** | $t_{pd}$ | $\text{ps/in}$ or $\text{ps/mm}$ | $150 - 190 \, \text{ps/in}$ | Transit time per unit length (higher than surface lines) |
| **Phase Velocity** | $v_p$ | $\text{m/s}$ or $\%$ of $c$ | $1.5 \times 10^8 - 1.8 \times 10^8 \, \text{m/s}$ | Wave speed along the embedded guide |
| **Capacitance per Length** | $C_0$ | $\text{pF/m}$ or $\text{pF/in}$ | $60 - 120 \, \text{pF/m}$ | Distributed line capacitance |
| **Inductance per Length** | $L_0$ | $\text{nH/m}$ or $\text{nH/in}$ | $200 - 450 \, \text{nH/m}$ | Distributed line inductance |

---

## 5. Application & Engineering Notes

### 5.1 Solder Mask Deposition Impact
On external PCB layers, even if a designer treats lines as simple surface microstrips, the application of liquid photo-imageable (LPI) solder mask effectively converts the line into an embedded microstrip:
- **Typical Mask Parameters:** Thickness over trace is $0.5 - 1.0\,\text{mil}$ ($12 - 25\,\mu\text{m}$), with dielectric constant $\varepsilon_r \approx 3.3 - 4.0$.
- **Impedance Drop:** Solder mask deposition typically drops $Z_0$ by **$2$ to $4 \, \Omega$** compared to calculated bare copper values.
- **Design Rule:** For controlled impedance lines on external layers targeting $50\,\Omega$, calculate initial bare copper width for $\sim 52 - 53\,\Omega$ so that post-mask impedance settles at $50\,\Omega \pm 10\%$.

### 5.2 Inner Layer Routing without Top Shield (Asymmetric Core Layer)
In multi-layer HDI (High Density Interconnect) stackups, high-speed signals are frequently routed on Layer 2 over a Layer 3 ground plane, with Layer 1 being prepreg and pad metallization. If Layer 1 above the trace contains no ground pour, the structure behaves strictly as an embedded microstrip with $H_1$ equal to the Layer 1-to-Layer 2 prepreg thickness.

### 5.3 Electromagnetic Radiation & Crosstalk Suppression
Embedded microstrips provide significant signal integrity advantages over surface microstrips:
1. **Lower Radiative Loss:** The upper dielectric layer draws fringing lines downward, minimizing fringing fields that extend into free space.
2. **Improved Immunity:** Reduces vulnerability to adjacent capacitive noise pickup and ESD events.
3. **Reduced Environmental Degradation:** Protects copper traces from oxidation, dust accumulation, and humidity changes that alter surface capacitance over time.

### 5.4 High-Frequency Dispersion & Dielectric Loss
Because more energy travels within the lossy dielectric resin rather than air, the dielectric attenuation ($\alpha_d$) is somewhat higher in embedded microstrips:

$$\alpha_d \approx \frac{\pi \, f}{c} \frac{\varepsilon_r (\varepsilon_{\text{eff}} - 1)}{\sqrt{\varepsilon_{\text{eff}}} (\varepsilon_r - 1)} \tan\delta \quad [\text{Np/m}]$$

For multi-gigahertz digital signals (e.g. $> 10\,\text{Gbps}$ PAM4 or PCIe 5.0), low-loss high-speed laminates (e.g., Rogers, Megtron 6, Isola Tachyon) with $\tan\delta < 0.004$ should be selected.

### 5.5 Limitations of Empirical Model
The closed-form equation provides accuracy within $\pm 5\%$ for:
$$0.1 \le \frac{W}{H} \le 3.0, \quad 0.1 \le \frac{H_1}{H} \le 2.0, \quad 1.0 < \varepsilon_r \le 15.0$$
For complex multi-dielectric stackups or fine-pitch traces ($W < 75\,\mu\text{m}$), 2D electromagnetic field solvers (e.g. Polar Si9000, Ansys Q2D) are recommended for fabrication data sign-off.

---

## 6. Reference Link

- **everything RF Embedded Microstrip Impedance Calculator:**  
  [https://www.everythingrf.com/rf-calculators/embedded-microstrip-impedance-calculator](https://www.everythingrf.com/rf-calculators/embedded-microstrip-impedance-calculator)
