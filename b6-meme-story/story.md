# B6 Meme Story Animation — "My Perfect Flower"

- **Style:** B6 · Story Animation (Studio 62, `doorlessai/stickman-video-director#b6`)
- **Engine:** `b6-studio-62` (WebGPU + C++ scene library + painted SVG cast, rendered on GitHub Actions)
- **Format:** 9:16 (1080×1920), 30 fps, 12.0 s (360 frames)
- **Cast:** Ivy (official Studio 62 actor) + shape-built sunflower and bugs
- **Audio:** generated 48 kHz stereo score + SFX (`project/mix.wav`), no narration

## Script

> My perfect flower. Not a single bug. Wait... one bug? Fixed it! Three more showed up. Fine. They live here.

## Beats

| Time | Beat | Picture | Caption |
| --- | --- | --- | --- |
| 0.0–3.7 | Hook | Wide garden; Ivy proudly presents her giant sunflower | "My perfect flower." / "Not a single bug." |
| 3.7–5.6 | Setup | Camera pushes in on the flower; a tiny green bug crawls across the petals | "Wait... one bug?" |
| 5.6–7.3 | Win | Ivy grins and raises a fist; the flower is spotless | "Fixed it!" |
| 7.3–9.7 | Twist | Pull-out reveals three big bugs (two green, one red) chomping the flower; petals drop | "Three more showed up." |
| 9.7–12.0 | Punchline | Ivy shrugs, deadpan, while another bug sits on her bun | "Fine. They live here." |

## Camera / staging notes

- **Shot 0** — slow push-in (`span` 2.95 → 2.55, `az` -0.10 → -0.04) frames Ivy left and the flower right.
- **Shot 1** — macro push (`span` 1.62 → 1.05) on the flower head; bug crawls along a keyed track relative to the swaying `@cap`.
- **Shot 2** — medium shot (`span` 2.60 → 2.35) on Ivy's victory pose, flower still visible.
- **Shot 3** — tight on bugs (`span` 1.20) then pulls out to `span` 2.28 to reveal all three bugs and falling petals.
- **Shot 4** — two-shot medium (`span` 2.80 → 2.55) with Ivy shrugging and a bug bobbing on her head.

## Files

- `b6-meme-bug.mp4` — final render
- `project/` — `project.json`, `shots.json`, `captions.json`, `words.json`, `story.txt`, `mix.wav`
- `author/build_story.py` — authoring source of truth
- `studio/` — unmodified official B6 Studio 62 engine
