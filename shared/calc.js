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
     leaving a KPI frozen on its last value; tests/pages.test.mjs reads it. */
(function () {
  'use strict';

  function showError(msg) {
    if (!document.body) return;
    let box = document.querySelector('.calc-error');
    if (!box) {
      box = document.createElement('div');
      box.className = 'calc-error';
      box.setAttribute('role', 'alert');
      document.body.appendChild(box);
    }
    box.textContent = `This calculator hit an error: ${msg}`;
  }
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
