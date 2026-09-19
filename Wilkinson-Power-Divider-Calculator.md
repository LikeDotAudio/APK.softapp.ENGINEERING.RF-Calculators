# Wilkinson Power Divider Calculator

A comprehensive RF engineering guide and calculator reference for designing equal and unequal split Wilkinson power dividers and combiners, including quarter-wave transformer synthesis, isolation resistor calculations, and microstrip physical layout parameters.

---

## 1. Overview & Physical Principles

First published by Ernest J. Wilkinson in 1960, the **Wilkinson Power Divider** is an RF and microwave circuit that achieves:
1. **Matched condition at all ports** ($S_{11} = S_{22} = S_{33} = 0$) when output ports are terminated in $Z_0$.
2. **Lossless power division** when driving matched loads (zero power dissipated internally in the isolation resistor).
3. **High isolation** between the output ports ($S_{23} = S_{32} = 0$ at the center design frequency).

The circuit consists of two quarter-wavelength ($\lambda/4$) transmission lines branching from the common input node, bridged by a single isolation resistor ($R$) connected between the two output ports.

```
                     +--------- [ Z_branch, λ/4 ] --------- Port 2 (Out 1)
                     |                                         |
     Port 1 (In) ----+                                        [R] Isolation Resistor
                     |                                         |
                     +--------- [ Z_branch, λ/4 ] --------- Port 3 (Out 2)
```

Through **even-odd mode analysis**:
- In **even mode** (in-phase equal drive), both output nodes are at the exact same potential, resulting in zero current across resistor $R$ (no power dissipated).
- In **odd mode** (out-of-phase drive, such as reflected signals from mismatched loads), a virtual ground appears at the line junction, and all reflected energy is absorbed in resistor $R$, isolating the two output ports from each other.

---

## 2. Mathematical Formulas & Derivations

### Equal-Split (3 dB) Wilkinson Divider
For a system characteristic impedance $Z_0$ (typically $50\,\Omega$):

#### Branch Line Characteristic Impedance ($Z_{\text{branch}}$):
$$Z_{\text{branch}} = Z_0 \sqrt{2} \approx 1.4142 \times Z_0$$
For $Z_0 = 50\,\Omega$:
$$Z_{\text{branch}} = 50 \times \sqrt{2} \approx \mathbf{70.71\,\Omega}$$

#### Isolation Resistor Value ($R_{\text{iso}}$):
$$R_{\text{iso}} = 2 \times Z_0$$
For $Z_0 = 50\,\Omega$:
$$R_{\text{iso}} = 2 \times 50 = \mathbf{100.0\,\Omega}$$

#### Electrical Length ($\theta$) and Physical Length ($\ell$):
At center frequency $f_0$, the electrical length is a quarter-wave ($\theta = 90^\circ = \pi/2\text{ rad}$):
$$\ell = \frac{\lambda_g}{4} = \frac{c}{4 f_0 \sqrt{\varepsilon_{\text{eff}}}}$$

Where:
- $c = 2.9979 \times 10^8\text{ m/s}$ (speed of light in vacuum)
- $\varepsilon_{\text{eff}}$ = Effective relative permittivity of the microstrip transmission line
- $f_0$ = Center operating frequency ($\text{Hz}$)

---

### Unequal-Split Wilkinson Divider
Let the desired power ratio between Port 3 and Port 2 be:
$$K^2 = \frac{P_3}{P_2} \implies K = \sqrt{\frac{P_3}{P_2}}$$

Total power conservation implies:
$$P_2 = \frac{P_1}{1 + K^2}, \quad P_3 = \frac{K^2 P_1}{1 + K^2}$$

#### Branch Line Characteristic Impedances:
$$Z_{03} = Z_0 \sqrt{\frac{1 + K^2}{K^3}}$$

$$Z_{02} = Z_0 \sqrt{K(1 + K^2)} = K^2 Z_{03}$$

#### Isolation Resistor Value:
$$R_{\text{iso}} = Z_0 \left(K + \frac{1}{K}\right)$$

#### Output Quarter-Wave Matching Transformers:
Because unequal splitting causes the internal output ports to have different impedances ($R_2 = Z_0 K$ and $R_3 = Z_0 / K$), an additional quarter-wave transformer is added at each output port to match back to the system $Z_0$:
$$Z_{t2} = Z_0 \sqrt{K}, \quad Z_{t3} = \frac{Z_0}{\sqrt{K}}$$

---

### S-Parameters at Design Frequency $f_0$
For an ideal equal-split Wilkinson divider:
$$[S] = -\frac{j}{\sqrt{2}} \begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 0 \\ 1 & 0 & 0 \end{bmatrix}$$

- Return Loss at all ports: $S_{11} = S_{22} = S_{33} = 0$ ($RL = \infty\text{ dB}$)
- Through Coupling: $S_{21} = S_{31} = -3.01\text{ dB} \angle -90^\circ$
- Isolation between outputs: $S_{23} = S_{32} = 0$ ($I = \infty\text{ dB}$)

---

## 3. Parameter Specifications

### Input Parameters

