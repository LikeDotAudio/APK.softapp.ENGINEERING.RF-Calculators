/* Part of the APK.audio project — http://APK.audio — made by Anthony Kuzub
   MIT Licence. Free, for everyone, for ever. Full text in LICENSE at the root.

   calc.js — THE CALCULATOR RUNTIME, ONCE. Every page loads it after rf.js:
       <script src="shared/rf.js"></script>
       <script src="shared/calc.js"></script>
   and gets window.Calc:

   - Calc.mount(config): the data-driven calculator the generator's pages are
     (generate_calculators.py). config = { controls: [{id, label, min, max,
     step, default}], kpis: [{id, label}], compute(state) -> {kpiId: text},
     draw(ctx, w, h, state, result) }. It builds the slider + number pairs
     into #controls and the KPI cells into #kpis, sizes #vizCanvas to its
     wrapper at the device pixel ratio, and recomputes on every input.
   - An error a page throws is shown on the page (.calc-error) instead of
     leaving a KPI frozen on its last value; tests/pages.test.mjs reads it.
     With the SDK loaded (vendor/apk-softapp, the two tags after this one) it
     is drawn as what happened / why / do this inside that same box.
   - The ? help (F1): each page's inputs (its labelled controls), outputs (its
     KPI cells and the plot) and controls, read from the page itself once it
     has loaded, through APKSoftapp.describe. */
(function () {
  'use strict';

  // calc.js shows a page's errors itself (.calc-error); the SDK, loaded after
  // this file, must not draw a second card for the same error.
  window.APK_SOFTAPP_GUARD = false;

  const FIX = ['Move the control you changed last back to a value inside its slider range.',
    'Reload the page to start again from the defaults.'];

  function showError(msg) {
    if (!document.body) return;
    let box = document.querySelector('.calc-error');
    if (!box) {
      box = document.createElement('div');
      box.className = 'calc-error';
      box.setAttribute('role', 'alert');
      document.body.appendChild(box);
    }
    const S = window.APKSoftapp;
    if (S && S.showProblem) {
      S.showProblem('script_error', { into: box, subject: document.title, detail: `This calculator hit an error: ${msg}`, fix: FIX });
      return;
    }
    box.textContent = `This calculator hit an error: ${msg}`;
  }

  const textOf = (el) => (el ? el.textContent.replace(/\s+/g, ' ').trim() : '');

  /* What this page reads, writes and lets you do — from its own DOM. */
  function describePage() {
    const S = window.APKSoftapp;
    if (!S || !S.describe) return;
    const inputs = [];
    const seen = new Set();
    for (const g of document.querySelectorAll('.control-group, .input-group, .form-group')) {
      const name = textOf(g.querySelector('label'));
      if (!name || seen.has(name)) continue;
      seen.add(name);
      const field = g.querySelector('input[type="number"], input, select');
      const unit = textOf(g.querySelector('.control-header span, .unit'));
      const range = field && field.min !== '' && field.max !== '' ? `${field.min} to ${field.max}` : '';
      inputs.push({ name, from: [unit, range].filter(Boolean).join(', ') || 'typed or dragged here', kind: 'value' });
    }
    const outputs = [...document.querySelectorAll('.kpi-label')].map((l) => ({ name: textOf(l), to: 'shown on this page', kind: 'value' }));
    if (document.querySelector('canvas')) outputs.push({ name: 'Plot', to: 'drawn from the inputs, on this page', kind: 'image' });
    const does = textOf(document.querySelector('.description-box p, .description-box, .description, .header p'));
    S.describe({
      name: document.title,
      does: does || 'An RF calculator: change an input and every result updates at once. Nothing is saved or sent anywhere.',
      inputs,
      outputs,
      controls: [
        { name: 'Slider', how: 'drag to change a value inside its range' },
        { name: 'Number box', how: 'type an exact value; the slider follows' },
        { name: 'Theory link', how: "where a page has one, opens the formula's notes" },
      ],
      problems: ['bad_input', 'out_of_range', 'script_error'],
    });
  }
  if (document.readyState === 'complete') setTimeout(describePage, 0);
  else window.addEventListener('load', describePage);
  window.addEventListener('error', (e) => showError(e.message || String(e.error)));
  window.addEventListener('unhandledrejection', (e) => showError(String(e.reason)));

  function control(ctrl, state, onChange) {
    const group = document.createElement('div');
    group.className = 'control-group';
    const header = document.createElement('div');
    header.className = 'control-header';
    const label = document.createElement('label');
    label.textContent = ctrl.label;
    header.appendChild(label);

    const inputs = document.createElement('div');
    inputs.className = 'control-input';
    const slider = document.createElement('input');
    const num = document.createElement('input');
    for (const [el, type] of [[slider, 'range'], [num, 'number']]) {
      el.type = type;
      el.min = ctrl.min;
      el.max = ctrl.max;
      el.step = ctrl.step;
      el.value = ctrl.default;
    }
    num.setAttribute('aria-label', ctrl.label);
    slider.setAttribute('aria-label', ctrl.label);

    const sync = (val) => {
      let v = parseFloat(val);
      if (Number.isNaN(v)) return;
      v = Math.min(ctrl.max, Math.max(ctrl.min, v));
      state[ctrl.id] = v;
      slider.value = v;
      num.value = v;
      onChange();
    };
    slider.oninput = (e) => sync(e.target.value);
    num.oninput = (e) => sync(e.target.value);

    inputs.append(slider, num);
    group.append(header, inputs);
    return group;
  }

  function mount(config) {
    const controlsDiv = document.getElementById('controls');
    const kpisDiv = document.getElementById('kpis');
    const canvas = document.getElementById('vizCanvas');
    const ctx = canvas.getContext('2d');
    const state = {};

    const update = () => {
      const res = config.compute(state);
      for (const kpi of config.kpis) document.getElementById(`kpi-${kpi.id}`).textContent = res[kpi.id];
      const rect = canvas.getBoundingClientRect();
      ctx.clearRect(0, 0, rect.width, rect.height);
      config.draw(ctx, rect.width, rect.height, state, res);
    };

    for (const ctrl of config.controls) {
      state[ctrl.id] = ctrl.default;
      controlsDiv.appendChild(control(ctrl, state, update));
    }
    for (const kpi of config.kpis) {
      const cell = document.createElement('div');
      cell.className = 'kpi-cell';
      const label = document.createElement('div');
      label.className = 'kpi-label';
      label.textContent = kpi.label;
      const value = document.createElement('div');
      value.className = 'kpi-value';
      value.id = `kpi-${kpi.id}`;
      value.textContent = '-';
      cell.append(label, value);
      kpisDiv.appendChild(cell);
    }

    const resize = () => {
      const rect = canvas.parentElement.getBoundingClientRect();
      canvas.width = rect.width * window.devicePixelRatio;
      canvas.height = rect.height * window.devicePixelRatio;
      ctx.setTransform(window.devicePixelRatio, 0, 0, window.devicePixelRatio, 0, 0);
      update();
    };
    window.addEventListener('resize', resize);
    setTimeout(resize, 0);
    return { state, update };
  }

  window.Calc = Object.freeze({ mount, showError });
})();
