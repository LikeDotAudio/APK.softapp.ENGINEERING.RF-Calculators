// Part of the APK.audio project — http://APK.audio — made by Anthony Kuzub
// MIT Licence. Free, for everyone, for ever. Full text in LICENSE at the root.
//
// Every calculator page, two ways:
//   - its source: it links the one shell (shared/calc.css, rf.js, calc.js) and
//     carries no private palette — always run;
//   - its result: loaded in headless Chrome at its default inputs, it throws
//     nothing (calc.js shows any error as .calc-error) and no KPI reads NaN or
//     undefined; a few pages are also held to known values. Skipped when no
//     Chrome/Chromium is installed (CHROME=/path/to/chrome to name one).
//
//   node --test tests/*.test.mjs
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { execFile } from 'node:child_process';
import { existsSync, mkdtempSync, readdirSync, readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { promisify } from 'node:util';
import { pathToFileURL } from 'node:url';

const ROOT = resolve(import.meta.dirname, '..');
const PAGES = readdirSync(ROOT).filter((f) => f.endsWith('.html') && f !== 'index.html').sort();
const run = promisify(execFile);

const CHROME = [process.env.CHROME, '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser',
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find((p) => p && existsSync(p));

test('every page links the one shell and keeps no palette of its own', () => {
  assert.ok(PAGES.length >= 120, `${PAGES.length} pages`);
  for (const f of PAGES) {
    const s = readFileSync(join(ROOT, f), 'utf8');
    assert.match(s, /<link rel="stylesheet" href="shared\/calc\.css">/, `${f}: no shared/calc.css`);
    assert.match(s, /<script src="shared\/rf\.js"><\/script>\s*<script src="shared\/calc\.js"><\/script>/, `${f}: no rf.js + calc.js`);
    assert.doesNotMatch(s, /--bg-dark:\s*#/, `${f}: a private palette`);
    assert.doesNotMatch(s.replace(/<div[^>]*>[^<]*<\/div>/g, ''), /\b299792458\b/, `${f}: c typed again (use RF.C)`);
  }
});

/** The page's DOM after its scripts ran, at its default inputs. */
async function rendered(page) {
  const { stdout } = await run(CHROME, ['--headless=new', '--disable-gpu', '--no-sandbox', `--user-data-dir=${mkdtempSync(join(tmpdir(), 'rfcalc-'))}`,
    '--virtual-time-budget=3000', '--dump-dom', pathToFileURL(join(ROOT, page)).href], { timeout: 60000, maxBuffer: 1 << 26 });
  return stdout;
}
const text = (dom) => dom.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/g, '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');
const byId = (dom, id) => (dom.match(new RegExp(`id="${id}"[^>]*>([^<]*)<`)) || [])[1]?.trim();

test('every page runs clean at its defaults', { skip: CHROME ? false : 'no Chrome/Chromium (set CHROME=)', timeout: 600000 }, async () => {
  const bad = [];
  for (let i = 0; i < PAGES.length; i += 8) {
    await Promise.all(PAGES.slice(i, i + 8).map(async (f) => {
      const dom = await rendered(f);
      const err = dom.match(/class="calc-error"[^>]*>([^<]*)/);
      if (err) bad.push(`${f}: ${err[1]}`);
      const kpis = [...dom.matchAll(/class="kpi-value"[^>]*>([\s\S]*?)<\/div>/g)].map((m) => text(m[1]).trim());
      for (const k of kpis) if (/\bNaN\b|undefined/.test(k)) bad.push(`${f}: KPI reads "${k}"`);
    }));
  }
  assert.deepEqual(bad, []);
});

// Known answers at a page's default inputs (the shared identities, seen through the page).
const KNOWN = {
  'VSWR-Calculator.html': { 'kpi-gamma': '0.2000', 'kpi-rl': '13.98', 'kpi-ml': '0.177', 'kpi-ref_pct': '4.00%' },
  'VSWR-to-Return-Loss-Calculator.html': { 'kpi-rl': '13.98' },
};

test('pages give the known answers at their defaults', { skip: CHROME ? false : 'no Chrome/Chromium (set CHROME=)', timeout: 120000 }, async () => {
  for (const [page, want] of Object.entries(KNOWN)) {
    const dom = await rendered(page);
    for (const [id, v] of Object.entries(want)) assert.equal(byId(dom, id), v, `${page} #${id}`);
  }
});
