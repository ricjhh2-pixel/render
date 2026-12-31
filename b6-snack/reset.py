"""Return the project to its fresh scaffold state without losing authored files."""
import json, os, sys

d = os.path.dirname(os.path.abspath(__file__))
p = json.load(open(os.path.join(d, "project.json")))
p["duration"] = 0
json.dump(p, open(os.path.join(d, "project.json"), "w"), indent=2)
open(os.path.join(d, "shots.json"), "w").write('{"tracks":{},"shots":[]}')
for name in ("probe-times.txt", "mix.wav", "sound-events.json", "preview.mp4", "preview.json",
             "preview-short.mp4", "preview-short.json"):
    f = os.path.join(d, name)
    if os.path.exists(f):
        os.remove(f)
print("reset", d)
