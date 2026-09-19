# Fresnel Zone Calculator

## Overview

The **Fresnel Zone Calculator** computes the radius and clearance boundary of any concentric Fresnel zone at any specific point along a point-to-point (PTP) radio frequency propagation path. Named after French physicist Augustin-Jean Fresnel, Fresnel zones are three-dimensional concentric prolate ellipsoids of revolution surrounding the direct line-of-sight (LOS) path between a transmitting and a receiving antenna.

In microwave transmission engineering, wireless backhaul planning, and outdoor RF propagation modeling, calculating Fresnel zone clearance is paramount. Obstacles such as terrain ridges, buildings, or trees protruding into the Fresnel zone induce diffraction, phase cancellation, and significant signal attenuation—even when optical line-of-sight between antennas is completely unobstructed.

---

## Formulas & Mathematical Derivation

### 1. General Fresnel Zone Geometry

Consider a transmitter ($Tx$) and receiver ($Rx$) separated by total distance $D$. Let an arbitrary point along the path be located at distance $d_1$ from the transmitter and distance $d_2$ from the receiver, such that:

$$D = d_1 + d_2$$

The boundary of the $n$-th Fresnel zone is defined as the locus of points where the path length of an indirect ray reflected or scattered from the boundary exceeds the direct line-of-sight path length by an integer multiple of half-wavelengths ($n \cdot \frac{\lambda}{2}$):

$$(r_{1,\text{ray}} + r_{2,\text{ray}}) - D = n \frac{\lambda}{2}$$

Using the Pythagorean approximation for low angles where path length is much greater than transverse clearance ($d_1, d_2 \gg r_n$):

$$\sqrt{d_1^2 + r_n^2} + \sqrt{d_2^2 + r_n^2} \approx d_1 \left(1 + \frac{r_n^2}{2 d_1^2}\right) + d_2 \left(1 + \frac{r_n^2}{2 d_2^2}\right) = (d_1 + d_2) + \frac{r_n^2}{2} \left(\frac{1}{d_1} + \frac{1}{d_2}\right)$$

Equating the path difference to $n \frac{\lambda}{2}$:

$$\frac{r_n^2}{2} \left(\frac{d_1 + d_2}{d_1 \cdot d_2}\right) = n \frac{\lambda}{2}$$

Solving for the radius of the $n$-th Fresnel zone $r_n$:

$$r_n = \sqrt{\frac{n \cdot \lambda \cdot d_1 \cdot d_2}{d_1 + d_2}} = \sqrt{\frac{n \cdot \lambda \cdot d_1 \cdot d_2}{D}}$$

Where:
- $r_n$ is the radius of the $n$-th Fresnel zone at the point of interest (meters)
- $n$ is the Fresnel zone index ($1, 2, 3, \dots$)
- $\lambda$ is the carrier wavelength: $\lambda = \frac{c}{f}$ (meters)
- $d_1$ is the distance from the transmitter to the transverse plane (meters)
- $d_2$ is the distance from the receiver to the transverse plane (meters)
- $D$ is the total path length: $D = d_1 + d_2$ (meters)

---

### 2. First Fresnel Zone ($n = 1$)

The first Fresnel zone ($n = 1$) contains the overwhelming majority of RF energy transfer:

$$r_1 = \sqrt{\frac{\lambda \cdot d_1 \cdot d_2}{d_1 + d_2}}$$

### 3. Maximum Fresnel Radius (Path Midpoint)

The ellipsoid achieves its maximum transverse radius at the exact path midpoint, where $d_1 = d_2 = \frac{D}{2}$:

$$r_{n,\text{max}} = \sqrt{\frac{n \cdot \lambda \cdot (D/2) \cdot (D/2)}{D}} = \sqrt{\frac{n \cdot \lambda \cdot D}{4}} = \frac{1}{2} \sqrt{n \cdot \lambda \cdot D}$$

For the 1st Fresnel zone:

$$r_{1,\text{max}} = \frac{1}{2} \sqrt{\lambda \cdot D}$$

---

### 4. Practical Engineering Formulas

In field RF engineering, calculating directly with standard units (distance in $\text{km}$ or miles, frequency in $\text{GHz}$) simplifies link surveys:

