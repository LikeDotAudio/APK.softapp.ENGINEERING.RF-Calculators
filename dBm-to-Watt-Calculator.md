# dBm to Watts Calculator

## Description

The **dBm to Watts Calculator** converts power measured in decibels relative to one milliwatt ($\text{dBm}$) into linear power expressed in Watts ($\text{W}$), as well as common sub-multiples such as milliwatts ($\text{mW}$) and microwatts ($\mu\text{W}$). 

In radio frequency (RF) and microwave engineering, signal power covers an enormous dynamic range—spanning from picowatts ($\text{pW}$) in sensitive receiver front-ends to megawatts ($\text{MW}$) in high-power radar transmitters. The logarithmic $\text{dBm}$ scale simplifies link-budget calculations by allowing gains and losses to be combined via simple addition and subtraction rather than multiplication and division. Converting back to Watts is necessary when determining thermal dissipation, total multi-carrier power, DC-to-RF power efficiency, and component power-handling ratings.

---

## Formula(s)

The relationship between power in decibel-milliwatts ($\text{dBm}$) and linear power in Watts ($\text{W}$) is derived from the fundamental definition of the decibel:

$$P_{\text{(dBm)}} = 10 \log_{10}\left(\frac{P_{\text{(mW)}}}{1\text{ mW}}\right) = 10 \log_{10}\left(\frac{P_{\text{(W)}}}{0.001\text{ W}}\right)$$

Solving for linear power in Watts ($P_{\text{(W)}}$):

$$P_{\text{(W)}} = \frac{10^{\frac{P_{\text{(dBm)}}}{10}}}{1000} = 10^{\frac{P_{\text{(dBm)}} - 30}{10}}$$

### Auxiliary Expressions

* **Power in Milliwatts ($\text{mW}$):**
  $$P_{\text{(mW)}} = 10^{\frac{P_{\text{(dBm)}}}{10}}$$

* **Power in Microwatts ($\mu\text{W}$):**
  $$P_{(\mu\text{W})} = 10^{\frac{P_{\text{(dBm)}} + 30}{10}}$$

* **Power in Decibel-Watts ($\text{dBW}$):**
  $$P_{\text{(dBW)}} = P_{\text{(dBm)}} - 30$$
  $$P_{\text{(W)}} = 10^{\frac{P_{\text{(dBW)}}}{10}}$$

---

## Input Parameters

| Parameter | Symbol | Unit | Typical Range | Description |
| :--- | :---: | :---: | :---: | :--- |
| Power in dBm | $P_{\text{(dBm)}}$ | $\text{dBm}$ | $-174 \text{ to } +90\text{ dBm}$ | Logarithmic signal power referenced to $1\text{ mW}$. Can be negative (e.g., weak received signals) or positive (e.g., transmitter outputs). |

---

## Output Parameters

| Parameter | Symbol | Unit | Description |
| :--- | :---: | :---: | :--- |
| Power in Watts | $P_{\text{(W)}}$ | $\text{W}$ | Absolute linear power in Watts. |
| Power in Milliwatts | $P_{\text{(mW)}}$ | $\text{mW}$ | Linear power expressed in milliwatts ($10^{-3}\text{ W}$). |
| Power in Microwatts | $P_{(\mu\text{W})}$ | $\mu\text{W}$ | Linear power expressed in microwatts ($10^{-6}\text{ W}$). |
| Power in Kilowatts | $P_{\text{(kW)}}$ | $\text{kW}$ | Linear power expressed in kilowatts ($10^{3}\text{ W}$). |
| Power in dBW | $P_{\text{(dBW)}}$ | $\text{dBW}$ | Power in decibels referenced to $1\text{ Watt}$. |

---

## Quick Reference Conversion Table

