# Radar Blind Speed Calculator

## Overview

In Moving Target Indication (**MTI**) and Pulse-Doppler radar systems, moving targets are distinguished from intense stationary clutter (ground reflections, sea surface returns, buildings) by detecting the **Doppler frequency shift** imparted on the reflected RF pulse train.

An MTI radar uses a delay-line canceler (or high-pass digital filter) that subtracts the received return of one pulse from the return of the preceding pulse ($T = \text{PRI}$). If a target is stationary, its round-trip phase remains constant pulse-to-pulse, producing a net difference of zero and canceling the echo.

However, if a moving target's radial velocity ($v_r$) produces a Doppler shift ($f_d$) that is an exact integer multiple of the radar's Pulse Repetition Frequency ($\text{PRF}$):

$$f_d = n \cdot \text{PRF} \quad (n = 1, 2, 3, \dots)$$

the round-trip phase change across one pulse repetition interval is an exact multiple of $2\pi$ radians ($360^\circ$). Consequently, the echo phase samples appear identical from pulse to pulse, and the MTI canceler filters out the target as if it were stationary clutter. The specific radial velocities at which this cancellation occurs are called **Blind Speeds** ($V_{\text{blind}}$).

---

## Mathematical Formulations

### 1. Doppler Frequency Shift

The two-way Doppler shift for a target moving with radial velocity $v_r$ relative to the radar is:

$$f_d = \frac{2 v_r}{\lambda} = \frac{2 v_r f_0}{c}$$

Where:
- $f_d$ = Doppler shift frequency ($\text{Hz}$)
- $v_r$ = Target radial velocity ($\text{m/s}$)
- $\lambda$ = Radar carrier wavelength ($\text{m}$)
- $f_0$ = Radar operating frequency ($\text{Hz}$)
- $c$ = Speed of light ($\approx 2.99792458 \times 10^8\text{ m/s}$)

### 2. Blind Speed Condition

A blind speed occurs when the Doppler frequency equals an integer harmonic of the PRF:

$$f_d = n \cdot \text{PRF} \quad \implies \quad \frac{2 V_{\text{blind}}}{\lambda} = n \cdot \text{PRF}$$

Solving for the $n$-th blind speed:

$$V_{\text{blind}, n} = \frac{n \cdot \lambda \cdot \text{PRF}}{2} = \frac{n \cdot c \cdot \text{PRF}}{2 f_0}$$

Where:
- $V_{\text{blind}, n}$ = The $n$-th blind speed ($\text{m/s}$)
- $n$ = Positive integer index ($1, 2, 3, \dots$)
- $\text{PRF}$ = Pulse Repetition Frequency ($\text{Hz}$)

### 3. First (Fundamental) Blind Speed ($n=1$)

$$V_{b1} = \frac{\lambda \cdot \text{PRF}}{2} = \frac{c \cdot \text{PRF}}{2 f_0}$$

All higher blind speeds are integer multiples of the fundamental:

$$V_{\text{blind}, n} = n \cdot V_{b1}$$

### 4. MTI Canceler Frequency Response

A single delay-line canceler has an impulse response $h(t) = \delta(t) - \delta(t - T)$, yielding the frequency response:

$$|H(f_d)|^2 = 4 \sin^2\left(\frac{\pi f_d}{\text{PRF}}\right) = 4 \sin^2\left(\frac{2\pi V_r}{\lambda \cdot \text{PRF}}\right)$$

The filter response drops strictly to zero whenever $\frac{f_d}{\text{PRF}} = n$, creating periodic nulls throughout the velocity spectrum.

---

## Input Parameters

| Parameter | Symbol | Standard Unit | Alternative Units | Description | Typical Range |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Radar Carrier Frequency** | $f_0$ | $\text{GHz}$ | $\text{MHz}$, $\text{Hz}$ | RF transmit center frequency | $500\text{ MHz to }35\text{ GHz}$ |
| **Wavelength** *(alternative)* | $\lambda$ | $\text{m}$ | $\text{cm}$, $\text{mm}$ | Carrier wavelength ($\lambda = c / f_0$) | $0.008\text{ to }0.60\text{ m}$ |
| **Pulse Repetition Frequency** | $\text{PRF}$ | $\text{Hz}$ | $\text{kHz}$ | Pulse repetition rate | $200\text{ Hz to }100\text{ kHz}$ |
| **Harmonic Order** | $n$ | Integer | - | Blind speed harmonic index ($1, 2, 3, \dots$) | $1\text{ to }10$ |

---

## Output Parameters

| Parameter | Symbol | Standard Unit | Alternative Units | Description |
| :--- | :---: | :---: | :---: | :--- |
| **First Blind Speed** | $V_{b1}$ | $\text{m/s}$ | $\text{km/h}$, $\text{knots (kts)}$, $\text{mph}$ | Fundamental radial velocity where cancellation occurs |
| **$n$-th Blind Speed** | $V_{\text{blind}, n}$ | $\text{m/s}$ | $\text{km/h}$, $\text{knots (kts)}$, $\text{mph}$ | Target radial velocity corresponding to harmonic $n$ |
| **Doppler Blind Frequency** | $f_{d, n}$ | $\text{Hz}$ | $\text{kHz}$ | Doppler frequency at $n$-th blind speed ($n \cdot \text{PRF}$) |
| **Wavelength** | $\lambda$ | $\text{m}$ | $\text{cm}$ | Free-space wavelength corresponding to $f_0$ |

