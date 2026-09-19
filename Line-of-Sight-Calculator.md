# Line-of-Sight (LOS) Calculator

## Overview

The **Line-of-Sight (LOS) Calculator** determines the maximum theoretical geometric and radio propagation line-of-sight distance between two elevated antennas over the curved surface of the Earth. In point-to-point microwave backhaul, VHF/UHF land mobile radio, broadcast transmission, and cellular network planning, establishing an unobstructed optical and radio line-of-sight is the first mandatory criterion before evaluating link budgets and fade margins.

Due to the vertical gradient of temperature, pressure, and humidity in the troposphere, radio waves bend downward slightly as they propagate. This atmospheric refraction extends the **radio horizon** beyond the geometric **optical horizon**, an effect modeled using the effective Earth radius factor ($k$-factor).

---

## Formulas and Mathematical Derivations

```
        Antenna 1 (h_1)                                             Antenna 2 (h_2)
             |                                                             |
             |                                                             |
             | \                                                         / |
             |   \                     Radio Path                      /   |
             |     \ . - - - - - - - - - - - - - - - - - - - - - - . /     |
             |   /                     Earth Bulge                     \   |
  ~~~~~~~~~~~|~/~~~~~~~~~~~~~~~~~~~~~~~~~~\_~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\~|~~~~~~~~~~~
             +                         (Horizon)                           +
             |<----------- d_1 ----------->|<------------- d_2 ----------->|
             |<-------------------------- D_LOS -------------------------->|
```

### 1. Distance to the Horizon for a Single Elevated Antenna

By the Pythagorean theorem applied to a sphere of radius $R_{eff} = k R_e$ (where $h \ll R_e$):

$$(R_{eff} + h)^2 = R_{eff}^2 + d^2 \implies R_{eff}^2 + 2 R_{eff} h + h^2 = R_{eff}^2 + d^2$$

Neglecting the second-order term $h^2$:

$$d = \sqrt{2 k R_e h}$$

Where:
- $R_e \approx 6371\text{ km}$ (mean spherical radius of the Earth)
- $k$: Atmospheric refraction factor ($k = 1.0$ for optical; $k = 4/3 \approx 1.333$ for standard radio atmosphere)
- $h$: Antenna elevation above mean sea level or ground plane (m or ft)
- $d$: Distance from antenna base to tangent point at the horizon

---

### 2. Standard Practical Formulations

#### Metric System ($h$ in meters, $d$ in kilometers):
- **Optical Line-of-Sight ($k = 1.0$):**
  $$d_{\text{optical}}\,(\text{km}) = \sqrt{2 \times 6371 \times 10^{-3} \times h} \approx 3.57 \sqrt{h\text{ [m]}}$$
  $$D_{\text{optical}}\,(\text{km}) = 3.57 \left(\sqrt{h_1\text{ [m]}} + \sqrt{h_2\text{ [m]}}\right)$$

- **Radio Line-of-Sight ($k = 4/3$ Standard Atmosphere):**
  $$d_{\text{radio}}\,(\text{km}) = \sqrt{2 \times \left(\frac{4}{3} \times 6371\right) \times 10^{-3} \times h} \approx 4.12 \sqrt{h\text{ [m]}}$$
  $$D_{\text{radio}}\,(\text{km}) = 4.12 \left(\sqrt{h_1\text{ [m]}} + \sqrt{h_2\text{ [m]}}\right)$$

#### Imperial System ($h$ in feet, $d$ in statute miles):
- **Optical Line-of-Sight ($k = 1.0$):**
  $$d_{\text{optical}}\,(\text{mi}) \approx 1.23 \sqrt{h\text{ [ft]}}$$
  $$D_{\text{optical}}\,(\text{mi}) = 1.23 \left(\sqrt{h_1\text{ [ft]}} + \sqrt{h_2\text{ [ft]}}\right)$$

- **Radio Line-of-Sight ($k = 4/3$ Standard Atmosphere):**
  $$d_{\text{radio}}\,(\text{mi}) \approx 1.41 \sqrt{h\text{ [ft]}}$$
  $$D_{\text{radio}}\,(\text{mi}) = 1.41 \left(\sqrt{h_1\text{ [ft]}} + \sqrt{h_2\text{ [ft]}}\right)$$

---

### 3. Earth Bulge and Midpoint Obstruction

Between two sites separated by distance $D = d_1 + d_2$, the curvature of the Earth bulges upward by height $h_{bulge}$:

$$h_{bulge} = \frac{d_1 \times d_2}{2 k R_e}$$

In practical units:
- **Metric ($d_1, d_2$ in km, $h_{bulge}$ in meters, $k = 4/3$):**
  $$h_{bulge}\text{ [m]} \approx \frac{d_1 \times d_2}{17}$$
- **Imperial ($d_1, d_2$ in miles, $h_{bulge}$ in feet, $k = 4/3$):**
  $$h_{bulge}\text{ [ft]} \approx \frac{2}{3} (d_1 \times d_2)$$

---

### 4. First Fresnel Zone Clearance Requirement

Optical clearance alone does not guarantee full signal transmission. Radio energy propagates in ellipsoidal shells. The radius of the **First Fresnel Zone ($F_1$)** at any point along the path is:

$$F_1 = \sqrt{\frac{\lambda d_1 d_2}{d_1 + d_2}} = 17.32 \sqrt{\frac{d_1\text{ [km]} \times d_2\text{ [km]}}{f\text{ [GHz]} \times D_{\text{total}}\text{ [km]}}} \quad \text{[meters]}$$

To achieve free-space propagation conditions without knife-edge diffraction loss, RF engineers require at least **$60\%$ clearance of the First Fresnel Zone ($0.6 F_1$)** above the Earth bulge and any terrain obstacles:

