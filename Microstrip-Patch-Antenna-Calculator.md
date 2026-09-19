# Microstrip Patch Antenna Calculator

## Overview

The **Microstrip Patch Antenna Calculator** determines the critical physical dimensions, effective dielectric properties, and feed point coordinates for a rectangular microstrip patch antenna. Printed directly on a dielectric substrate with a continuous conductive backing ground plane, microstrip patches are low-profile, lightweight, inexpensive to manufacture using standard printed circuit board (PCB) lithography, and easily integrated into conformal arrays, Wi-Fi/Bluetooth modules, GPS receivers, and radar transceivers.

This calculator utilizes the widely accepted **Transmission-Line Model** (developed by Bahl, Bhartia, and Balanis), accounting for fringing electrostatic fields at the non-radiating edges that cause the electrical length of the patch to exceed its physical length.

---

## Formulas and Mathematical Derivations

```
                     +---------------------------------------+
                     |                 W                     |
                     |  +---------------------------------+  |
                     |  |                                 |  |
                     |  |                                 |  |
                     |  |                L                |  |
                   L_g  |                                 |  |
                     |  |  +----+                         |  |
                     |  |  | y0 |                         |  |  Substrate Height h
                     |  +--+----+-------------------------+  |  Dielectric Const ε_r
                     |       | Feed Strip                    |
                     +-------|-------------------------------+
                             W_g
```

### 1. Patch Physical Width ($W$)

The physical width $W$ governs the radiation conductance, efficiency, and input impedance. For efficient radiation:

$$W = \frac{c}{2 f_0} \sqrt{\frac{2}{\varepsilon_r + 1}}$$

Where:
- $c \approx 2.99792458 \times 10^8\text{ m/s}$ (speed of light in vacuum)
- $f_0$: Desired resonant operating frequency ($\text{Hz}$)
- $\varepsilon_r$: Relative permittivity (dielectric constant) of the substrate

---

### 2. Effective Dielectric Constant ($\varepsilon_{eff}$)

Because part of the electric flux lines resides inside the dielectric substrate while part extends into the air above the patch (fringing fields), the electromagnetic wave experiences an effective dielectric constant $\varepsilon_{eff}$ ($1 < \varepsilon_{eff} < \varepsilon_r$). For $W/h > 1$:

$$\varepsilon_{eff} = \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2} \left[ 1 + 12 \left(\frac{h}{W}\right) \right]^{-1/2}$$

Where:
- $h$: Substrate thickness / height ($\text{mm}$ or $\text{m}$)

---

### 3. Fringing Field Length Extension ($\Delta L$)

Due to fringing electric fields extending past the radiating edges, the patch appears electrically longer than its physical dimension on each end by an increment $\Delta L$. Using the standard Hammerstad empirical formula:

$$\Delta L = 0.412\,h\,\frac{(\varepsilon_{eff} + 0.3)\left(\frac{W}{h} + 0.264\right)}{(\varepsilon_{eff} - 0.258)\left(\frac{W}{h} + 0.8\right)}$$

---

### 4. Effective Patch Length ($L_{eff}$) and Physical Length ($L$)

At the fundamental $TM_{10}$ resonant mode, the electrical length is a half-wavelength in the effective dielectric medium:

$$L_{eff} = \frac{c}{2 f_0 \sqrt{\varepsilon_{eff}}}$$

The physical length $L$ of the patch conductor is obtained by subtracting the fringing extensions on both radiating slots:

$$L = L_{eff} - 2\Delta L$$

---

### 5. Inset Feed Distance ($y_0$) for $50\,\Omega$ Matching

The input impedance at the radiating edge ($y = 0$) is high (typically $150\,\Omega - 350\,\Omega$):

$$R_{in}(y=0) \approx 90 \frac{\varepsilon_r^2}{\varepsilon_r - 1} \left(\frac{L}{W}\right)^2 \quad [\Omega]$$

To match directly to a $50\,\Omega$ microstrip line without an external quarter-wave transformer, an inset notch of depth $y_0$ is cut into the patch:

$$R_{in}(y_0) = R_{in}(0) \cos^2\left(\frac{\pi y_0}{L}\right)$$

Solving for the inset notch depth $y_0$ to achieve $R_{in}(y_0) = 50\,\Omega$:

$$y_0 = \frac{L}{\pi} \arccos\left(\sqrt{\frac{50}{R_{in}(0)}}\right)$$

---

### 6. Recommended Ground Plane Dimensions

To prevent excessive back-radiation, preserve the front-to-back ratio, and prevent detuning, the ground plane and substrate dimensions must extend at least $3h$ beyond each edge of the patch:

$$L_g \ge L + 6h$$
$$W_g \ge W + 6h$$

---

## Input Parameters

| Parameter | Symbol | Units | Description | Typical Value Range |
| :--- | :--- | :--- | :--- | :--- |
| **Resonant Frequency** | $f_0$ | Gigahertz ($\text{GHz}$), Megahertz ($\text{MHz}$) | Center operating frequency | $0.5\text{ GHz} - 30\text{ GHz}$ |
| **Dielectric Constant** | $\varepsilon_r$ | Dimensionless | Substrate relative permittivity | $2.1 - 10.2$ (FR-4: 4.4, RO4003C: 3.55, Duroid: 2.2) |
| **Substrate Thickness** | $h$ | Millimeters ($\text{mm}$), Mils | Height of dielectric layer between patch and ground | $0.5\text{ mm} - 3.2\text{ mm}$ ($20\text{ mil} - 125\text{ mil}$) |

---

## Output Parameters