---

## Example Calculation

### Scenario: Airport Surveillance Radar (S-Band ASR)
- **Carrier Frequency ($f_0$)**: $2.8\text{ GHz}$ ($2.8 \times 10^9\text{ Hz}$)
- **Pulse Repetition Frequency ($\text{PRF}$)**: $1.2\text{ kHz}$ ($1200\text{ Hz}$)

#### Step 1: Calculate Carrier Wavelength ($\lambda$)
$$\lambda = \frac{c}{f_0} = \frac{2.99792458 \times 10^8\text{ m/s}}{2.8 \times 10^9\text{ Hz}} \approx 0.10707\text{ m} = 10.71\text{ cm}$$

#### Step 2: Compute Fundamental Blind Speed ($V_{b1}$, $n=1$)
$$V_{b1} = \frac{\lambda \cdot \text{PRF}}{2} = \frac{0.10707\text{ m} \times 1200\text{ s}^{-1}}{2} \approx 64.24\text{ m/s}$$

#### Step 3: Convert to Aviation and Automotive Units
- **Kilometers per Hour ($\text{km/h}$)**:
  $$V_{b1} = 64.24\text{ m/s} \times 3.6 \approx 231.27\text{ km/h}$$
- **Knots ($\text{kts}$, $1\text{ knot} \approx 0.51444\text{ m/s}$)**:
  $$V_{b1} = \frac{64.24}{0.51444} \approx 124.88\text{ kts}$$
- **Miles per Hour ($\text{mph}$, $1\text{ mph} \approx 0.44704\text{ m/s}$)**:
  $$V_{b1} = \frac{64.24}{0.44704} \approx 143.70\text{ mph}$$

#### Step 4: Higher Order Blind Speeds ($n = 2, 3$)
- $V_{\text{blind}, 2} = 2 \times 124.88\text{ kts} = 249.76\text{ kts}$ ($462.5\text{ km/h}$)
- $V_{\text{blind}, 3} = 3 \times 124.88\text{ kts} = 374.64\text{ kts}$ ($693.8\text{ km/h}$)

Notice that typical commercial and military aircraft cruise velocities fall directly around these lower-order blind speeds.

---

## Application & Engineering Notes

1. **The MTI Dilemma (Range vs. Velocity Ambiguity)**:
   - To increase $V_{\text{blind}}$ beyond maximum operational aircraft speeds (pushing blind speeds out of the envelope), one must increase $\text{PRF}$ or operate at longer wavelengths $\lambda$.
   - However, increasing $\text{PRF}$ reduces the maximum unambiguous range ($R_{\text{unamb}} = \frac{c}{2 \cdot \text{PRF}}$). 
   - Multiplying the two shows the direct coupling:
     $$R_{\text{unamb}} \cdot V_{b1} = \frac{c \cdot \lambda}{4}$$
     At microwave frequencies, a single fixed PRF cannot provide both wide unambiguous range and freedom from blind speeds.

2. **Mitigation Technique 1: Staggered PRF (Pulse-to-Pulse)**:
   By alternating the interpulse interval between two or more values ($T_1, T_2, \dots$ corresponding to $\text{PRF}_1, \text{PRF}_2$), the canceler response nulls shift between pulses. The first composite blind speed moves out to the least common multiple of the individual repetition rates:
   $$\frac{V_{\text{blind, staggered}}}{V_{b1}} = \frac{p_1 + p_2}{2}$$
   where $p_1 / p_2$ is the integer ratio of the pulse intervals (e.g., $4:5$ or $7:8$).

3. **Mitigation Technique 2: Dwell-to-Dwell PRF Switching**:
   Modern 3D phased array radars transmit coherent processing intervals (CPIs) or dwells at different PRFs. While a target may fall into a blind velocity bin during one dwell, it is cleanly detected on the alternate PRF dwell.

4. **Mitigation Technique 3: Carrier Frequency Agility**:
   Because $V_{\text{blind}} \propto \lambda = c / f_0$, shifting the transmit carrier frequency by $\Delta f$ shifts the blind speed position:
   $$\Delta V_{\text{blind}} \approx - V_{\text{blind}} \cdot \frac{\Delta f}{f_0}$$
   Hopping across multiple RF channels prevents a target flying at a constant radial speed from staying masked in the clutter filter.

5. **Tangential Target Dropout (Zero Doppler)**:
   A target flying a circular path centered on the radar has zero radial velocity ($v_r = 0$, $n=0$). Its echo is indistinguishable from stationary ground clutter and will be eliminated by the MTI filter, known in military aviation as "notching" the radar.

---

## References

- Everything RF Calculator: [Radar Blind Speed Calculator](https://www.everythingrf.com/rf-calculators/radar-blind-speed-calculator)
- Skolnik, M. I. (2001). *Introduction to Radar Systems* (3rd ed., Chapter 3: MTI and Pulse Doppler Radar). McGraw-Hill.
- Schleher, D. C. (1991). *MTI and Pulse Doppler Radar*. Artech House.
