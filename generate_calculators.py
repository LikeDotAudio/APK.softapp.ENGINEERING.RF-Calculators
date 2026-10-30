import os
import json

# The pages are written beside this script, wherever the checkout is. The old
# absolute path (APK:PODS/POD:APK_THICK/APK:plugin:RF Engineering/) no longer
# exists, so the generator wrote into nothing.
base_dir = os.path.dirname(os.path.abspath(__file__))

template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        :root {{
            --bg-dark: #0f172a;
            --card-bg: #1e293b;
            --card-border: #334155;
            --accent-blue: #38bdf8;
            --accent-cyan: #22d3ee;
            --accent-amber: #f59e0b;
            --accent-rose: #f43f5e;
            --accent-emerald: #10b981;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
        }}
        body {{
            font-family: system-ui, -apple-system, sans-serif;
            background-color: var(--bg-dark);
            color: var(--text-main);
            margin: 0;
            padding: 2rem;
            display: flex;
            justify-content: center;
        }}
        .container {{
            max-width: 1200px;
            width: 100%;
        }}
        .header {{ margin-bottom: 2rem; }}
        .header h1 {{ color: var(--accent-blue); margin-top: 0; }}
        .description-box {{
            border-left: 4px solid var(--accent-blue);
            background-color: rgba(56, 189, 248, 0.1);
            padding: 1rem;
            margin-bottom: 2rem;
            border-radius: 0 0.5rem 0.5rem 0;
        }}
        .grid-split {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 2rem;
            margin-bottom: 2rem;
        }}
        @media (max-width: 768px) {{
            .grid-split {{ grid-template-columns: 1fr; }}
        }}
        .card {{
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 0.5rem;
            padding: 1.5rem;
        }}
        .control-group {{ margin-bottom: 1.5rem; }}
        .control-header {{
            display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;
        }}
        .control-input {{ display: flex; gap: 1rem; align-items: center; }}
        input[type="range"] {{ flex-grow: 1; accent-color: var(--accent-cyan); }}
        input[type="number"] {{
            width: 100px; background-color: var(--bg-dark); border: 1px solid var(--card-border);
            color: var(--text-main); padding: 0.5rem; border-radius: 0.25rem; font-family: monospace;
        }}
        .kpi-grid {{
            display: grid; grid-template-columns: repeat(2, 1fr); gap: 1rem; margin-top: 2rem;
        }}
        .kpi-cell {{
            background-color: var(--bg-dark); border: 1px solid var(--card-border);
            border-radius: 0.5rem; padding: 1rem; text-align: center;
        }}
        .kpi-label {{ color: var(--text-muted); font-size: 0.875rem; margin-bottom: 0.5rem; }}
        .kpi-value {{ font-family: monospace; font-size: 1.25rem; color: var(--accent-amber); }}
        .canvas-wrapper {{
            width: 100%; aspect-ratio: 4/3; background-color: var(--bg-dark);
            border: 1px solid var(--card-border); border-radius: 0.5rem; position: relative;
        }}
        canvas {{ width: 100%; height: 100%; border-radius: 0.5rem; }}
        .formula-section {{
            background-color: var(--card-bg); border: 1px solid var(--card-border);
            border-radius: 0.5rem; padding: 1.5rem; text-align: center;
            font-family: monospace; font-size: 1.25rem; color: var(--accent-emerald);
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{title}</h1>
        </div>
        <div class="description-box">
            <p>{description}</p>
        </div>
        <div class="grid-split">
            <div class="card">
                <h2>Controls</h2>
                <div id="controls">
                    <!-- Controls injected by JS -->
                </div>
                <div class="kpi-grid" id="kpis">
                    <!-- KPIs injected by JS -->
                </div>
            </div>
            <div class="card">
                <h2>Visualization</h2>
                <div class="canvas-wrapper">
                    <canvas id="vizCanvas"></canvas>
                </div>
            </div>
        </div>
        <div class="formula-section">
            {formula}
        </div>
    </div>
    <script>
        const config = {config_json};

        const controlsDiv = document.getElementById('controls');
        const kpisDiv = document.getElementById('kpis');
        const canvas = document.getElementById('vizCanvas');
        const ctx = canvas.getContext('2d');
        
        let state = {{}};
        
        function init() {{
            // Setup canvas resolution
            const resize = () => {{
                const rect = canvas.parentElement.getBoundingClientRect();
                canvas.width = rect.width * window.devicePixelRatio;
                canvas.height = rect.height * window.devicePixelRatio;
                ctx.scale(window.devicePixelRatio, window.devicePixelRatio);
                update();
            }};
            window.addEventListener('resize', resize);
            
            config.controls.forEach(ctrl => {{
                state[ctrl.id] = ctrl.default;
                
                const group = document.createElement('div');
                group.className = 'control-group';
                
                const header = document.createElement('div');
                header.className = 'control-header';
                const label = document.createElement('label');
                label.textContent = ctrl.label;
                header.appendChild(label);
                
                const inputGroup = document.createElement('div');
                inputGroup.className = 'control-input';
                
                const slider = document.createElement('input');
                slider.type = 'range';
                slider.min = ctrl.min;
                slider.max = ctrl.max;
                slider.step = ctrl.step;
                slider.value = ctrl.default;
                
                const num = document.createElement('input');
                num.type = 'number';
                num.min = ctrl.min;
                num.max = ctrl.max;
                num.step = ctrl.step;
                num.value = ctrl.default;
                
                const sync = (val) => {{
                    let v = parseFloat(val);
                    if (isNaN(v)) return;
                    if (v < ctrl.min) v = ctrl.min;
                    if (v > ctrl.max) v = ctrl.max;
                    state[ctrl.id] = v;
                    slider.value = v;
                    num.value = v;
                    update();
                }};
                
                slider.oninput = (e) => sync(e.target.value);
                num.oninput = (e) => sync(e.target.value);
                
                inputGroup.appendChild(slider);
                inputGroup.appendChild(num);
                
                group.appendChild(header);
                group.appendChild(inputGroup);
                controlsDiv.appendChild(group);
            }});
            
            config.kpis.forEach(kpi => {{
                const cell = document.createElement('div');
                cell.className = 'kpi-cell';
                const label = document.createElement('div');
                label.className = 'kpi-label';
                label.textContent = kpi.label;
                const value = document.createElement('div');
                value.className = 'kpi-value';
                value.id = 'kpi-' + kpi.id;
                value.textContent = '-';
                cell.appendChild(label);
                cell.appendChild(value);
                kpisDiv.appendChild(cell);
            }});
            
            setTimeout(resize, 0);
        }}
        
        function update() {{
            const res = config.compute(state);
            config.kpis.forEach(kpi => {{
                document.getElementById('kpi-' + kpi.id).textContent = res[kpi.id];
            }});
            
            const rect = canvas.getBoundingClientRect();
            ctx.clearRect(0, 0, rect.width, rect.height);
            config.draw(ctx, rect.width, rect.height, state, res);
        }}
        
        {compute_and_draw_js}
        
        init();
    </script>
</body>
</html>
"""

calculators = [
    {
        "filename": "Forward-Reflected-Power-to-VSWR-Calculator.html",
        "title": "Forward/Reflected Power to VSWR Calculator",
        "description": "Calculate VSWR and Reflection Coefficient (Γ) from Forward and Reflected Power.",
        "formula": "VSWR = (1+√(Pref/Pfwd))/(1-√(Pref/Pfwd))",
        "config": {
            "controls": [
                {"id": "pfwd", "label": "Forward Power (W)", "min": 1, "max": 100000, "step": 1, "default": 100},
                {"id": "pref", "label": "Reflected Power (W)", "min": 0, "max": 100000, "step": 0.1, "default": 10}
            ],
            "kpis": [
                {"id": "vswr", "label": "VSWR"},
                {"id": "rl", "label": "Return Loss (dB)"},
                {"id": "gamma", "label": "Reflection Coeff (Γ)"},
                {"id": "ml", "label": "Mismatch Loss (dB)"}
            ]
        },
        "js": """
        config.compute = function(s) {
            let pref = s.pref;
            let pfwd = s.pfwd;
            if (pref > pfwd) pref = pfwd; // clamp
            const gamma = Math.sqrt(pref / pfwd);
            const vswr = (1 + gamma) / (1 - gamma + 1e-9);
            const rl = gamma > 0 ? -20 * Math.log10(gamma) : 999;
            const ml = -10 * Math.log10(1 - gamma*gamma + 1e-9);
            return {
                vswr: vswr.toFixed(3),
                rl: rl > 100 ? "∞" : rl.toFixed(2),
                gamma: gamma.toFixed(3),
                ml: ml.toFixed(3)
            };
        };
        config.draw = function(ctx, w, h, s, r) {
            const vswr = parseFloat(r.vswr) || 1;
            const gamma = parseFloat(r.gamma) || 0;
            ctx.strokeStyle = '#334155'; ctx.beginPath();
            ctx.moveTo(0, h/2); ctx.lineTo(w, h/2); ctx.stroke();
            
            ctx.strokeStyle = '#22d3ee'; ctx.lineWidth = 2; ctx.beginPath();
            for(let i=0; i<=w; i++) {
                const x = i;
                const phase = (x / w) * Math.PI * 4; // 2 wavelengths
                const env = 1 + gamma * Math.cos(phase);
                const y = h/2 - (env / (1+gamma)) * (h/3);
                if(i===0) ctx.moveTo(x,y); else ctx.lineTo(x,y);
            }
            ctx.stroke();
            ctx.strokeStyle = '#38bdf8'; ctx.beginPath();
            for(let i=0; i<=w; i++) {
                const x = i;
                const phase = (x / w) * Math.PI * 4;
                const env = 1 - gamma * Math.cos(phase);
                const y = h/2 + (env / (1+gamma)) * (h/3);
                if(i===0) ctx.moveTo(x,y); else ctx.lineTo(x,y);
            }
            ctx.stroke();
        };
        """
    },
    {
        "filename": "Reflection-Coefficient-Calculator.html",
        "title": "Reflection Coefficient Calculator",
        "description": "Calculate Reflection Coefficient (Γ) from Load Impedance (ZL) and Characteristic Impedance (Z₀).",
        "formula": "Γ = (ZL-Z₀)/(ZL+Z₀)",
        "config": {
            "controls": [
                {"id": "zl_real", "label": "ZL Real (Ω)", "min": 1, "max": 500, "step": 1, "default": 50},
                {"id": "zl_imag", "label": "ZL Imaginary (Ω)", "min": -500, "max": 500, "step": 1, "default": 0},
                {"id": "z0", "label": "Z₀ (Ω)", "min": 1, "max": 500, "step": 1, "default": 50}
            ],
            "kpis": [
                {"id": "gamma_mag", "label": "|Γ|"},
                {"id": "gamma_ang", "label": "Angle (deg)"},
                {"id": "vswr", "label": "VSWR"},
                {"id": "rl", "label": "Return Loss (dB)"}
            ]
        },
        "js": """
        config.compute = function(s) {
            const zr = s.zl_real, zi = s.zl_imag, z0 = s.z0;
            const numR = zr - z0, numI = zi;
            const denR = zr + z0, denI = zi;
            const denMag2 = denR*denR + denI*denI;
            const gammaR = (numR*denR + numI*denI) / denMag2;
            const gammaI = (numI*denR - numR*denI) / denMag2;
            
            const mag = Math.sqrt(gammaR*gammaR + gammaI*gammaI);
            const ang = Math.atan2(gammaI, gammaR) * 180 / Math.PI;
            const vswr = (1 + mag) / (1 - mag + 1e-9);
            const rl = mag > 0 ? -20 * Math.log10(mag) : 999;
            
            return {
                gamma_mag: mag.toFixed(3),
                gamma_ang: ang.toFixed(1),
                vswr: vswr.toFixed(3),
                rl: rl > 100 ? "∞" : rl.toFixed(2),
                gammaR: gammaR, gammaI: gammaI
            };
        };
        config.draw = function(ctx, w, h, s, r) {
            const cx = w/2, cy = h/2;
            const radius = Math.min(w, h)/2 - 10;
            
            ctx.strokeStyle = '#334155'; ctx.beginPath();
            ctx.arc(cx, cy, radius, 0, 2*Math.PI); ctx.stroke();
            ctx.beginPath(); ctx.moveTo(cx-radius, cy); ctx.lineTo(cx+radius, cy); ctx.stroke();
            
            // Plot gamma
            const gx = cx + r.gammaR * radius;
            const gy = cy - r.gammaI * radius;
            
            ctx.fillStyle = '#f59e0b'; ctx.beginPath();
            ctx.arc(gx, gy, 5, 0, 2*Math.PI); ctx.fill();
        };
        """
    },
    {
        "filename": "Reflection-Coefficient-to-Return-Loss-Calculator.html",
        "title": "Reflection Coefficient to Return Loss Calculator",
        "description": "Convert Reflection Coefficient (|Γ|) to Return Loss (dB).",
        "formula": "RL = -20×log₁₀(|Γ|)",
        "config": {
            "controls": [
                {"id": "gamma", "label": "|Γ|", "min": 0, "max": 0.999, "step": 0.001, "default": 0.1}
            ],
            "kpis": [
                {"id": "rl", "label": "Return Loss (dB)"},
                {"id": "vswr", "label": "VSWR"},
                {"id": "ml", "label": "Mismatch Loss (dB)"},
                {"id": "ref_pct", "label": "Reflected %"}
            ]
        },
        "js": """
        config.compute = function(s) {
            const g = s.gamma;
            const rl = g > 0 ? -20 * Math.log10(g) : 999;
            const vswr = (1 + g) / (1 - g);
            const ml = -10 * Math.log10(1 - g*g);
            return {
                rl: rl > 100 ? "∞" : rl.toFixed(2),
                vswr: vswr.toFixed(3),
                ml: ml.toFixed(3),
                ref_pct: (g*g*100).toFixed(2) + "%"
            };
        };
        config.draw = function(ctx, w, h, s, r) {
            ctx.strokeStyle = '#334155'; ctx.beginPath();
            ctx.moveTo(40, 20); ctx.lineTo(40, h-20); ctx.lineTo(w-20, h-20); ctx.stroke();
            
            ctx.strokeStyle = '#22d3ee'; ctx.lineWidth = 2; ctx.beginPath();
            for(let i=0; i<=100; i++) {
                let gx = i / 100;
                let rval = gx > 0 ? -20 * Math.log10(gx) : 50;
                if (rval > 50) rval = 50;
                let x = 40 + gx * (w - 60);
                let y = (h - 20) - (rval / 50) * (h - 40);
                if (i===0) ctx.moveTo(x,y); else ctx.lineTo(x,y);
            }
            ctx.stroke();
            
            let g = s.gamma;
            let rv = g > 0 ? -20 * Math.log10(g) : 50;
            if (rv > 50) rv = 50;
            let px = 40 + g * (w - 60);
            let py = (h - 20) - (rv / 50) * (h - 40);
            ctx.fillStyle = '#f59e0b'; ctx.beginPath(); ctx.arc(px, py, 5, 0, 2*Math.PI); ctx.fill();
        };
        """
    },
    {
        "filename": "Reflection-Coefficient-to-VSWR-Calculator.html",
        "title": "Reflection Coefficient to VSWR Calculator",
        "description": "Convert Reflection Coefficient (|Γ|) to VSWR.",
        "formula": "VSWR = (1+|Γ|)/(1-|Γ|)",
        "config": {
            "controls": [
                {"id": "gamma", "label": "|Γ|", "min": 0, "max": 0.99, "step": 0.01, "default": 0.33}
            ],
            "kpis": [
                {"id": "vswr", "label": "VSWR"},
                {"id": "rl", "label": "Return Loss (dB)"},
                {"id": "ml", "label": "Mismatch Loss (dB)"},
                {"id": "dummy", "label": "-"}
            ]
        },
        "js": """
        config.compute = function(s) {
            const g = s.gamma;
            const vswr = (1 + g) / (1 - g);
            const rl = g > 0 ? -20 * Math.log10(g) : 999;
            const ml = -10 * Math.log10(1 - g*g);
            return {
                vswr: vswr.toFixed(3),
                rl: rl > 100 ? "∞" : rl.toFixed(2),
                ml: ml.toFixed(3),
                dummy: ""
            };
        };
        config.draw = function(ctx, w, h, s, r) {
            ctx.strokeStyle = '#334155'; ctx.beginPath();
            ctx.moveTo(40, 20); ctx.lineTo(40, h-20); ctx.lineTo(w-20, h-20); ctx.stroke();
            
            ctx.strokeStyle = '#22d3ee'; ctx.lineWidth = 2; ctx.beginPath();
            for(let i=0; i<=99; i++) {
                let gx = i / 100;
                let vw = (1+gx)/(1-gx);
                if (vw > 20) vw = 20;
                let x = 40 + gx * (w - 60);
                let y = (h - 20) - ((vw-1) / 19) * (h - 40);
                if (i===0) ctx.moveTo(x,y); else ctx.lineTo(x,y);
            }
            ctx.stroke();
            
            let g = s.gamma;
            let vw = (1+g)/(1-g);
            if(vw>20) vw=20;
            let px = 40 + g * (w - 60);
            let py = (h - 20) - ((vw-1) / 19) * (h - 40);
            ctx.fillStyle = '#f59e0b'; ctx.beginPath(); ctx.arc(px, py, 5, 0, 2*Math.PI); ctx.fill();
        };
        """
    },
    {
        "filename": "Return-Loss-to-Reflection-Coefficient-Calculator.html",
        "title": "Return Loss to Reflection Coefficient Calculator",
        "description": "Convert Return Loss (dB) to Reflection Coefficient (|Γ|).",
        "formula": "|Γ| = 10^(-RL/20)",
        "config": {
            "controls": [
                {"id": "rl", "label": "Return Loss (dB)", "min": 0, "max": 50, "step": 0.1, "default": 20}
            ],
            "kpis": [
                {"id": "gamma", "label": "|Γ|"},
                {"id": "vswr", "label": "VSWR"},
                {"id": "ml", "label": "Mismatch Loss (dB)"},
                {"id": "ref_pct", "label": "Reflected %"}
            ]
        },
        "js": """
        config.compute = function(s) {
            const rl = s.rl;
            const g = Math.pow(10, -rl/20);
            const vswr = (1 + g) / (1 - g + 1e-9);
            const ml = -10 * Math.log10(1 - g*g + 1e-9);
            return {
                gamma: g.toFixed(4),
                vswr: vswr.toFixed(3),
                ml: ml.toFixed(3),
                ref_pct: (g*g*100).toFixed(2) + "%"
            };
        };
        config.draw = function(ctx, w, h, s, r) {
            ctx.strokeStyle = '#334155'; ctx.beginPath();
            ctx.moveTo(40, 20); ctx.lineTo(40, h-20); ctx.lineTo(w-20, h-20); ctx.stroke();
            
            ctx.strokeStyle = '#22d3ee'; ctx.lineWidth = 2; ctx.beginPath();
            for(let i=0; i<=50; i+=0.5) {
                let rval = i;
                let g = Math.pow(10, -rval/20);
                let x = 40 + (rval/50) * (w - 60);
                let y = (h - 20) - g * (h - 40);
                if (i===0) ctx.moveTo(x,y); else ctx.lineTo(x,y);
            }
            ctx.stroke();
            
            let rl = s.rl;
            let g = Math.pow(10, -rl/20);
            let px = 40 + (rl/50) * (w - 60);
            let py = (h - 20) - g * (h - 40);
            ctx.fillStyle = '#f59e0b'; ctx.beginPath(); ctx.arc(px, py, 5, 0, 2*Math.PI); ctx.fill();
        };
        """
    },
    {
        "filename": "Return-Loss-to-VSWR-Calculator.html",
        "title": "Return Loss to VSWR Calculator",
        "description": "Convert Return Loss (dB) to VSWR.",
        "formula": "VSWR = (1+10^(-RL/20))/(1-10^(-RL/20))",
        "config": {
            "controls": [
                {"id": "rl", "label": "Return Loss (dB)", "min": 0, "max": 50, "step": 0.1, "default": 20}
            ],
            "kpis": [
                {"id": "vswr", "label": "VSWR"},
                {"id": "gamma", "label": "|Γ|"},
                {"id": "ml", "label": "Mismatch Loss (dB)"},
                {"id": "dummy", "label": "-"}
            ]
        },
        "js": """
        config.compute = function(s) {
            const rl = s.rl;
            const g = Math.pow(10, -rl/20);
            const vswr = (1 + g) / (1 - g + 1e-9);
            const ml = -10 * Math.log10(1 - g*g + 1e-9);
            return {
                vswr: vswr.toFixed(3),
                gamma: g.toFixed(4),
                ml: ml.toFixed(3),
                dummy: ""
            };
        };
        config.draw = function(ctx, w, h, s, r) {
            ctx.strokeStyle = '#334155'; ctx.beginPath();
            ctx.moveTo(40, 20); ctx.lineTo(40, h-20); ctx.lineTo(w-20, h-20); ctx.stroke();
            
            ctx.strokeStyle = '#22d3ee'; ctx.lineWidth = 2; ctx.beginPath();
            for(let i=0; i<=50; i+=0.5) {
                let rval = i;
                let g = Math.pow(10, -rval/20);
                let vw = (1+g)/(1-g);
                if (vw > 20) vw = 20;
                let x = 40 + (rval/50) * (w - 60);
                let y = (h - 20) - ((vw-1)/19) * (h - 40);
                if (i===0) ctx.moveTo(x,y); else ctx.lineTo(x,y);
            }
            ctx.stroke();
            
            let rl = s.rl;
            let vw = parseFloat(r.vswr);
            if(vw>20) vw=20;
            let px = 40 + (rl/50) * (w - 60);
            let py = (h - 20) - ((vw-1)/19) * (h - 40);
            ctx.fillStyle = '#f59e0b'; ctx.beginPath(); ctx.arc(px, py, 5, 0, 2*Math.PI); ctx.fill();
        };
        """
    },
    {
        "filename": "VSWR-Calculator.html",
        "title": "VSWR Calculator",
        "description": "Complete VSWR calculator for RF engineering. Converts VSWR to all related mismatch parameters.",
        "formula": "VSWR = (1+|Γ|)/(1-|Γ|)",
        "config": {
            "controls": [
                {"id": "vswr", "label": "VSWR", "min": 1, "max": 20, "step": 0.01, "default": 1.5}
            ],
            "kpis": [
                {"id": "gamma", "label": "|Γ|"},
                {"id": "rl", "label": "Return Loss (dB)"},
                {"id": "ml", "label": "Mismatch Loss (dB)"},
                {"id": "ref_pct", "label": "Reflected %"},
                {"id": "vratio", "label": "Vmax/Vmin Ratio"}
            ]
        },
        "js": """
        config.compute = function(s) {
            const vswr = s.vswr;
            const g = (vswr - 1) / (vswr + 1);
            const rl = g > 0 ? -20 * Math.log10(g) : 999;
            const ml = -10 * Math.log10(1 - g*g);
            return {
                gamma: g.toFixed(4),
                rl: rl > 100 ? "∞" : rl.toFixed(2),
                ml: ml.toFixed(3),
                ref_pct: (g*g*100).toFixed(2) + "%",
                vratio: vswr.toFixed(2)
            };
        };
        config.draw = function(ctx, w, h, s, r) {
            const vswr = s.vswr;
            const gamma = (vswr - 1) / (vswr + 1);
            
            ctx.strokeStyle = '#334155'; ctx.beginPath();
            ctx.moveTo(0, h/2); ctx.lineTo(w, h/2); ctx.stroke();
            
            let time = Date.now() / 1000;
            
            ctx.strokeStyle = '#22d3ee'; ctx.lineWidth = 2; ctx.beginPath();
            for(let i=0; i<=w; i++) {
                const x = i;
                const pos = (x / w) * Math.PI * 4;
                const v = Math.cos(pos - time*5) + gamma * Math.cos(pos + time*5);
                const y = h/2 - (v / 2) * (h/3);
                if(i===0) ctx.moveTo(x,y); else ctx.lineTo(x,y);
            }
            ctx.stroke();
            
            ctx.strokeStyle = '#f59e0b'; ctx.setLineDash([5, 5]); ctx.beginPath();
            for(let i=0; i<=w; i++) {
                const pos = (i / w) * Math.PI * 4;
                const env = 1 + gamma * Math.cos(2*pos);
                const y = h/2 - (env / 2) * (h/3);
                if(i===0) ctx.moveTo(i,y); else ctx.lineTo(i,y);
            }
            ctx.stroke();
            ctx.setLineDash([]);
            
            requestAnimationFrame(() => update());
        };
        """
    },
    {
        "filename": "VSWR-to-Reflection-Coefficient-Calculator.html",
        "title": "VSWR to Reflection Coefficient Calculator",
        "description": "Convert VSWR to Reflection Coefficient (|Γ|).",
        "formula": "|Γ| = (VSWR-1)/(VSWR+1)",
        "config": {
            "controls": [
                {"id": "vswr", "label": "VSWR", "min": 1, "max": 20, "step": 0.01, "default": 1.5}
            ],
            "kpis": [
                {"id": "gamma", "label": "|Γ|"},
                {"id": "rl", "label": "Return Loss (dB)"},
                {"id": "ml", "label": "Mismatch Loss (dB)"},
                {"id": "dummy", "label": "-"}
            ]
        },
        "js": """
        config.compute = function(s) {
            const v = s.vswr;
            const g = (v - 1) / (v + 1);
            const rl = g > 0 ? -20 * Math.log10(g) : 999;
            const ml = -10 * Math.log10(1 - g*g);
            return {
                gamma: g.toFixed(4),
                rl: rl > 100 ? "∞" : rl.toFixed(2),
                ml: ml.toFixed(3),
                dummy: ""
            };
        };
        config.draw = function(ctx, w, h, s, r) {
            ctx.strokeStyle = '#334155'; ctx.beginPath();
            ctx.moveTo(40, 20); ctx.lineTo(40, h-20); ctx.lineTo(w-20, h-20); ctx.stroke();
            
            ctx.strokeStyle = '#22d3ee'; ctx.lineWidth = 2; ctx.beginPath();
            for(let i=1; i<=20; i+=0.1) {
                let v = i;
                let g = (v - 1) / (v + 1);
                let x = 40 + ((v-1)/19) * (w - 60);
                let y = (h - 20) - g * (h - 40);
                if (i===1) ctx.moveTo(x,y); else ctx.lineTo(x,y);
            }
            ctx.stroke();
            
            let v = s.vswr;
            let g = (v - 1) / (v + 1);
            let px = 40 + ((v-1)/19) * (w - 60);
            let py = (h - 20) - g * (h - 40);
            ctx.fillStyle = '#f59e0b'; ctx.beginPath(); ctx.arc(px, py, 5, 0, 2*Math.PI); ctx.fill();
        };
        """
    },
    {
        "filename": "VSWR-to-Return-Loss-Calculator.html",
        "title": "VSWR to Return Loss Calculator",
        "description": "Convert VSWR to Return Loss (dB).",
        "formula": "RL = 20×log₁₀((VSWR+1)/(VSWR-1))",
        "config": {
            "controls": [
                {"id": "vswr", "label": "VSWR", "min": 1.01, "max": 20, "step": 0.01, "default": 1.5}
            ],
            "kpis": [
                {"id": "rl", "label": "Return Loss (dB)"},
                {"id": "gamma", "label": "|Γ|"},
                {"id": "ml", "label": "Mismatch Loss (dB)"},
                {"id": "dummy", "label": "-"}
            ]
        },
        "js": """
        config.compute = function(s) {
            const v = s.vswr;
            const g = (v - 1) / (v + 1);
            const rl = 20 * Math.log10((v + 1) / (v - 1));
            const ml = -10 * Math.log10(1 - g*g);
            return {
                rl: rl.toFixed(2),
                gamma: g.toFixed(4),
                ml: ml.toFixed(3),
                dummy: ""
            };
        };
        config.draw = function(ctx, w, h, s, r) {
            ctx.strokeStyle = '#334155'; ctx.beginPath();
            ctx.moveTo(40, 20); ctx.lineTo(40, h-20); ctx.lineTo(w-20, h-20); ctx.stroke();
            
            ctx.strokeStyle = '#22d3ee'; ctx.lineWidth = 2; ctx.beginPath();
            for(let i=1.01; i<=20; i+=0.1) {
                let v = i;
                let rval = 20 * Math.log10((v + 1) / (v - 1));
                if (rval > 50) rval = 50;
                let x = 40 + ((v-1)/19) * (w - 60);
                let y = (h - 20) - (rval/50) * (h - 40);
                if (i<=1.05) ctx.moveTo(x,y); else ctx.lineTo(x,y); // close enough
            }
            ctx.stroke();
            
            let v = s.vswr;
            let rval = 20 * Math.log10((v + 1) / (v - 1));
            if (rval > 50) rval = 50;
            let px = 40 + ((v-1)/19) * (w - 60);
            let py = (h - 20) - (rval/50) * (h - 40);
            ctx.fillStyle = '#f59e0b'; ctx.beginPath(); ctx.arc(px, py, 5, 0, 2*Math.PI); ctx.fill();
        };
        """
    }
]

for calc in calculators:
    path = os.path.join(base_dir, calc["filename"])
    content = template.format(
        title=calc["title"],
        description=calc["description"],
        formula=calc["formula"],
        config_json=json.dumps(calc["config"]),
        compute_and_draw_js=calc["js"]
    )
    with open(path, 'w') as f:
        f.write(content)

print("Generated 9 calculators successfully.")
