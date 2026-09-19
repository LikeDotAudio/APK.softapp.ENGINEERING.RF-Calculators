# Differential Microstrip Impedance Calculator

A technical documentation and design reference for calculating the differential and modal impedance of edge-coupled microstrip transmission lines on printed circuit boards (PCBs).

---

## 1. Overview & Description

An **edge-coupled differential microstrip** consists of two parallel conductive traces of identical width $W$ and thickness $T$, separated by an edge-to-edge gap $S$, running over a continuous conductive reference ground plane on an external dielectric substrate layer of height $H$ and relative permittivity $\varepsilon_r$.

Differential routing is widely utilized in high-speed digital and RF signaling (such as USB, PCIe, HDMI, Ethernet, LVDS, and differential RF transceivers) to achieve superior common-mode noise rejection, minimize electromagnetic radiation, and preserve signal integrity. The electrical behavior is characterized by coupled transmission line mode theory:
- **Odd Mode ($Z_{\text{odd}}$):** Driven with equal amplitude and opposite polarity ($+V$ and $-V$). A virtual ground exists along the line of symmetry.
- **Even Mode ($Z_{\text{even}}$):** Driven with equal amplitude and identical polarity ($+V$ and $+V$). An open-circuit (magnetic wall) exists along the line of symmetry.
- **Differential Impedance ($Z_{\text{diff}}$):** The impedance observed across the two balanced signal lines:
  $$Z_{\text{diff}} = 2 \times Z_{\text{odd}}$$
- **Common-Mode Impedance ($Z_{\text{comm}}$):** The impedance observed when both lines are driven in parallel against the reference ground:
  $$Z_{\text{comm}} = \frac{1}{2} Z_{\text{even}}$$

```
               Trace 1               Trace 2
               <--W-->     <-S->     <--W-->
              +-------+             +-------+  ^
              | Copper|             | Copper|  | T
  Air (er=1)  +-------+             +-------+  v
======================================================
  Dielectric Substrate (er)                    ^
                                               | H
======================================================
  Continuous Reference Ground Plane            v
```

---

## 2. Theoretical Formulas & Equations

### 2.1 Single-Ended Baseline Impedance ($Z_0$)
The IPC-2141 standard provides the empirical closed-form formula for an isolated single-ended surface microstrip trace:

$$Z_0 = \frac{87}{\sqrt{\varepsilon_r + 1.41}} \ln\left( \frac{5.98 \, H}{0.8 \, W + T} \right) \quad [\Omega]$$

*Note: For highest precision across wide $W/H$ ranges, the Hammerstad-Jensen single-line formulation may also be evaluated as the reference baseline.*

### 2.2 Differential Coupling Correction (IPC-2141 Model)
The electromagnetic coupling between adjacent parallel microstrips reduces the odd-mode impedance due to mutual capacitance and mutual inductance. The IPC-2141 empirical expression relates differential impedance directly to the single-ended line impedance:

$$Z_{\text{diff}} \approx 2 \times Z_0 \left( 1 - 0.48 \, \exp\left( -0.96 \, \frac{S}{H} \right) \right) \quad [\Omega]$$

### 2.3 Odd-Mode and Even-Mode Impedances
From standard coupled-line relations:

$$Z_{\text{odd}} = \frac{Z_{\text{diff}}}{2} \approx Z_0 \left( 1 - 0.48 \, \exp\left( -0.96 \, \frac{S}{H} \right) \right) \quad [\Omega]$$

$$Z_{\text{even}} \approx Z_0 \left( 1 + 0.48 \, \exp\left( -0.96 \, \frac{S}{H} \right) \right) \quad [\Omega]$$

$$Z_{\text{comm}} = \frac{Z_{\text{even}}}{2} \approx \frac{Z_0}{2} \left( 1 + 0.48 \, \exp\left( -0.96 \, \frac{S}{H} \right) \right) \quad [\Omega]$$

### 2.4 Electromagnetic Coupling Coefficient ($k$)
The voltage coupling coefficient $k$ between the two transmission lines is defined as:

$$k = \frac{Z_{\text{even}} - Z_{\text{odd}}}{Z_{\text{even}} + Z_{\text{odd}}} \approx 0.48 \, \exp\left( -0.96 \, \frac{S}{H} \right)$$

### 2.5 Effective Permittivity and Propagation Delay
Because microstrip fields fringe into both the dielectric substrate and ambient air, the effective dielectric constant is inhomogeneous:

$$\varepsilon_{\text{eff}} \approx \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2} \left( 1 + \frac{12 \, H}{W} \right)^{-1/2}$$

The propagation velocity $v_p$ and propagation delay $t_{pd}$ are:

$$v_p = \frac{c}{\sqrt{\varepsilon_{\text{eff}}}} \quad [\text{m/s}]$$

$$t_{pd} = \frac{1}{v_p} = \frac{\sqrt{\varepsilon_{\text{eff}}}}{c} \approx 3.3356 \times 10^{-9} \sqrt{\varepsilon_{\text{eff}}} \quad [\text{s/m}] \approx 84.72 \sqrt{\varepsilon_{\text{eff}}} \quad [\text{ps/in}]$$

---

## 3. Input Parameters

