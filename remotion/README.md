# Riside Remotion video pipeline

Open-source (Remotion + Kokoro TTS), renders on free GitHub Actions, no PC needed.

**Add a video:** drop `content/<id>.json` (beats: `say`, `emoji` Noto code, `bg`, `scene` = emoji|sms|call|chat|email|letter|tip|stat|crowd|cta, `ui`, `slam`, `sfx`). Look at the existing six for the format.
**Render:** Actions tab > "Render Remotion videos" > Run workflow. Optional `ids`, and `start_date` to publish 2/day (am/pm) into `social/<date>/` with a `manifest.json` for the posting script. Files are named `rm_<id>.mp4`.
**Locally:** `pip install kokoro-onnx soundfile sherpa-onnx numpy; npm ci; bash scripts/fetch_assets.sh; python3 scripts/build_audio.py; node scripts/render-all.mjs`

Quality rules baked in: sting-first hooks, plug only in the last ~2s, clear Kokoro blend voice with speech-to-text check (match % printed at build), final -15 LUFS, real SFX (MIT/CC0 pack in `public/sfx`), no generated music (optional real track: put it in `public/music/` and set `music` in the spec).
Credits: Noto Animated Emoji (CC BY 4.0, Google), Poppins (OFL), SFX @netforge/asset-library-files (MIT).