| Parameter | Symbol | Unit Options | Typical Values | Description |
| :--- | :--- | :--- | :--- | :--- |
| **System Impedance** | $Z_0$ | $\Omega$ | $50.0, 75.0$ | Reference characteristic impedance |
| **Center Frequency** | $f_0$ | $\text{MHz, GHz}$ | $1.0 \dots 10.0\text{ GHz}$ | Design center frequency |
| **Dielectric Constant** | $\varepsilon_r$ | dimensionless | $3.55$ (Rogers), $4.4$ (FR4) | Relative substrate permittivity |
| **Substrate Height** | $h$ | $\text{mm}$ or $\text{mil}$ | $0.8\text{ mm}$ ($31.5\text{ mil}$) | Dielectric substrate thickness |
| **Power Split Ratio** | $P_3/P_2$ | linear or $\text{dB}$ | $1.0$ ($0\text{ dB}$ for equal) | Power ratio between output branches |

### Output Parameters

| Parameter | Symbol | Unit | Description | Derivation / Formula |
| :--- | :--- | :--- | :--- | :--- |
| **Branch Impedance** | $Z_{\text{branch}}$ | $\Omega$ | Characteristic impedance of quarter-wave arms | $Z_0\sqrt{2} \approx 70.71\,\Omega$ |
| **Branch Physical Length** | $\ell$ | $\text{mm}$ or $\text{mil}$ | Quarter-wavelength line length on PCB | $c / (4 f_0 \sqrt{\varepsilon_{\text{eff}}})$ |
| **Isolation Resistor** | $R_{\text{iso}}$ | $\Omega$ | Value of bridge isolation resistor | $2 \times Z_0 = 100\,\Omega$ |
| **Insertion Loss** | $\text{IL}$ | $\text{dB}$ | Forward transmission loss per branch | $3.01\text{ dB}$ (equal split) |
| **Bandwidth ($-20\text{ dB}$ Iso)** | $BW$ | $\%$ | Fractional bandwidth where isolation $> 20\text{ dB}$ | $\approx 20\%\text{ to }25\%$ (single-section) |

---

## 4. Design Synthesis Reference for Standard Substrates ($Z_0 = 50\,\Omega$, Equal Split)

| Frequency ($f_0$) | Substrate ($\varepsilon_r, h$) | $\varepsilon_{\text{eff}}$ ($70.7\,\Omega$) | Branch Width ($W_{70.7}$) | Branch Length ($\ell$) | $R_{\text{iso}}$ Value |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **$915\text{ MHz}$** | Rogers RO4350B ($\varepsilon_r=3.66, 0.762\text{ mm}$) | $2.75$ | $0.85\text{ mm}$ | $49.4\text{ mm}$ | $100\,\Omega$ ($0603$) |
| **$1575\text{ MHz}$ (GPS)**| Rogers RO4350B ($\varepsilon_r=3.66, 0.762\text{ mm}$) | $2.75$ | $0.85\text{ mm}$ | $28.7\text{ mm}$ | $100\,\Omega$ ($0402$) |
| **$2.45\text{ GHz}$** | Rogers RO4350B ($\varepsilon_r=3.66, 0.762\text{ mm}$) | $2.75$ | $0.85\text{ mm}$ | $18.5\text{ mm}$ | $100\,\Omega$ ($0402$) |
| **$5.80\text{ GHz}$** | Rogers RO4350B ($\varepsilon_r=3.66, 0.508\text{ mm}$) | $2.72$ | $0.57\text{ mm}$ | $7.84\text{ mm}$ | $100\,\Omega$ ($0201$) |
| **$2.45\text{ GHz}$** | FR-4 ($\varepsilon_r=4.4, 1.60\text{ mm}$) | $3.15$ | $1.48\text{ mm}$ | $17.2\text{ mm}$ | $100\,\Omega$ ($0402$) |

---

## 5. Application & Engineering Notes

### Physical Layout & Isolation Resistor Geometry
- The quarter-wave branches must physically diverge to provide clearance for output connectors and traces, but their ends must remain close enough to be bridged by the isolation resistor $R_{\text{iso}}$.
- Circular arc or mitered "horseshoe" bends are commonly used to bring the two output traces into close proximity ($0.5\text{--}1.0\text{ mm}$) right at the quarter-wave reference plane where the SMD chip resistor (0402 or 0201) is soldered.
- Avoid coupling between the two parallel branches. Keep the inter-branch spacing greater than $2\times$ the substrate thickness ($s > 2h$) except directly at the resistor landing pads.

### Power Rating in Combiner Mode
- When used as a **power divider**, the current through $R_{\text{iso}}$ is theoretically zero; a small 0402 resistor rated at $1/16\text{ W}$ ($62.5\text{ mW}$) is sufficient even with $10\text{ W}$ input.
- When used as a **power combiner** for two independent or phase-imbalanced amplifiers:
  - If one amplifier fails (zero output), half of the remaining amplifier's power ($P/2$) is dissipated in $R_{\text{iso}}$!
  - For high-power combining, use a **Gysel power combiner**, which routes the isolation resistor terminals to ground through transmission lines, permitting high-power flanged chassis-mounted termination loads.

### Multi-Section Broadband Wilkinson Dividers
A single-section Wilkinson divider provides a fractional bandwidth of roughly $20\%$. To span octave bands (e.g. $1\text{ to }2\text{ GHz}$ or $2\text{ to }6\text{ GHz}$):
- Use 2, 3, or 4 cascaded quarter-wave transformer sections with stepped impedances.
- Bridge each junction with a progressively scaled isolation resistor (Cohn multi-section synthesis).

---

## 6. Reference

- **everything RF Calculator**: [everythingrf.com/rf-calculators/wilkinson-power-divider-calculator](https://www.everythingrf.com/rf-calculators/wilkinson-power-divider-calculator)