#### Metric Units ($r$ in meters, $d$ and $D$ in kilometers, $f$ in Gigahertz):
$$r_n\text{ (m)} = 17.32 \times \sqrt{\frac{n \cdot d_{1,\text{km}} \cdot d_{2,\text{km}}}{f_{\text{GHz}} \cdot D_{\text{km}}}}$$

For the 1st Fresnel zone ($n = 1$):
$$r_1\text{ (m)} = 17.32 \times \sqrt{\frac{d_{1,\text{km}} \cdot d_{2,\text{km}}}{f_{\text{GHz}} \cdot D_{\text{km}}}}$$

At the midpoint ($d_1 = d_2 = D/2$):
$$r_{1,\text{max}}\text{ (m)} = 8.657 \times \sqrt{\frac{D_{\text{km}}}{f_{\text{GHz}}}}$$

#### Imperial Units ($r$ in feet, $d$ and $D$ in miles, $f$ in Gigahertz):
$$r_n\text{ (ft)} = 72.05 \times \sqrt{\frac{n \cdot d_{1,\text{mi}} \cdot d_{2,\text{mi}}}{f_{\text{GHz}} \cdot D_{\text{mi}}}}$$

For the 1st Fresnel zone ($n = 1$):
$$r_1\text{ (ft)} = 72.05 \times \sqrt{\frac{d_{1,\text{mi}} \cdot d_{2,\text{mi}}}{f_{\text{GHz}} \cdot D_{\text{mi}}}}$$

At the midpoint ($d_1 = d_2 = D/2$):
$$r_{1,\text{max}}\text{ (ft)} = 36.03 \times \sqrt{\frac{D_{\text{mi}}}{f_{\text{GHz}}}}$$

---

## Input Parameters

| Parameter | Symbol | Description | Standard Units | Common Alternative Units |
| :--- | :---: | :--- | :--- | :--- |
| **Zone Number** | $n$ | Integer order of the Fresnel zone ($n=1$ for primary clearance) | Dimensionless | $1, 2, 3, \dots$ |
| **Distance from Tx** | $d_1$ | Distance from transmitter to obstacle / measurement point | $\text{km}$, $\text{m}$ | $\text{mi}$, $\text{ft}$ |
| **Distance from Rx** | $d_2$ | Distance from obstacle / measurement point to receiver | $\text{km}$, $\text{m}$ | $\text{mi}$, $\text{ft}$ |
| **Carrier Frequency** | $f$ | Operational RF carrier frequency | $\text{GHz}$, $\text{MHz}$ | $\text{Hz}$, $\text{kHz}$ |

---

## Output Parameters

| Parameter | Symbol | Description | Standard Units |
| :--- | :---: | :--- | :--- |
| **Fresnel Zone Radius** | $r_n$ | Outer radius of the specified zone at the point of interest | $\text{m}$, $\text{ft}$ |
| **Maximum Zone Radius** | $r_{n,\text{max}}$ | Outer radius of the specified zone at path midpoint ($D/2$) | $\text{m}$, $\text{ft}$ |
| **60% Clearance Radius** | $0.6 \cdot r_1$ | Standard minimum clearance boundary to avoid diffraction loss | $\text{m}$, $\text{ft}$ |
| **Signal Wavelength** | $\lambda$ | Free-space wavelength ($\lambda = c / f$) | $\text{m}$, $\text{cm}$, $\text{mm}$ |

---

## Usage & Application Notes

### 1. Phase Interaction Between Zones
Fresnel zones alternate in phase contribution at the receiver:
- **Odd Zones ($n = 1, 3, 5, \dots$):** Signals traversing through these annular volumes arrive with phase differences between $(n-1)\pi$ and $n\pi$, contributing **constructively** to the overall received field.
- **Even Zones ($n = 2, 4, 6, \dots$):** Signals arrive with phase differences between $n\pi$ and $(n+1)\pi$, interfering **destructively** with the direct line-of-sight wavefront.
- As a consequence, unblocked line-of-sight in a free-space environment yields the Friis power. If an obstacle partially blocks the direct path but allows even-zone reflections to dominate, received power can experience deep multipath notches ($>20\text{ dB}$ attenuation).