$$\text{Clearance}_{\min} = h_{bulge} + 0.6 F_1$$

---

## Input Parameters

| Parameter | Symbol | Units | Description | Typical Value Range |
| :--- | :--- | :--- | :--- | :--- |
| **Transmitter Antenna Height** | $h_1$ | Meters ($\text{m}$) / Feet ($\text{ft}$) | Elevation above ground/mean sea level | $5\text{ m} - 300\text{ m}$ ($15\text{ ft} - 1000\text{ ft}$) |
| **Receiver Antenna Height** | $h_2$ | Meters ($\text{m}$) / Feet ($\text{ft}$) | Elevation above ground/mean sea level | $2\text{ m} - 100\text{ m}$ ($6\text{ ft} - 330\text{ ft}$) |
| **Effective Earth Factor** | $k$ | Dimensionless | Tropospheric refraction factor ($R_{eff} / R_e$) | $0.667 - 2.0$ (default $1.333 = 4/3$) |
| **Operating Frequency** | $f$ | Gigahertz ($\text{GHz}$) / Megahertz ($\text{MHz}$) | Frequency for Fresnel zone radius evaluation | $0.1\text{ GHz} - 80\text{ GHz}$ |

---

## Output Parameters

| Parameter | Symbol | Units | Description |
| :--- | :--- | :--- | :--- |
| **TX Horizon Distance** | $d_1$ | Kilometers ($\text{km}$) / Statute Miles ($\text{mi}$) | Distance from TX antenna to radio horizon |
| **RX Horizon Distance** | $d_2$ | Kilometers ($\text{km}$) / Statute Miles ($\text{mi}$) | Distance from RX antenna to radio horizon |
| **Total Radio LOS Distance** | $D_{\text{radio}}$ | Kilometers ($\text{km}$) / Statute Miles ($\text{mi}$) | Maximum radio propagation distance ($d_1 + d_2$) |
| **Total Optical LOS Distance** | $D_{\text{optical}}$ | Kilometers ($\text{km}$) / Statute Miles ($\text{mi}$) | Pure geometric line-of-sight distance ($k=1.0$) |
| **Midpath First Fresnel Radius** | $F_{1,\text{mid}}$ | Meters ($\text{m}$) / Feet ($\text{ft}$) | Maximum radius of the 1st Fresnel zone |
| **Required 60% Clearance** | $0.6 F_1$ | Meters ($\text{m}$) / Feet ($\text{ft}$) | Minimum obstruction clearance above terrain/bulge |

---

## Worked Calculation Example

### Scenario:
A $5.8\text{ GHz}$ microwave backhaul link between two hilltop towers:
- Tower 1 height: $h_1 = 49.0\text{ m}$
- Tower 2 height: $h_2 = 25.0\text{ m}$
- Atmosphere: Standard temperate ($k = 4/3$)

### Step-by-Step Calculation:
1. **Radio Horizon for Tower 1:**
   $$d_1 = 4.12 \times \sqrt{49.0} = 4.12 \times 7.00 = 28.84\text{ km}$$

2. **Radio Horizon for Tower 2:**
   $$d_2 = 4.12 \times \sqrt{25.0} = 4.12 \times 5.00 = 20.60\text{ km}$$

3. **Total Radio Line-of-Sight Distance ($D_{\text{radio}}$):**
   $$D_{\text{radio}} = 28.84 + 20.60 = 49.44\text{ km}$$

4. **Optical Line-of-Sight Comparison ($D_{\text{optical}}$):**
   $$D_{\text{optical}} = 3.57 \times (\sqrt{49} + \sqrt{25}) = 3.57 \times (7 + 5) = 3.57 \times 12 = 42.84\text{ km}$$
   *(The radio horizon adds $6.6\text{ km}$ of reach due to atmospheric bending).*

5. **Midpoint First Fresnel Zone ($d_1 = d_2 = 24.72\text{ km}$, $D = 49.44\text{ km}$):**
   $$F_{1,\text{mid}} = 17.32 \sqrt{\frac{24.72 \times 24.72}{5.8 \times 49.44}} = 17.32 \sqrt{\frac{611.08}{286.75}} = 17.32 \sqrt{2.131} \approx 17.32 \times 1.460 \approx 25.28\text{ m}$$

6. **Required 60% Fresnel Clearance:**
   $$0.6 F_1 = 0.6 \times 25.28\text{ m} \approx 15.17\text{ m}$$

---

## Application Notes & RF Engineering Guidelines

> [!NOTE]
> **Understanding the $k$-Factor Variations:**
> - **Standard Atmosphere ($k = 4/3 \approx 1.33$):** Normal temperature lapse rate and humidity decline with altitude.
> - **Sub-refraction ($k < 1.0$, e.g., $k = 0.67$ or $2/3$):** Occurs in hot, humid lower atmospheres or fog over cool water. The beam bends upward away from Earth, causing effective "earth bulging" and path obstruction (multipath fading or complete blackout).
> - **Super-refraction ($k > 4/3$):** Occurs during temperature inversions. Rays bend sharply downward.
> - **Ducting ($k = \infty$ or negative):** Intense temperature inversions trap RF waves in an atmospheric waveguide, producing anomalous long-distance propagation and severe interference.

> [!TIP]
> **Microwave Path Reliability Rules:**
> To guarantee $99.999\%$ ("five-nines") availability:
> - Under normal conditions ($k = 4/3$), design for **$100\%$ clearance of the 1st Fresnel zone**.
> - Under worst-case sub-refractive conditions ($k = 2/3$ or $0.7$), ensure at least **$0.3 F_1$ or grazing clearance ($0.0 F_1$)** over the highest obstruction.

---

## Reference

- [everything RF Line of Sight Calculator](https://www.everythingrf.com/rf-calculators/line-of-sight-calculator)