| Parameter | Symbol | Units | Description |
| :--- | :--- | :--- | :--- |
| **Patch Width** | $W$ | Millimeters ($\text{mm}$) | Physical width of the radiating rectangular patch |
| **Patch Length** | $L$ | Millimeters ($\text{mm}$) | Physical resonant length of the patch |
| **Effective Dielectric Constant** | $\varepsilon_{eff}$ | Dimensionless | Effective permittivity experienced by propagating mode |
| **Fringing Extension** | $\Delta L$ | Millimeters ($\text{mm}$) | Electrical length addition at each radiating edge |
| **Effective Length** | $L_{eff}$ | Millimeters ($\text{mm}$) | Ideal half-wavelength in effective medium |
| **Inset Feed Depth** | $y_0$ | Millimeters ($\text{mm}$) | Distance from patch edge to $50\,\Omega$ feed point |
| **Ground Plane Size** | $L_g \times W_g$ | Millimeters ($\text{mm}$) | Minimum recommended dimensions of the PCB ground plane |

---

## Worked Calculation Example

### Scenario:
Design a $2.40\text{ GHz}$ ISM-band rectangular patch antenna on standard FR-4 substrate:
- Resonant frequency: $f_0 = 2.40\text{ GHz}$
- Dielectric constant: $\varepsilon_r = 4.4$
- Substrate height: $h = 1.60\text{ mm}$

### Step-by-Step Calculation:
1. **Free-Space Wavelength:**
   $$\lambda_0 = \frac{299.792}{2.40} \approx 124.91\text{ mm}$$

2. **Patch Width ($W$):**
   $$W = \frac{124.91}{2} \sqrt{\frac{2}{4.4 + 1}} = 62.455 \times \sqrt{\frac{2}{5.4}} = 62.455 \times \sqrt{0.37037} = 62.455 \times 0.60858 \approx 38.01\text{ mm}$$

3. **Effective Dielectric Constant ($\varepsilon_{eff}$):**
   $$\frac{W}{h} = \frac{38.01}{1.60} \approx 23.76 \quad (> 1)$$
   $$\varepsilon_{eff} = \frac{4.4 + 1}{2} + \frac{4.4 - 1}{2} \left[ 1 + 12 \left(\frac{1.60}{38.01}\right) \right]^{-1/2}$$
   $$\varepsilon_{eff} = 2.70 + 1.70 \times [1 + 12(0.04209)]^{-1/2} = 2.70 + 1.70 \times [1.505]^{-1/2} = 2.70 + 1.70 \times 0.8152 \approx 4.086$$

4. **Fringing Length Extension ($\Delta L$):**
   $$\Delta L = 0.412 \times 1.60 \times \frac{(4.086 + 0.3)(23.76 + 0.264)}{(4.086 - 0.258)(23.76 + 0.8)} = 0.6592 \times \frac{4.386 \times 24.024}{3.828 \times 24.56} \approx 0.6592 \times \frac{105.37}{94.02} \approx 0.739\text{ mm}$$

5. **Effective Length ($L_{eff}$):**
   $$L_{eff} = \frac{124.91}{2 \times \sqrt{4.086}} = \frac{124.91}{2 \times 2.0214} \approx 30.897\text{ mm}$$

6. **Actual Physical Patch Length ($L$):**
   $$L = L_{eff} - 2\Delta L = 30.897 - 2(0.739) \approx 29.42\text{ mm}$$

7. **Ground Plane Dimensions ($L_g \times W_g$):**
   $$L_g \ge 29.42 + 6(1.60) = 29.42 + 9.60 = 39.02\text{ mm}$$
   $$W_g \ge 38.01 + 6(1.60) = 38.01 + 9.60 = 47.61\text{ mm}$$

---

## Application Notes & RF Engineering Guidelines

> [!NOTE]
> **Substrate Selection Trade-offs:**
> - **FR-4 ($\varepsilon_r \approx 4.4$, $\tan\delta \approx 0.02$):** Highly cost-effective for consumer prototyping below $3\text{ GHz}$. However, significant dielectric loss tangent ($\tan\delta$) reduces antenna radiation efficiency to $50-65\%$.
> - **Rogers RO4003C ($\varepsilon_r = 3.55$, $\tan\delta = 0.0027$):** Low-loss hydrocarbon ceramic laminate; delivers $> 85\%$ radiation efficiency and tight dimensional stability up to $20\text{ GHz}$.
> - **Rogers RT/duroid 5880 ($\varepsilon_r = 2.2$, $\tan\delta = 0.0009$):** Low dielectric constant broadens bandwidth and maximizes efficiency, ideal for mmWave and radar applications.

> [!TIP]
> **Bandwidth Enhancement Techniques:**
> Conventional rectangular microstrip patches have inherently narrow bandwidth (typically $1\%$ to $3\%$ of center frequency). Bandwidth can be expanded by:
> 1. Increasing substrate thickness $h$ (though $h > 0.05\lambda_0$ risks launching surface waves).
> 2. Lowering substrate permittivity $\varepsilon_r$.
> 3. Introducing U-slots, H-slots, or stacked parasitic resonator patches above the driven element.

> [!WARNING]
> **Surface Wave Suppression:**
> When designing on thick substrates ($h / \lambda_0 > 0.05$) or high-dielectric materials ($\varepsilon_r > 10$), $TM_0$ surface wave modes propagate radially inside the substrate, exciting spurious radiation at PCB edges, raising sidelobes, and lowering antenna efficiency.

---

## Reference

- [everything RF Microstrip Patch Antenna Calculator](https://www.everythingrf.com/rf-calculators/microstrip-patch-antenna-calculator)
