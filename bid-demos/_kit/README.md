# Demo kit (reusable for office-software bid demos)
Dark, phone-first app look. Built for reliefchain (Dec 26 2026); reuse for any office-software demo.
- kit.css: colors, app shell (bottom tab bar on phone, side rail on desktop), cards, KPI tiles, lists, pills, buttons, segmented control, stepper, slide-up sheet, toast, steppers, signature box, gauges, "Sample data" badge.
- kit.js (window.K): fmt, rng(seed), icons, spark() sparklines, tabs(), seg(), sheet.open/close, toast, sigpad (finger signature + sample signature), proj(lon,lat) Albers USA, MapView (canvas US map with pan/pinch/zoom, fit box, tap).
- geo/us-states.js: US state outlines (us-atlas, public domain), pre-projected.
- build.py <src_dir> <out.html>: inlines kit + app into one index.html (hosting needs one file). src_dir has app.html (markers /*KIT_CSS*/ /*APP_CSS*/ /*GEO_JS*/ /*KIT_JS*/ /*APP_JS*/, __I_icon__ and __LOGO__), app.css, app.js.
- Example app: /mnt/project-files/demo-redo/reliefchain/src/. Screenshot scripts approach: Playwright iPhone 14 Pro + 1440x900, ?nointro&t=<hours> to jump in time.
- Never put "Claude" in a bid demo (the claude:search meta only goes in claude.ai previews).
