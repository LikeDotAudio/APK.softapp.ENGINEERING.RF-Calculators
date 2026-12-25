# ENGINEERING.RF-Calculators

Documentation: [Manual](Documentation/%F0%9F%A7%A9Manual%20and%20Artifacts/MANUAL.md) · [Contracts](Documentation/%F0%9F%A4%9DStandards%20and%20Protocols/CONTRACTS.md) · [Character](Documentation/%F0%9F%8F%9BPhilosophy/CHARACTER.md) · [Development ideas](Documentation/%F0%9F%92%A1Notes%20and%20Ideas/DEVELOPMENT-IDEAS.md)

123 self-contained HTML calculators for RF, microwave and broadcast engineering (antennas,
microstrip and waveguide, coax, VSWR and impedance, attenuators, radar, propagation, unit
conversion), opened from `index.html`, with 64 Markdown write-ups of the theory beside them. The
pages need no server, no network and no install. They share one shell: `shared/calc.css` (look and
layout, the OS shell's theme in dark and light), `shared/rf.js` (the RF identities) and
`shared/calc.js` (runtime and error banner).

```bash
npm test                          # index check + node tests (rf identities, every page in headless Chrome)
python3 tools/build_index.py      # after adding a page: file it in catalog.json, then this writes index.html
```

- [Principles](Documentation/🏛Philosophy/PRINCIPLES.md) — the rules it keeps, and where it breaks them.
- [Architecture](Documentation/🧩Manual and Artifacts/ARCHITECTURE.md) — how it is opened, its parts, and what a page does with an input.
- [Delivery](Documentation/🌍Publishing/DELIVERY.md) — the repository, what the images carry, and where it lands.

Remote: https://github.com/LikeDotAudio/APK.softapp.ENGINEERING.RF-Calculators

<!-- wiki:smoke -->
**Smoke test** — ✅ PASS 2/2 since 2026-11-12 00:40 EST — [results](Documentation/%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md)
<!-- /wiki:smoke -->