| $P_{\text{(dBm)}}$ | $P_{\text{(W)}}$ | Equivalent Linear Power | Typical Application / Significance |
| :---: | :---: | :---: | :--- |
| $-174\text{ dBm}$ | $3.98 \times 10^{-21}\text{ W}$ | $\approx 4\text{ zW}$ | Thermal noise floor in $1\text{ Hz}$ bandwidth at $290\text{ K}$ ($k T_0$) |
| $-100\text{ dBm}$ | $1.00 \times 10^{-13}\text{ W}$ | $0.1\text{ pW}$ | Typical minimum receiver sensitivity (LTE / Wi-Fi) |
| $-30\text{ dBm}$ | $1.00 \times 10^{-6}\text{ W}$ | $1\text{ }\mu\text{W}$ | Typical maximum input power for low-distortion receiver front-ends |
| $0\text{ dBm}$ | $1.00 \times 10^{-3}\text{ W}$ | $1\text{ mW}$ | Baseline reference level ($1\text{ mW}$ into load) |
| $+10\text{ dBm}$ | $1.00 \times 10^{-2}\text{ W}$ | $10\text{ mW}$ | Standard local oscillator (LO) drive for diode mixers |
| $+20\text{ dBm}$ | $1.00 \times 10^{-1}\text{ W}$ | $100\text{ mW}$ | Max legal EIRP for standard indoor Wi-Fi (2.4 GHz) |
| $+30\text{ dBm}$ | $1.00\text{ W}$ | $1\text{ W}$ | Handheld UHF/VHF transceivers, high-power cellular transmitters |
| $+43\text{ dBm}$ | $20.0\text{ W}$ | $20\text{ W}$ | Cellular macro base station power amplifier per carrier |
| $+60\text{ dBm}$ | $1.00 \times 10^{3}\text{ W}$ | $1\text{ kW}$ | Commercial broadcast transmitters, radar installations |

---

## Application Notes

1. **System Impedance Independence:**
   $\text{dBm}$ is an absolute measure of power and is intrinsically independent of system characteristic impedance ($Z_0$). Whether measured in a $50\ \Omega$, $75\ \Omega$, or differential $100\ \Omega$ system, $0\text{ dBm}$ always corresponds to exactly $1\text{ mW}$. However, when relating $\text{dBm}$ to voltage ($V_{\text{RMS}}$), impedance is critical:
   $$V_{\text{RMS}} = \sqrt{P_{\text{(W)}} \times Z_0}$$
   In a standard $50\ \Omega$ RF system:
   $$0\text{ dBm} \implies V_{\text{RMS}} = \sqrt{0.001\text{ W} \times 50\ \Omega} \approx 0.2236\text{ V} \approx 224\text{ mV}_{\text{RMS}}\ (0.632\text{ V}_{\text{pk-pk}})$$

2. **The "Rule of 3s and 10s":**
   RF engineers commonly use mental math shortcuts:
   * $+3\text{ dB}$ approximately doubles linear power ($\times 1.9953$).
   * $-3\text{ dB}$ approximately halves linear power ($\times 0.5012$).
   * $+10\text{ dB}$ multiplies linear power by $10$.
   * $-10\text{ dB}$ divides linear power by $10$.
   * *Example:* $+36\text{ dBm} = 30\text{ dBm} + 3\text{ dB} + 3\text{ dB} = 1\text{ W} \times 2 \times 2 = 4\text{ W}$.

3. **Summing Multiple Signals:**
   Decibels cannot be added directly to compute combined power. For example, two independent uncorrelated $+10\text{ dBm}$ signals do not equal $+20\text{ dBm}$. Instead, convert each to linear Watts, sum them, and convert back:
   $$P_1 = 10\text{ mW},\quad P_2 = 10\text{ mW} \implies P_{\text{total}} = 20\text{ mW} = +13\text{ dBm}$$

4. **Power Dissipation & Thermal Management:**
   Converting $\text{dBm}$ to Watts is a prerequisite for thermal design. Power amplifier (PA) efficiency ($\eta$) determines heat rejection:
   $$P_{\text{dissipated}} = P_{\text{DC}} - P_{\text{RF,out(W)}}$$
   Thermal heat-sinking calculations always require power in Watts.

---

## References

* **everything RF Calculator:** [dBm to Watts Calculator on everything RF](https://www.everythingrf.com/rf-calculators/dbm-to-watts)
