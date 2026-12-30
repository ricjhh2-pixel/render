# render

A 20 second "meme story" cartoon rendered on GitHub Actions.

**The Snack Machine** - Kit has one coin and one plan. The machine takes the coin and
gives nothing back, until he hugs it and the whole shelf lets go.

- Engine: B6 Studio (`b6-studio-62`), 30 fps, 9:16 portrait, 1080x1920
- Length: exactly 20.0 s
- Scene source: [`b6-snack/build.py`](b6-snack/build.py) (garden set, two hands of
  hand-keyed contacts: coin into the slot, two presses on the button, one hug)
- Voice: `b6-snack/voice.wav` with word timings in `b6-snack/words.json`
- Captions: `b6-snack/captions.json`

## Render on GitHub

`.github/workflows/render.yml` runs on every push to `b6-snack/` and on manual
dispatch. It installs ffmpeg + a Vulkan software rasterizer (llvmpipe), clones the
B6 studio runtime, compiles the native renderer, rebuilds the scene, runs the
preflight, renders 1080x1920 and uploads `snack-machine-1080x1920` as a build
artifact.

## Render locally

```bash
git clone --depth 1 https://github.com/doorlessai/stickman-video-director skill
python3 -m venv .venv && .venv/bin/pip install -r skill/assets/b6/studio/requirements.txt
.venv/bin/python skill/assets/b6/studio/build.py
.venv/bin/python b6-snack/build.py b6-snack b6-snack/voice.wav
.venv/bin/python skill/assets/b6/studio/studio.py render b6-snack --out out/snack-machine.mp4
```
