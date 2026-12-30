# B6 Meme Story Animation

**Style:** B6 · Meme Story Animation (Stickman Video Director)  
**Format:** 9:16 portrait (1080x1920), 30 fps, 18s  
**Assets:** official B6 PNG assets from the downloaded skill (`assets/`)  
**Audio:** generated meme impact SFX (no voiceover)

## Story: "When You Fix One Bug"
A relatable dev meme told as a punchy stickman story:

1. **HOOK** — "WHEN YOU FIX ONE BUG" (confidence: 100 pct)
2. **SETUP** — Production: bug found ("just one line")
3. **WIN** — "I FIXED IT / NAILED IT" (BONK!)
4. **TWIST** — 3 new bugs spawn ("WHY DOES THIS HAPPEN")
5. **PUNCHLINE** — "SHIP IT ANYWAY" #devlife

## Files
- `b6-meme-bug.mp4` — rendered animation
- `render.py` — main ffmpeg/python render script (uses `assets/`)
- `render.sh` — legacy simple render variant
- `story.md` — story beats & timing
- `assets/` — B6 assets copied from `doorlessai/stickman-video-director`
  - `approved-character-v21b.png`
  - `hero-front-head.png`
  - `buyer-greedy-head.png`
  - `coins.png`
- `frames/` — preview frames (1 fps)

## Render

### Di GitHub (disarankan: runner ubuntu-latest 4-core)
Workflow: `.github/workflows/render-b6-meme.yml`

- Otomatis saat ada push ke `b6-meme-story/**` atau workflow
- Manual: **Actions → Render B6 Meme Story → Run workflow**
- Hasil: artifact `b6-meme-bug` + commit balik `b6-meme-bug.mp4` & `frames/` ke `main`

### Lokal (Android/Termux)
```bash
python3 b6-meme-story/render.py
```
Requires `ffmpeg` and `python3`.
