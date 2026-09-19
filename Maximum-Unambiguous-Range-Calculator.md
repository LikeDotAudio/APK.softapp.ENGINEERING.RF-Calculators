# Maximum Unambiguous Range Calculator

## Overview

In a pulsed radar system, target range is determined by measuring the round-trip transit time ($\Delta t$) of an electromagnetic pulse:

$$\Delta t = \frac{2R}{c}$$

The **Maximum Unambiguous Range** ($R_{\text{unamb}}$) represents the greatest radial distance a target can be positioned from the radar such that its reflected echo returns to the receiver **before** the transmitter emits the next subsequent pulse.

If an echo from a distant target ($R > R_{\text{unamb}}$) returns after the transmission of the next pulse (or multiple subsequent pulses), the radar receiver mistakenly associates that echo with the most recent transmission. This phenomenon produces a **second-time-around** (or multiple-time-around) ambiguous ghost return, reporting an apparent target range far closer than its actual physical location:

$$R_{\text{apparent}} = R_{\text{true}} \pmod{R_{\text{unamb}}}$$

---

## Mathematical Formulations

### 1. Primary Formulation in Terms of Pulse Repetition Interval (PRI)

$$R_{\text{unamb}} = \frac{c \cdot \text{PRI}}{2}$$

Where:
- $R_{\text{unamb}}$ = Maximum unambiguous range ($\text{m}$)
- $c$ = Speed of light in vacuum ($\approx 2.99792458 \times 10^8\text{ m/s}$)
- $\text{PRI}$ = Pulse Repetition Interval (time between successive pulse starts, $\text{s}$)

### 2. Primary Formulation in Terms of Pulse Repetition Frequency (PRF)

Recalling that $\text{PRI} = \frac{1}{\text{PRF}}$:

$$R_{\text{unamb}} = \frac{c}{2 \cdot \text{PRF}}$$

Where:
- $\text{PRF}$ = Pulse Repetition Frequency ($\text{Hz}$ or pulses per second)

### 3. Practical Conversion Factors

Using the standard speed of light approximation ($c \approx 3.0 \times 10^8\text{ m/s}$):

- **In Kilometers (km)**:
  $$R_{\text{unamb (km)}} = \frac{3 \times 10^5}{2 \cdot \text{PRF (Hz)}} = \frac{150\,000}{\text{PRF (Hz)}} = 0.15 \cdot \text{PRI (\mu s)}$$

- **In Nautical Miles (nmi)** ($1\text{ nmi} \approx 1852\text{ m}$, radar rule of thumb: $12.36\,\mu\text{s}$ round trip per nmi):
  $$R_{\text{unamb (nmi)}} \approx \frac{80\,993}{\text{PRF (Hz)}} \approx \frac{\text{PRI (\mu s)}}{12.36}$$

- **In Statute Miles (mi)** ($1\text{ mi} \approx 1609.344\text{ m}$):
  $$R_{\text{unamb (mi)}} \approx \frac{93\,141}{\text{PRF (Hz)}}$$

### 4. Doppler-Range Ambiguity Relationship

For a carrier wavelength $\lambda$, the product of maximum unambiguous range and maximum unambiguous Doppler velocity ($V_{\text{unamb}} = \frac{\lambda \cdot \text{PRF}}{4}$) is bounded by fundamental physics:

$$R_{\text{unamb}} \cdot V_{\text{unamb}} = \left(\frac{c}{2 \cdot \text{PRF}}\right) \left(\frac{\lambda \cdot \text{PRF}}{4}\right) = \frac{c \cdot \lambda}{8}$$

---

## Input Parameters

| Parameter | Symbol | Standard Unit | Alternative Units | Description | Typical Value Range |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Pulse Repetition Frequency** | $\text{PRF}$ | $\text{Hz}$ | $\text{kHz}$, $\text{pulses/s}$ | Number of emitted radar pulses per second | $100\text{ Hz to }300\text{ kHz}$ |
| **Pulse Repetition Interval** *(alt)* | $\text{PRI}$ | $\mu\text{s}$ | $\text{ms}$, $\text{ns}$, $\text{s}$ | Time period between consecutive transmitted pulse edges | $3.33\,\mu\text{s to }10\text{ ms}$ |
| **Speed of Propagation** | $c$ | $\text{m/s}$ | $\text{km/s}$ | Velocity of electromagnetic wave in the propagation medium | $2.99792 \times 10^8\text{ m/s}$ |

---

## Output Parameters

