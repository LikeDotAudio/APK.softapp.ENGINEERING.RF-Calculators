# Transmission Line Mitred Bend Calculator

A technical design specification and microwave engineering reference for calculating the optimum chamfer (mitre) geometry of 90-degree microstrip line bends to minimize return loss and reflection.

---

## 1. Overview & Description

In planar RF, microwave, and high-speed PCB layouts, transmission lines frequently require 90-degree directional turns. An abrupt, uncompensated right-angle bend introduces a severe physical discontinuity:
1. **Excess Metal Area:** The outer corner creates an enlarged conductor area over the ground plane, introducing a parasitic **excess shunt capacitance** ($C_b$).
2. **Current Crowding:** RF currents concentrate along the inner 90° corner, introducing a parasitic **series inductance** ($L_b$).

This local capacitive loading drops the line impedance at the corner well below the nominal $Z_0$, producing substantial signal reflection ($S_{11}$) and degradation of high-frequency transmission ($S_{21}$).

To eliminate this parasitic capacitance, the sharp outer corner is cut away (chamfered or **mitred**). The **Douville & James empirical model (1978)** determines the optimum mitre ratio $M$, removing precisely enough metallization so that the effective characteristic impedance across the corner remains equal to $Z_0$, minimizing reflections across multi-octave bandwidths.

```
                  UNCOMPENSATED BEND                       OPTIMALLY MITRED BEND
                   (Parasitic C)                             (Compensated)

               +-------+                                   +-------+
               |       |                                   |       \ <--- Mitre Cut
               |       |                                   |        \     (Length D)
               |       +--------------+                    |         +--------------+
               |                      |                    |                        |
               |  W      90 deg       |                    |  W        90 deg       |
               |                      |                    |                        |
               +----------------------+                    +------------------------+
                       W                                               W
```

---

## 2. Theoretical Formulas & Equations

### 2.1 Corner Geometry and Mitre Ratio Definition
Let:
- $W$ = Trace width of the microstrip line
- $h$ = Thickness (height) of the dielectric substrate
- $D_{\text{diag}}$ = Diagonal across the unmitred outer corner to inner corner:
  $$D_{\text{diag}} = W \sqrt{2}$$

The mitre ratio $M$ is defined as the fraction of the corner cut away:

$$M = \frac{D}{W}$$

where $D$ represents the cut distance (or percentage of trace width removed). In percentage terms:

$$M\% = \frac{D}{W} \times 100\%$$

```
                         Outer Apex
                            /|
                           / |
                          /  |
                   Cut   /   |  Cut depth D
                  line  /    |  along corner normal
                       /  _  |
                      /     \|
             Inner ---+------+
             Corner      W
```

### 2.2 Douville and James Optimum Mitre Formula
Douville and James (1978) determined empirically that the optimum mitre percentage for minimum VSWR is virtually independent of substrate dielectric constant $\varepsilon_r$ and depends strictly on the normalized trace width-to-height ratio $W/h$:

$$M\% = \left[ 0.52 + 0.65 \, \exp\left( -1.35 \, \frac{W}{h} \right) \right] \times 100\%$$

In fractional form:

$$M = \frac{D}{W} = 0.52 + 0.65 \, \exp\left( -1.35 \, \frac{W}{h} \right)$$

This empirical equation is validated over the range:
$$0.25 \le \frac{W}{h} \le 2.75 \quad \text{and} \quad 2.0 \le \varepsilon_r \le 25.0$$

---

### 2.3 Physical Mitre Dimensions
From the calculated mitre ratio $M$:

1. **Cut Distance / Depth ($D$):**
   $$D = M \times W = \left( \frac{M\%}{100\%} \right) \times W$$

2. **Setback Distance along Outer Arms ($a$ or $x$):**
   The distance measured back along each outer trace edge from the original sharp corner vertex:
   $$a = W \sqrt{2 \, M} = W \sqrt{2 \left(\frac{M\%}{100\%}\right)}$$
   *(For a standard $45^\circ$ cut where $M$ is defined as diagonal cut fraction, $a = D_{\text{cut}} = D \sqrt{2}$.)*

3. **Chamfer Face Width ($b$):**
   The length of the cut edge connecting the two outer trace edges:
   $$b = a \sqrt{2} = 2 \, W \sqrt{M}$$

4. **Remaining Corner Conductor Width ($W_m$):**
   The effective line width through the diagonal of the mitred corner:
   $$W_m = W \sqrt{2} - D = W \left( \sqrt{2} - M \right)$$

---

### 2.4 Equivalent Circuit Model (Discontinuity Parasitics)
An unmitred microstrip bend is modeled as a symmetrical $\pi$ or T equivalent circuit:
- **Parasitic Shunt Capacitance ($C_b$):**
  $$C_b = W \left[ \frac{(3.93\,\varepsilon_r + 0.62)\,(W/h) + (7.6\,\varepsilon_r + 3.80)}{100} \right] \quad [\text{pF/m}]$$
