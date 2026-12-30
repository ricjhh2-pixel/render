# B6 Meme Story Animation — "My Perfect Flower"

Official **B6 · Story Animation (Studio 62)** short made with the downloaded
[`doorlessai/stickman-video-director#b6`](https://github.com/doorlessai/stickman-video-director#b6) skill,
authored as native Studio 62 project data and rendered on GitHub Actions with the
bundled WebGPU engine (`studio.py` + C++ scene library + hand-painted SVG cast).

**Video:** [`b6-meme-bug.mp4`](b6-meme-bug.mp4)  
**Format:** 9:16 portrait · 1080×1920 · 30 fps · 12 s · H.264 + AAC stereo  
**Style:** big-headed stick cast, layered hand-painted garden, Archivo Black captions, music + SFX

## Story: "My Perfect Flower"

Ivy grew one perfect sunflower and is very proud of it.

1. **0.0–3.7 s — HOOK** · "My perfect flower." / "Not a single bug." — Ivy presents her prize sunflower in the garden.
2. **3.7–5.6 s — SETUP** · "Wait... one bug?" — close push-in finds one tiny green bug crawling on the petals.
3. **5.6–7.3 s — WIN** · "Fixed it!" — Ivy takes the credit, fist up, big grin.
4. **7.3–9.7 s — TWIST** · "Three more showed up." — pull-out reveals three giant bugs munching the flower while petals fall.
5. **9.7–12.0 s — PUNCHLINE** · "Fine. They live here." — Ivy shrugs deadpan with one more bug perched on her bun.

Full script: [`story.md`](story.md) · [`project/story.txt`](project/story.txt)

## How it is built

- **Authoring** — [`author/build_story.py`](author/build_story.py) uses the official
  `stage.py` / `sound.py` helpers to write the Studio 62 project:
  - [`project/project.json`](project/project.json) — `renderer: b6-studio-62`, 9:16, 12 s
  - [`project/shots.json`](project/shots.json) — 5 shots, camera moves, tracks, actors (Ivy) and shape-built flower + bugs
  - [`project/captions.json`](project/captions.json) — Archivo Black captions in the safe area
  - [`project/mix.wav`](project/mix.wav) — generated 48 kHz stereo score + SFX (no voice-over)
- **Renderer** — [`studio/`](studio/) is an unmodified copy of the official B6 Studio 62 engine
  (`studio.py`, `director.py`, `build.py`, `src/`, `art/`, `bin/linux-x64.so`).
- **CI render** — [`.github/workflows/render-b6-studio.yml`](../.github/workflows/render-b6-studio.yml)
  runs on `ubuntu-latest` (4-core): installs FFmpeg + Mesa Vulkan (llvmpipe software WebGPU) +
  `studio/requirements.txt`, runs preflight, probe frames, contact sheets, a 540p preview,
  then the full 1080×1920 render, extracts [`frames/`](frames/) and commits everything back.

## Files

- `b6-meme-bug.mp4` — final 1080×1920 render
- `preview/preview.mp4` — 540p full-length preview with sound
- `preview/final-sheet.jpg` — 12-frame contact sheet of the final render
- `preview/probe-sheet-*.jpg` — contact sheets from probe frames (cuts, marks, caption checks)
- `frames/` — 1 fps preview frames from the final render
- `project/` — Studio 62 project inputs (`shots.json`, `mix.wav`, `captions.json`, `story.txt`, `words.json`)
- `project/probe/` — probe stills (540p)
- `author/` — story authoring script + official `stage.py` / `sound.py`
- `studio/` — official B6 Studio 62 engine (unmodified)
- `ci-logs/` — preflight / probe / preview / render logs from GitHub Actions

## Re-render

Edit [`author/build_story.py`](author/build_story.py) and push to `main`; the workflow rebuilds the
project and re-renders the video automatically. To re-run without changing the story, push any
change to `b6-meme-story/author/**` or `.github/workflows/render-b6-studio.yml`.

Manual run: **Actions → Render B6 Studio → Run workflow**.

Local check (Linux/macOS/Windows with WebGPU):

```bash
python3 b6-meme-story/author/build_story.py
cd b6-meme-story/studio
python3 studio.py preflight ../project
python3 studio.py render ../project --out ../b6-meme-bug.mp4
```