### 2. The 60% Clearance Rule
Empirical knife-edge diffraction measurements demonstrate that full free-space propagation (zero diffraction loss) is achieved when at least **60% of the radius of the first Fresnel zone ($0.6 \cdot r_1$)** is completely free of all physical obstructions:
- If clearance equals **$100\% \cdot r_1$**, the received power equals approximately $+1\text{ dB}$ relative to free space due to weak constructive boundary reinforcement.
- If clearance is exactly **$60\% \cdot r_1$**, diffraction loss is essentially $0\text{ dB}$.
- If an obstacle grazes the direct optical line-of-sight axis (clearance $= 0\text{ m}$), theoretical knife-edge diffraction loss is **$-6\text{ dB}$** (a $75\%$ reduction in power).
- If the obstacle intrudes above the line-of-sight, diffraction loss escalates rapidly according to the Fresnel-Kirchhoff diffraction parameter $\nu$.

> [!IMPORTANT]
> For high-reliability links (e.g., telco backhaul targeting 99.999% availability), microwave design standards mandate **100% clearance of the 1st Fresnel zone plus an allowance for sub-refraction ($k = 2/3$ or $k = 4/3$)**, or at minimum **60% clearance under worst-case atmospheric beam bending**.

### 3. Earth Bulge & Atmospheric Refraction ($k$-factor)
Over terrestrial path lengths exceeding $5\text{ km}$ ($3\text{ mi}$), Earth curvature causes the ground between antennas to bulge upward into the path. Antenna tower heights must accommodate this bulge $h_{\text{earth}}$ in addition to the Fresnel radius:

$$h_{\text{earth}} = \frac{d_1 \cdot d_2}{12.74 \cdot k} \quad \left[\text{meters}\right]$$

Where:
- $d_1$ and $d_2$ are in kilometers
- $k$ is the effective Earth radius factor (standard atmosphere: $k = 4/3 \approx 1.33$; under severe temperature inversions/ducting, $k$ may drop to $2/3$ or rise to $\infty$).

Total required line-of-sight clearance above ground elevation $h_{\text{terrain}}$ is:

$$h_{\text{clearance}} = h_{\text{terrain}} + h_{\text{trees/structures}} + h_{\text{earth}} + 0.6 \cdot r_1$$

---

## Example Calculation

**Scenario:** A $5.8\text{ GHz}$ unlicensed wireless ISP link across a total distance of $D = 10\text{ km}$. A ridge line is located at $d_1 = 3\text{ km}$ from the transmitter tower ($d_2 = 7\text{ km}$ from the receiver).

1. **Calculate Carrier Wavelength:**
   $$\lambda = \frac{2.9979 \times 10^8\text{ m/s}}{5.8 \times 10^9\text{ Hz}} \approx 0.05169\text{ m}$$

2. **Calculate 1st Fresnel Zone Radius at the Ridge ($d_1 = 3\text{ km}$, $d_2 = 7\text{ km}$):**
   $$r_1 = 17.32 \times \sqrt{\frac{3 \times 7}{5.8 \times 10}} = 17.32 \times \sqrt{\frac{21}{58}} = 17.32 \times \sqrt{0.3621} \approx 17.32 \times 0.6017 \approx 10.42\text{ meters}$$

3. **Calculate 60% Clearance Requirement:**
   $$r_{\text{clearance}} = 0.6 \times 10.42\text{ m} \approx 6.25\text{ meters}$$

4. **Calculate Maximum Fresnel Radius (at $5\text{ km}$ midpoint):**
   $$r_{1,\text{max}} = 8.657 \times \sqrt{\frac{10}{5.8}} = 8.657 \times \sqrt{1.724} \approx 8.657 \times 1.313 \approx 11.37\text{ meters}$$

To prevent diffraction fading, the microwave beam center must pass at least $6.25\text{ meters}$ above the ridge and any vegetation atop it.

---

## Reference Link

Online calculator tool:  
**[everything RF - Fresnel Zone Calculator](https://www.everythingrf.com/rf-calculators/fresnel-zone-calculator)**
