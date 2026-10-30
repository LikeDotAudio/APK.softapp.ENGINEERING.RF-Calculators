# ENGINEERING.RF-Calculators delivery

- **Repository:** https://github.com/LikeDotAudio/APK.softapp.ENGINEERING.RF-Calculators (private),
  a submodule of the APK.audio monorepo at
  `PODS/POD.THIN/Softapps/HARDWARE_AND_NETWORK/ENGINEERING.RF-Calculators`.
- **Build:** nothing to build. The pages are the deliverable. `generate_calculators.py` is a
  developer tool for nine of them and does not run in any build.
- **Images:** `PODS/POD.THIN/WEB.Frontend-Assets/Docker/Dockerfile` copies the whole
  `PODS/POD.THIN/Softapps` tree to `/srv/www/Softapps` (web-static) and links it as
  `/srv/www/APK:Softapps`. The root `.dockerignore` drops `PODS/POD.THIN/Softapps/**/*.py`
  (`.dockerignore:81`), so the generator never reaches an image; the `.html`, `.md` and
  `display.json` files do. `PODS/POD.THICK/NODE.BareMetal/Docker/Dockerfile` also copies the
  Softapps tree into its build stage, for another crate, and does not serve it. Storage-Portal
  (`DATABASE.server.SQL`, :8080) no longer carries a copy: its nginx proxies `/APK:Softapps/` and
  `/Softapps/` to web-static (PLAN-3421.01,
  `PODS/POD.database/DATABASE.server.SQL/Docker/Dockerfile:35`).
- **Where it lands:** `/APK:Softapps/HARDWARE_AND_NETWORK/ENGINEERING.RF-Calculators/index.html` on
  web-static, and the same path through :8080.
- **After an edit:** run `PODS/POD.manager/MANAGER.Docktor/K8/up-stack.sh WEB.Frontend-Assets`.
  A `DATABASE.server.SQL` rebuild is no longer needed for Softapps since PLAN-3421.01. Commit in
  this repository, then bump the submodule pointer in APK.audio.