- **Parasitic Series Inductance ($L_b$):**
  $$L_b = 100 \, h \left[ 4 \sqrt{\frac{W}{h}} - 4.21 \right] \quad [\text{nH/m}]$$

At optimum mitre $M$, the excess capacitance $\Delta C$ is driven to approximately zero ($\Delta C \approx 0$), preserving continuous characteristic impedance throughout the transition.

### 2.5 Maximum Operating Frequency Limit
To ensure single-mode propagation and avoid transverse resonance in the corner region, the operating frequency should satisfy:

$$f_{\max} \le \frac{c}{4 \, h \sqrt{\varepsilon_r - 1}} \quad \text{and} \quad f \le \frac{0.1 \, c}{W \sqrt{\varepsilon_{\text{eff}}}}$$

---

## 3. Input Parameters

| Parameter | Symbol | Standard Units | Alternative Units | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Trace Width** | $W$ | $\text{mm}$ | $\text{mils}$ | Conductor trace width |
| **Substrate Height** | $h$ | $\text{mm}$ | $\text{mils}$ | Dielectric substrate thickness |
| **Dielectric Constant** | $\varepsilon_r$ | Dimensionless | — | Relative permittivity of dielectric (optional, for cutoff check) |

---

## 4. Output Parameters

| Parameter | Symbol | Standard Units | Alternative Units | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Optimum Mitre Percentage** | $M\%$ | $\%$ | — | Calculated optimal chamfer percentage (typically $55\% - 75\%$) |
| **Mitre Ratio** | $M$ | Dimensionless | — | Ratio of cut dimension to trace width ($D/W$) |
| **Mitre Cut Depth** | $D$ | $\text{mm}$ | $\text{mils}$ | Amount of metallization cut along corner axis |
| **Edge Setback Distance** | $a$ | $\text{mm}$ | $\text{mils}$ | Distance from original vertex along outer trace edges |
| **Chamfer Face Length** | $b$ | $\text{mm}$ | $\text{mils}$ | Diagonal length of the mitred cut edge |
| **Remaining Corner Width**| $W_m$ | $\text{mm}$ | $\text{mils}$ | Remaining conductive neck width across corner |
| **Estimated Return Loss** | $S_{11}$ | $\text{dB}$ | — | Typical mitred bend performance ($> 25 - 30\,\text{dB}$ at $f_0$) |

---

## 5. Application & Engineering Notes

### 5.1 Typical Mitre Percentages for Common Lines
Evaluating the Douville & James formula across typical aspect ratios:
- **$50\,\Omega$ Line on FR-4 ($W/h \approx 1.90$):**
  $$M\% = 0.52 + 0.65 \, e^{-1.35(1.90)} \approx 0.52 + 0.050 \approx 57.0\%$$
- **$50\,\Omega$ Line on Rogers RO4350B ($W/h \approx 2.15$):**
  $$M\% = 0.52 + 0.65 \, e^{-1.35(2.15)} \approx 0.52 + 0.035 \approx 55.5\%$$
- **High-Impedance Line ($W/h \approx 0.5$):**
  $$M\% = 0.52 + 0.65 \, e^{-1.35(0.5)} \approx 0.52 + 0.331 \approx 85.1\%$$
- **Rule of Thumb:** For standard $50\,\Omega$ PCB microstrips, an optimal mitre removes between **$55\%$ and $65\%$** of the corner diagonal.

### 5.2 Mitred Bends vs. Curved (Radial) Bends
- **Mitred Bends:** Occupy minimal PCB layout area, fit easily into rectangular grid routing systems, and provide excellent return loss up to Ku-band ($18\,\text{GHz}$).
- **Curved (Radial) Bends:** Recommended for millimeter-wave frequencies ($> 30\,\text{GHz}$) or high-power RF transmitters. A curved bend with center-line bend radius $R \ge 3W$ exhibits virtually no discontinuity capacitance and lower electric field crowding. However, radial bends consume significantly more board real estate.

### 5.3 High-Speed Digital Differential Routing Considerations
For high-speed differential pairs (e.g., PCIe, USB, SerDes):
- **Avoid 90-degree single-step turns.** Use two $45^\circ$ bends spaced apart or tightly coupled mitred corners.
- **Intra-Pair Skew Compensation:** The inner trace of a turn travels a shorter physical distance than the outer trace. Every $90^\circ$ turn introduces an intra-pair skew of $\Delta \ell \approx W + S$. Add a small phase-compensation jog (trombone or serpentine loop) immediately adjacent to the bend to preserve differential balance.

### 5.4 PCB Fabrication & Wet Etching Realities
In production, chemical etching rounds sharp interior and exterior corners:
- Add slight over-etch allowances on CAD Gerber files if manufacturing tight millimeter-wave mitres.
- Ensure the remaining neck width $W_m$ complies with the PCB manufacturer's minimum trace width DRC rule.

---

## 6. Reference Link

- **everything RF Microstrip Mitred Bend Calculator:**  
  [https://www.everythingrf.com/rf-calculators/microstrip-mitred-bend-calculator](https://www.everythingrf.com/rf-calculators/microstrip-mitred-bend-calculator)
