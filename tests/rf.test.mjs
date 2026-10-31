// Part of the APK.audio project — http://APK.audio — made by Anthony Kuzub
// MIT Licence. Free, for everyone, for ever. Full text in LICENSE at the root.
// The shared RF identities (shared/rf.js) against known values.   node --test tests/
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';

const RF = createRequire(import.meta.url)('../shared/rf.js');
const near = (a, b, tol = 1e-3, what = '') => assert.ok(Math.abs(a - b) <= tol, `${what} ${a} ≠ ${b} (±${tol})`);

test('c is the SI value', () => assert.equal(RF.C, 299792458));

test('the mismatch family', () => {
  // [VSWR, |Γ|, return loss dB, mismatch loss dB, reflected %]
  for (const [vswr, g, rl, ml, pct] of [
    [1.5, 0.2, 13.979, 0.177, 4.0],
    [2.0, 1 / 3, 9.542, 0.512, 11.111],
    [1.2, 0.0909, 20.828, 0.036, 0.826],
    [3.0, 0.5, 6.021, 1.249, 25.0],
  ]) {
    near(RF.gammaFromVswr(vswr), g, 1e-4, `Γ(${vswr})`);
    near(RF.vswrFromGamma(g), vswr, 1e-3, `VSWR(${g})`);
    near(RF.returnLossFromGamma(g), rl, 2e-3, `RL(${g})`);
    near(RF.gammaFromReturnLoss(rl), g, 1e-4, `Γ(RL ${rl})`);
    near(RF.mismatchLossFromGamma(g), ml, 1e-3, `ML(${g})`);
    near(RF.reflectedFraction(g) * 100, pct, 2e-3, `refl(${g})`);
  }
  assert.equal(RF.returnLossFromGamma(0), Infinity);
  assert.equal(RF.vswrFromGamma(1), Infinity);
  near(RF.gammaFromImpedance(75, 50), 0.2, 1e-12);
  near(RF.gammaFromImpedance(25, 50), -1 / 3, 1e-12);
  near(RF.gammaFromPowers(100, 4), 0.2, 1e-12);
  near(RF.gammaFromPowers(100, 400), 1, 1e-12, 'reflected above forward is clamped');
});

test('the power and level family', () => {
  near(RF.dbmToWatt(30), 1, 1e-12);
  near(RF.dbmToWatt(0), 0.001, 1e-15);
  near(RF.wattToDbm(100), 50, 1e-12);
  near(RF.dbmToMilliwatt(10), 10, 1e-12);
  near(RF.milliwattToDbm(0.5), -3.0103, 1e-4);
  assert.equal(RF.dbmToDbw(0), -30);
  assert.equal(RF.dbwToDbm(10), 40);
  near(RF.dbmToVrms(0), 0.22361, 1e-5, '0 dBm into 50 Ω');
  near(RF.dbmToVrms(0, 600), 0.77460, 1e-5, '0 dBm into 600 Ω (0 dBu)');
  near(RF.vrmsToDbm(1), 13.0103, 1e-4, '1 Vrms into 50 Ω');
  near(RF.dbmToDbmv(0), 46.9897, 1e-4);
  near(RF.dbmToDbmv(0, 75), 48.7506, 1e-4);
  near(RF.dbmvToDbm(46.9897), 0, 1e-4);
  near(RF.dbmToDbuv(0), 106.9897, 1e-4);
  near(RF.dbuvToDbm(106.9897), 0, 1e-4);
  near(RF.dbuvToVrms(120), 1, 1e-12);
  // round trips across the family
  for (const dbm of [-90, -30, 0, 17.5, 60]) {
    near(RF.wattToDbm(RF.dbmToWatt(dbm)), dbm, 1e-9);
    near(RF.vrmsToDbm(RF.dbmToVrms(dbm, 75), 75), dbm, 1e-9);
    near(RF.dbuvToDbm(RF.dbmToDbuv(dbm, 75), 75), dbm, 1e-9);
    near(RF.dbmvToDbm(RF.dbmToDbmv(dbm)), dbm, 1e-9);
    near(RF.dbuvToVrms(RF.dbmToDbuv(dbm)), RF.dbmToVrms(dbm), 1e-9, 'dBµV and Vrms agree');
  }
});

test('waves', () => {
  near(RF.wavelength(100e6), 2.99792458, 1e-12, '100 MHz');
  near(RF.wavelength(2.4e9), 0.1249135, 1e-7, '2.4 GHz');
  near(RF.wavelength(100e6, 0.66), 1.97863, 1e-5, 'in coax, vf 0.66');
  near(RF.frequency(RF.wavelength(433.92e6)), 433.92e6, 1e-3);
});