| Parameter | Symbol | Standard Unit | Alternative Units | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Maximum Unambiguous Range** | $R_{\text{unamb}}$ | $\text{km}$ | $\text{m}$, $\text{nmi}$, $\text{statute miles}$, $\text{ft}$ | Maximum range for round-trip return before next pulse emission |
| **Two-Way Transit Time** | $\tau_{\text{transit}}$ | $\mu\text{s}$ | $\text{ms}$ | Equivalent maximum echo transit delay ($\tau_{\text{transit}} = \text{PRI}$) |
| **PRF / PRI Complement** | $\text{PRI}$ or $\text{PRF}$ | $\mu\text{s}$ or $\text{Hz}$ | $\text{ms}$, $\text{kHz}$ | Reciprocal pulse timing parameter |

---

## Example Calculation

### Scenario: Long-Range Air Surveillance Radar (L-Band)
- **Pulse Repetition Frequency ($\text{PRF}$)**: $400\text{ Hz}$

#### Step 1: Calculate Pulse Repetition Interval ($\text{PRI}$)
$$\text{PRI} = \frac{1}{\text{PRF}} = \frac{1}{400\text{ s}^{-1}} = 0.0025\text{ s} = 2500\,\mu\text{s} = 2.50\text{ ms}$$

#### Step 2: Compute Maximum Unambiguous Range ($R_{\text{unamb}}$)
$$R_{\text{unamb}} = \frac{c}{2 \cdot \text{PRF}} = \frac{2.99792458 \times 10^8\text{ m/s}}{2 \times 400\text{ s}^{-1}} = \frac{2.99792458 \times 10^8}{800} \approx 374\,740.6\text{ m}$$

#### Step 3: Convert to Practical Operational Units
- **Kilometers**:
  $$R_{\text{unamb}} \approx 374.74\text{ km}$$
- **Nautical Miles**:
  $$R_{\text{unamb}} = \frac{374\,740.6\text{ m}}{1852\text{ m/nmi}} \approx 202.34\text{ nmi}$$

---

## Application & Engineering Notes

1. **Radar PRF Regimes**:
   - **Low PRF ($R_{\text{unamb}} > R_{\text{horizon}}$)**: Unambiguous in range, but highly ambiguous in Doppler velocity. Used in 2D/3D long-range air and surface surveillance radars.
   - **Medium PRF**: Both range and Doppler velocity are ambiguous. Used extensively in airborne fire-control radars (e.g., modern fighter multi-mode radars) to detect targets in look-down clutter while maintaining manageable ambiguity resolution.
   - **High PRF ($V_{\text{unamb}} > V_{\text{max}}$)**: Unambiguous in Doppler velocity, but severely ambiguous in range. Used in interceptor nose radars for high-closure air-to-air target detection and missile homing.

2. **Resolving Ambiguities via Multiple PRFs**:
   When operation requires target detection beyond $R_{\text{unamb}}$, radars utilize:
   - **Staggered PRF**: Switching PRF on a pulse-to-pulse basis to eliminate blind speeds and identify second-time-around echoes.
   - **Burst-to-Burst / Dwell-to-Dwell PRF Switching**: Emitting bursts at distinct PRFs ($f_{r1}, f_{r2}, f_{r3}$). A target located at true range $R_t$ produces different apparent ranges under each PRF:
     $$R_{\text{apparent}, i} = R_t \pmod{R_{\text{unamb}, i}}$$
     Using the **Chinese Remainder Theorem** or coincidence algorithm, the radar signal processor reconstructs the true range unambiguously over an extended unambiguous interval:
     $$R_{\text{unamb, extended}} = \text{LCM}(R_{\text{unamb}, 1}, R_{\text{unamb}, 2}, \dots)$$

3. **Duplexer Recovery & Blind Range ($R_{\text{min}}$)**:
   While PRF establishes the outer range limit ($R_{\text{unamb}}$), the transmitted pulse width ($\tau$) and duplexer recovery time ($t_{\text{rec}}$) dictate the **minimum blind range** ($R_{\text{min}}$) below which the receiver is protected and cannot receive returns:
   $$R_{\text{min}} = \frac{c \cdot (\tau + t_{\text{rec}})}{2}$$

4. **Atmospheric Refraction ($4/3$ Earth Model)**:
   In terrestrial propagation, standard atmospheric refraction curves the radar ray path towards the earth's surface. While this does not alter round-trip transit time along the ray path, it extends the radar horizon to:
   $$R_{\text{horizon (nmi)}} \approx 1.23 \cdot \left(\sqrt{h_{\text{radar (ft)}}} + \sqrt{h_{\text{target (ft)}}}\right)$$
   System engineers typically align $R_{\text{unamb}}$ to balance processing efficiency against line-of-sight geometric limits.

---

## References

- Everything RF Calculator: [Maximum Unambiguous Range Calculator](https://www.everythingrf.com/rf-calculators/maximum-unambiguous-range-calculator)
- Skolnik, M. I. (2001). *Introduction to Radar Systems* (3rd ed.). McGraw-Hill.
- Stimson, G. W., Klein, E., & Moyer, R. (2014). *Stimson's Introduction to Airborne Radar* (3rd ed.). SciTech Publishing / IET.