| Parameter | Symbol | Standard Units | Alternative Units | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Trace Width** | $W$ | $\text{mm}$ | $\text{mils}$ | Conductor trace width |
| **Trace Spacing** | $S$ | $\text{mm}$ | $\text{mils}$ | Edge-to-edge separation between differential traces |
| **Substrate Height** | $H$ | $\text{mm}$ | $\text{mils}$ | Dielectric thickness between trace bottom and ground plane |
| **Trace Thickness** | $T$ | $\text{mm}$ | $\text{mils}$ / $\text{oz Cu}$ | Conductor copper thickness ($1\,\text{oz} \approx 1.37\,\text{mils} \approx 35\,\mu\text{m}$) |
| **Dielectric Constant** | $\varepsilon_r$ | Dimensionless | Dimensionless | Substrate relative permittivity (e.g., $4.2$ for standard FR-4) |

---

## 4. Output Parameters

| Parameter | Symbol | Units | Typical Target Range | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Differential Impedance** | $Z_{\text{diff}}$ | $\Omega$ | $85 - 120 \, \Omega$ | Total balanced line impedance |
| **Odd-Mode Impedance** | $Z_{\text{odd}}$ | $\Omega$ | $42.5 - 60 \, \Omega$ | Impedance of each line in differential drive ($Z_{\text{diff}}/2$) |
| **Even-Mode Impedance** | $Z_{\text{even}}$ | $\Omega$ | $50 - 75 \, \Omega$ | Impedance of each line in common-mode drive |
| **Common-Mode Impedance**| $Z_{\text{comm}}$ | $\Omega$ | $25 - 37.5 \, \Omega$ | Total parallel line impedance ($Z_{\text{even}}/2$) |
| **Coupling Coefficient** | $k$ | Dimensionless / $\%$ | $0.05 - 0.30$ | Ratio of coupled mutual energy |
| **Single-Ended Line $Z_0$**| $Z_0$ | $\Omega$ | $45 - 65 \, \Omega$ | Uncoupled characteristic impedance of single trace |
| **Effective Permittivity**| $\varepsilon_{\text{eff}}$ | Dimensionless | $2.5 - 3.5$ | Combined substrate and air dielectric constant |
| **Propagation Delay** | $t_{pd}$ | $\text{ps/in}$ or $\text{ps/mm}$ | $140 - 180 \, \text{ps/in}$ | Signal transit time per unit length |

---

## 5. Application & Engineering Notes

### 5.1 Common High-Speed Protocol Standards
Differential microstrip pairs are tailored to target specific nominal differential impedances:
- **USB 2.0 / USB 3.x:** $90 \, \Omega \pm 10\%$
- **PCIe (Gen 1 through Gen 5):** $85 \, \Omega \pm 10\%$ (modern PCIe specifies $85 \, \Omega$, historically $100 \, \Omega$)
- **Ethernet (100Base-TX, 1000Base-T, 10GBase-T):** $100 \, \Omega \pm 10\%$
- **HDMI / DisplayPort:** $100 \, \Omega \pm 10\%$
- **LVDS (Low-Voltage Differential Signaling):** $100 \, \Omega \pm 10\%$
- **DDR4 / DDR5 Differential Clocks / Strobes:** $80 - 100 \, \Omega$

### 5.2 Tight vs. Loose Coupling Strategies
- **Tight Coupling ($S < 2H$):** Traces are brought close together. Strong mutual coupling improves common-mode rejection against external aggressors and minimizes loop area. However, it requires narrower traces ($W$) to maintain target $Z_{\text{diff}}$, resulting in higher conductor losses.
- **Loose Coupling ($S \ge 2H$):** $Z_{\text{diff}} \approx 2 Z_0$. Routing flexibility is increased, and intra-pair spacing variations around vias or components create fewer impedance discontinuities. However, common-mode noise cancellation relies more heavily on strict symmetrical routing.

### 5.3 Modal Dispersion and Far-End Crosstalk (FEXT)
In microstrip lines, the odd mode and even mode experience different effective dielectric constants ($\varepsilon_{\text{eff,odd}} < \varepsilon_{\text{eff,even}}$) because odd-mode field lines concentrate more heavily in the air above the substrate, while even-mode fields push into the dielectric. This velocity mismatch leads to:
1. Modal dispersion (phase jitter over long runs).
2. Far-end crosstalk (FEXT) in unshielded adjacent differential pairs.
*Mitigation:* Use stripline routing for critical high-speed pairs or apply a thick soldermask/overlay dielectric to equalize odd and even mode propagation speeds.

### 5.4 Solder Mask & Surface Roughness Effects
- **Solder Mask:** Standard liquid photo-imageable (LPI) solder mask ($\varepsilon_r \approx 3.3 - 4.0$, thickness $10 - 25\,\mu\text{m}$) lowers the differential impedance by typically $2 - 4\,\Omega$ compared to uncoated bare copper.
- **Copper Surface Roughness:** At frequencies above $1\,\text{GHz}$, surface tooth profiles (such as standard electrodeposited copper) increase effective line inductance and slow down phase velocity, slightly decreasing impedance and increasing insertion loss.

### 5.5 Validity Range of IPC-2141 Equations
The closed-form empirical formulas are best suited for preliminary design sizing within the following envelope:
$$0.1 < \frac{W}{H} < 3.0, \quad 0.2 < \frac{S}{H} < 3.0, \quad 1.0 < \varepsilon_r < 15.0$$
For final manufacturing sign-off and tightly toleranced controlled-impedance boards, verification using a 2D boundary element (BEM) or finite element method (FEM) field solver is strongly recommended.

---

## 6. Reference Link

- **everything RF Differential Microstrip Impedance Calculator:**  
  [https://www.everythingrf.com/rf-calculators/differential-microstrip-impedance-calculator](https://www.everythingrf.com/rf-calculators/differential-microstrip-impedance-calculator)
