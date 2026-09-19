# Watts to dBm Calculator

## Description

The **Watts to dBm Calculator** converts linear power expressed in Watts ($\text{W}$)—or fractional units such as milliwatts ($\text{mW}$) and microwatts ($\mu\text{W}$)—into logarithmic power measured in decibels relative to one milliwatt ($\text{dBm}$).

In RF, microwave, and wireless communications engineering, power is conventionally represented on a logarithmic scale. Representing power in $\text{dBm}$ simplifies system analysis: multiplicative operations such as stage gains, amplifier amplification, cable attenuation, and free-space path loss are transformed into simple additions and subtractions. Converting linear wattage ratings from transmitters, power supplies, and audio/RF transducers into $\text{dBm}$ is standard practice in link budget preparation and cascade design.

---

## Formula(s)

The conversion from linear power in Watts ($P_{\text{(W)}}$) to logarithmic power in decibels relative to $1\text{ mW}$ ($P_{\text{(dBm)}}$) is given by:

$$P_{\text{(dBm)}} = 10 \log_{10}\left(\frac{P_{\text{(W)}}}{1\text{ mW}}\right) = 10 \log_{10}\left(\frac{P_{\text{(W)}}}{0.001\text{ W}}\right) = 10 \log_{10}(P_{\text{(W)}} \times 1000)$$

Using logarithmic properties, this can also be expressed as:

$$P_{\text{(dBm)}} = 10 \log_{10}(P_{\text{(W)}}) + 30$$

### Related Expressions

* **From Power in Milliwatts ($P_{\text{(mW)}}$):**
  $$P_{\text{(dBm)}} = 10 \log_{10}(P_{\text{(mW)}})$$

* **From Power in Microwatts ($P_{(\mu\text{W})}$):**
  $$P_{\text{(dBm)}} = 10 \log_{10}(P_{(\mu\text{W})}) - 30$$

* **Conversion to Decibel-Watts ($\text{dBW}$):**
  $$P_{\text{(dBW)}} = 10 \log_{10}(P_{\text{(W)}}) = P_{\text{(dBm)}} - 30$$

---

## Input Parameters

| Parameter | Symbol | Unit | Typical Range | Description |
| :--- | :---: | :---: | :---: | :--- |
| Power in Watts | $P_{\text{(W)}}$ | $\text{W}$ | $> 0\text{ W}$ ($10^{-21}\text{ to } 10^{6}\text{ W}$) | Absolute linear power. Must be strictly positive ($> 0$), as logarithm is undefined for zero or negative values. |

---

## Output Parameters

| Parameter | Symbol | Unit | Description |
| :--- | :---: | :---: | :--- |
| Power in dBm | $P_{\text{(dBm)}}$ | $\text{dBm}$ | Logarithmic power referenced to $1\text{ milliwatt}$ into an arbitrary load. |
| Power in dBW | $P_{\text{(dBW)}}$ | $\text{dBW}$ | Logarithmic power referenced to $1\text{ Watt}$. ($P_{\text{dBW}} = P_{\text{dBm}} - 30\text{ dB}$). |
| Voltage across $50\ \Omega$ | $V_{\text{RMS}}$ | $\text{V}$ | Root-mean-square voltage into a standard $50\ \Omega$ load ($V_{\text{RMS}} = \sqrt{P_{\text{(W)}} \times 50}$). |
| Peak-to-Peak Voltage | $V_{\text{pk-pk}}$ | $\text{V}$ | Peak-to-peak voltage for a sine wave into $50\ \Omega$ ($2\sqrt{2} \times V_{\text{RMS}}$). |

---

## Quick Reference Conversion Table

