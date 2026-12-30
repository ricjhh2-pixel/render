# B6 Meme Story Animation

**Style:** B6 · Meme Story Animation (Stickman Video Director)  
**Format:** 9:16 portrait (1080x1920), 30 fps, 15s  
**Audio:** silent AAC track (meme-caption style; can be replaced with VO/music)

## Story: "When You Fix One Bug"
A relatable dev meme told as a punchy stickman story:

1. **HOOK** — "WHEN YOU FIX ONE BUG" (confidence 100%)
2. **SETUP** — Production: bug found ("easy fix")
3. **WIN** — "I FIXED IT / NAILED IT"
4. **TWIST** — 3 new bugs spawn ("WHY.")
5. **PUNCHLINE** — "SHIP IT ANYWAY" #devlife

## Files
- `b6-meme-bug.mp4` — rendered animation
- `render.py` — ffmpeg/python render script
- `render.sh` — shell render variant
- `story.md` — story beats
- `frames/` — preview frames (1 fps)

## Render
```bash
python3 b6-meme-story/render.py
```

Requires `ffmpeg` and `python3`.
