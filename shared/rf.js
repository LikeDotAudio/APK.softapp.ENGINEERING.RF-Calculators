/* Part of the APK.audio project — http://APK.audio — made by Anthony Kuzub
   MIT Licence. Free, for everyone, for ever. Full text in LICENSE at the root.

   rf.js — THE RF IDENTITIES, ONCE. Every calculator page loads it
   (<script src="shared/rf.js">) and reads window.RF; node tests require() it.
   A relation two pages share lives here, not in either page: the mismatch
   family (VSWR ↔ |Γ| ↔ return loss ↔ mismatch loss), the power and level
   family (dBm ↔ W ↔ dBW ↔ Vrms ↔ dBmV ↔ dBµV into an impedance) and c.
   Pure functions of numbers; no DOM. tests/rf.test.mjs pins each to known values. */
(function (root) {
  'use strict';

  /** Speed of light in vacuum, m/s (exact, SI). */
  const C = 299792458;
  /** The default system impedance, Ω. */
  const Z0 = 50;

  const log10 = Math.log10;

  // ---- mismatch ---------------------------------------------------------------
  /** |Γ| from VSWR (VSWR ≥ 1). */
  const gammaFromVswr = (vswr) => (vswr - 1) / (vswr + 1);
  /** VSWR from |Γ| (0 ≤ |Γ| < 1; Infinity at 1). */
  const vswrFromGamma = (g) => (g >= 1 ? Infinity : (1 + g) / (1 - g));
  /** Return loss, dB, from |Γ| (Infinity for a perfect match). */
  const returnLossFromGamma = (g) => (g > 0 ? -20 * log10(g) : Infinity);
  /** |Γ| from return loss, dB. */
  const gammaFromReturnLoss = (rl) => Math.pow(10, -rl / 20);
  /** Mismatch loss, dB, from |Γ|: the power that does not reach the load. */
  const mismatchLossFromGamma = (g) => -10 * log10(1 - g * g);
  /** Fraction of the forward power reflected, from |Γ|. */
  const reflectedFraction = (g) => g * g;
  /** Γ of a resistive load ZL on a line of Z0 (signed). */
  const gammaFromImpedance = (zl, z0 = Z0) => (zl - z0) / (zl + z0);
  /** |Γ| from forward and reflected power. */
  const gammaFromPowers = (pfwd, pref) => Math.sqrt(Math.min(pref, pfwd) / pfwd);

  // ---- power and level -------------------------------------------------------
  const dbmToWatt = (dbm) => Math.pow(10, (dbm - 30) / 10);
  const wattToDbm = (w) => 10 * log10(w) + 30;
  const dbmToMilliwatt = (dbm) => Math.pow(10, dbm / 10);
  const milliwattToDbm = (mw) => 10 * log10(mw);
  const dbmToDbw = (dbm) => dbm - 30;
  const dbwToDbm = (dbw) => dbw + 30;
  /** RMS volts across `z` Ω for a power of `dbm`. */
  const dbmToVrms = (dbm, z = Z0) => Math.sqrt(dbmToWatt(dbm) * z);
  const vrmsToDbm = (vrms, z = Z0) => wattToDbm((vrms * vrms) / z);
  /** dBm → dBmV into `z` Ω (+46.99 dB at 50 Ω). */
  const dbmToDbmv = (dbm, z = Z0) => dbm + 10 * log10(z / 0.001);
  const dbmvToDbm = (dbmv, z = Z0) => dbmv - 10 * log10(z / 0.001);
  /** dBm → dBµV into `z` Ω (+106.99 dB at 50 Ω). */
  const dbmToDbuv = (dbm, z = Z0) => dbm + 10 * log10(z) + 90;
  const dbuvToDbm = (dbuv, z = Z0) => dbuv - 10 * log10(z) - 90;
  /** dBµV → RMS volts. */
  const dbuvToVrms = (dbuv) => Math.pow(10, (dbuv - 120) / 20);

  // ---- waves -----------------------------------------------------------------
  /** Wavelength, m, of `hz` in a medium of velocity factor `vf`. */
  const wavelength = (hz, vf = 1) => (C * vf) / hz;
  /** Frequency, Hz, of a wavelength `m` metres at velocity factor `vf`. */
  const frequency = (m, vf = 1) => (C * vf) / m;

  const RF = Object.freeze({
    C, Z0,
    gammaFromVswr, vswrFromGamma, returnLossFromGamma, gammaFromReturnLoss,
    mismatchLossFromGamma, reflectedFraction, gammaFromImpedance, gammaFromPowers,
    dbmToWatt, wattToDbm, dbmToMilliwatt, milliwattToDbm, dbmToDbw, dbwToDbm,
    dbmToVrms, vrmsToDbm, dbmToDbmv, dbmvToDbm, dbmToDbuv, dbuvToDbm, dbuvToVrms,
    wavelength, frequency,
  });

  if (typeof module === 'object' && module.exports) module.exports = RF;
  else root.RF = RF;
})(typeof globalThis !== 'undefined' ? globalThis : this);