| Linear Power ($P_{\text{(W)}}$) | Power in dBm ($P_{\text{(dBm)}}$) | Power in dBW ($P_{\text{(dBW)}}$) | Example Application |
| :---: | :---: | :---: | :--- |
| $1\text{ pW}$ ($10^{-12}\text{ W}$) | $-90\text{ dBm}$ | $-120\text{ dBW}$ | Very weak cellular/GNSS signal at receiver input |
| $1\text{ }\mu\text{W}$ ($10^{-6}\text{ W}$) | $-30\text{ dBm}$ | $-60\text{ dBW}$ | Typical RF test instrument input threshold |
| $1\text{ mW}$ ($10^{-3}\text{ W}$) | $0\text{ dBm}$ | $-30\text{ dBW}$ | Reference level ($0\text{ dBm} = 1\text{ mW}$); Bluetooth Low Energy (BLE) class 3 |
| $10\text{ mW}$ ($0.01\text{ W}$) | $+10\text{ dBm}$ | $-20\text{ dBW}$ | Standard short-range Wi-Fi / Zigbee output |
| $100\text{ mW}$ ($0.1\text{ W}$) | $+20\text{ dBm}$ | $-10\text{ dBW}$ | Typical consumer Wi-Fi router transmit power |
| $500\text{ mW}$ ($0.5\text{ W}$) | $+27\text{ dBm}$ | $-3\text{ dBW}$ | Handheld FRS/GMRS two-way radio low power mode |
| $1\text{ W}$ ($1.0\text{ W}$) | $+30\text{ dBm}$ | $0\text{ dBW}$ | 2.4 GHz industrial booster / cellular mobile handset peak |
| $5\text{ W}$ | $+37\text{ dBm}$ | $+7\text{ dBW}$ | Handheld VHF/UHF Land Mobile Radio (LMR) transmitter |
| $10\text{ W}$ | $+40\text{ dBm}$ | $+10\text{ dBW}$ | Small cell cellular base station transmitter |
| $50\text{ W}$ | $+47\text{ dBm}$ | $+17\text{ dBW}$ | Mobile vehicle-mounted transceivers |
| $100\text{ W}$ | $+50\text{ dBm}$ | $+20\text{ dBW}$ | High-power amateur radio transceivers, FM repeater amplifier |
| $1\text{ kW}$ ($1000\text{ W}$) | $+60\text{ dBm}$ | $+30\text{ dBW}$ | Television / FM broadcast transmitter, medical RF generators |

---

## Application Notes

1. **Link Budget Calculations:**
   In RF link engineering, transmitter output is converted to $\text{dBm}$ so that gains (antennas, amplifiers) and losses (cables, connectors, free space path loss) can simply be summed:
   $$P_{\text{RX(dBm)}} = P_{\text{TX(dBm)}} + G_{\text{TX(dBi)}} - L_{\text{cable(dB)}} - \text{FSPL}_{\text{(dB)}} + G_{\text{RX(dBi)}}$$

2. **Effective Isotropic Radiated Power (EIRP):**
   When calculating the radiated power in a specific direction relative to an isotropic radiator:
   $$\text{EIRP}_{\text{(dBm)}} = P_{\text{TX(dBm)}} - L_{\text{feed(dB)}} + G_{\text{antenna(dBi)}}$$
   Converting transmitter Watts to $\text{dBm}$ allows direct evaluation against regulatory limits (e.g., FCC Part 15 limits).

3. **Multi-Carrier Summation:**
   If a transmitter combines $N$ identical uncorrelated carriers each having power $P_0\text{ (Watts)}$:
   $$P_{\text{total(W)}} = N \cdot P_0\text{ (W)}$$
   $$P_{\text{total(dBm)}} = P_0\text{ (dBm)} + 10 \log_{10}(N)$$
   *Example:* Four separate $25\text{ W}$ ($+44\text{ dBm}$) carriers combined without loss:
   $$P_{\text{total}} = 4 \times 25\text{ W} = 100\text{ W} \implies +44\text{ dBm} + 10 \log_{10}(4) = +44 + 6.02 = +50.02\text{ dBm}$$

4. **Power Amplifier Non-linearities:**
   RF power amplifiers are typically specified by their $1\text{ dB}$ compression point ($P_{1\text{dB}}$) and third-order intercept point ($\text{OIP3}$) in $\text{dBm}$. Converting nominal output wattage to $\text{dBm}$ allows the engineer to determine how much back-off is required to avoid intermodulation distortion and spectral regrowth.

---

## References

* **everything RF Calculator:** [Watt to dBm Calculator on everything RF](https://www.everythingrf.com/rf-calculators/watt-to-dbm)
