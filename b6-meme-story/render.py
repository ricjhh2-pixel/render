import subprocess, os, math

out = "b6-meme-story/b6-meme-bug.mp4"
ASSETS = "b6-meme-story/assets"
font_candidates = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
    "/system/fonts/DroidSans-Bold.ttf",
    "/system/fonts/Roboto-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]
font = next((p for p in font_candidates if os.path.exists(p)), "DejaVu-Sans-Bold")

W,H,FPS,DUR = 1080,1920,30,18

def esc(t):
    return t.replace("\\", "\\\\").replace("'", "\\'").replace(":", "\\:").replace("%", "\\%").replace(",", "\\,")

def dt(text, fs, y, start, end, color="white", x="(w-text_w)/2", border=4, alpha=1):
    # pop-in: slight scale feel via fontsize not possible per-frame easily; use alpha fade-in
    return (f"drawtext=fontfile='{font}':text='{esc(text)}':fontcolor={color}@{alpha}:"
            f"fontsize={fs}:x={x}:y={y}:borderw={border}:bordercolor=black@0.9:"
            f"enable='between(t,{start},{end})'")

# build filter_complex
# [0:v] base bg; [1:v] hero head; [2:v] angry/greedy head; [3:v] coins
fc = []
fc.append(f"[0:v]scale={W}:{H},format=rgba,")
# animated background pulse
fc[-1] += (
    "drawbox=x=0:y=0:w=1080:h=1920:color=#0c0f14@1:t=fill,"
    # scene color bands
    "drawbox=x=0:y=0:w=1080:h=320:color=#1a0f12@1:t=fill:enable='between(t,0,4)',"
    "drawbox=x=0:y=0:w=1080:h=320:color=#0f1a12@1:t=fill:enable='between(t,4,8)',"
    "drawbox=x=0:y=0:w=1080:h=320:color=#1a120f@1:t=fill:enable='between(t,8,13)',"
    "drawbox=x=0:y=0:w=1080:h=320:color=#16140f@1:t=fill:enable='between(t,13,18)',"
    # accent lines
    "drawbox=x=60:y=300:w=960:h=6:color=#ff3b3b@1:t=fill:enable='between(t,0,4)',"
    "drawbox=x=60:y=300:w=960:h=6:color=#39d98a@1:t=fill:enable='between(t,4,8)',"
    "drawbox=x=60:y=300:w=960:h=6:color=#ff5c5c@1:t=fill:enable='between(t,8,13)',"
    "drawbox=x=60:y=300:w=960:h=6:color=#ffd43b@1:t=fill:enable='between(t,13,18)',"
    # stage panel
    "drawbox=x=80:y=980:w=920:h=760:color=#171a21@1:t=fill,"
    "drawbox=x=80:y=980:w=920:h=760:color=#2b3140@1:t=8,"
    # floor
    "drawbox=x=100:y=1580:w=880:h=8:color=#3a4152@1:t=fill"
)
# add text layers
texts = [
    # Scene 1: HOOK
    dt("WHEN YOU FIX", 98, 120, 0, 4, "white"),
    dt("ONE BUG", 165, 420, 0.15, 4, "#ff4d4d"),
    dt("confidence: 100 pct", 54, 640, 0.8, 4, "#b8c0cc"),
    dt("easy money", 46, 720, 1.4, 4, "#7f8a99"),
    # Scene 2: FOUND
    dt("PRODUCTION", 96, 120, 4, 8, "white"),
    dt("BUG FOUND", 135, 430, 4.15, 8, "#7CFF6B"),
    dt("\"just one line\"", 62, 640, 4.8, 8, "#d7dde5"),
    dt("famous last words", 44, 730, 5.4, 8, "#8a93a3"),
    # Scene 3: FIXED -> SPAWN
    dt("I FIXED IT", 128, 120, 8, 10.5, "#39d98a"),
    dt("NAILED IT", 92, 520, 8.3, 10.5, "white"),
    dt("3 NEW BUGS", 130, 120, 10.5, 13.5, "#ff4d4d"),
    dt("SPAWNED", 160, 520, 10.8, 13.5, "#ff4d4d"),
    dt("WHY DOES THIS HAPPEN", 54, 730, 11.4, 13.5, "#f2f2f2"),
    # Scene 4: SHIP
    dt("SHIP IT", 165, 150, 13.5, 18, "#ffd43b"),
    dt("ANYWAY", 140, 560, 13.9, 18, "white"),
    dt("#devlife  #meme  #B6", 50, 760, 14.6, 18, "#9aa3b2"),
]
# stickman drawn with drawtext/box (simple but readable)
stick = [
    # body
    dt("O", 120, 1105, 0, 10.5, "white", "500"),
    dt("/|\\", 110, 1215, 0, 10.5, "white", "455"),
    dt("/ \\", 110, 1335, 0, 10.5, "white", "465"),
    # confident pose arms up at fix moment
    dt("\\O/", 120, 1090, 8, 10.5, "#39d98a", "470"),
    # panic face/body for spawn
    dt("x_x", 120, 1105, 10.5, 13.5, "white", "470"),
    dt("/|\\", 110, 1215, 10.5, 13.5, "white", "455"),
    dt("/ \\", 110, 1335, 10.5, 13.5, "white", "465"),
    # walk off
    dt("O", 120, 1125, 13.5, 18, "white", "700"),
    dt("/|", 110, 1235, 13.5, 18, "white", "700"),
    dt("/ \\", 110, 1355, 13.5, 18, "white", "700"),
    dt(">>", 90, 1240, 14.2, 18, "#ffd43b", "860"),
    # bug labels
    dt("[BUG]", 72, 1240, 4, 8, "#7CFF6B", "720"),
    dt("BUG", 72, 1040, 10.5, 13.5, "#ff4d4d", "170"),
    dt("BUG", 72, 1040, 10.9, 13.5, "#ff4d4d", "760"),
    dt("BUG", 72, 1480, 11.3, 13.5, "#ff4d4d", "700"),
    # hammer/action
    dt("BONK!", 78, 1000, 7.6, 8.4, "#ffd43b", "640"),
]

# camera shake on spawn (tiny) using crop+pad trick via geq not; simpler: overlay jitter by moving whole frame not easy.
# instead add impact flashes
flashes = [
    "drawbox=x=0:y=0:w=1080:h=1920:color=white@0.12:t=fill:enable='between(t,8.0,8.12)'",
    "drawbox=x=0:y=0:w=1080:h=1920:color=red@0.10:t=fill:enable='between(t,10.5,10.62)'",
    "drawbox=x=0:y=0:w=1080:h=1920:color=red@0.08:t=fill:enable='between(t,10.9,11.0)'",
    "drawbox=x=0:y=0:w=1080:h=1920:color=red@0.08:t=fill:enable='between(t,11.3,11.4)'",
]

filter_main = fc[0] + "," + ",".join(texts + stick + flashes) + "[bg]"

# overlay assets: hero head (scene 1-2,8-10.5), greedy head (scene 3 as "bug boss"), coins
# scale assets
chain = filter_main
chain += ";[1:v]scale=260:-1,format=rgba,split=2[hero1][hero2]"
chain += ";[2:v]scale=240:-1,format=rgba[angry]"
chain += ";[3:v]scale=220:-1,format=rgba,split=3[coins1][coins2][coins3]"
# hero appears scene 1-2 left of stickman, bobs
chain += ";[bg][hero1]overlay=x=170:y='1080+10*sin(2*PI*t)':enable='between(t,0,4)'[v1]"
# hero moves to center for "fixed it"
chain += ";[v1][hero2]overlay=x=170:y='1060+8*sin(3*PI*t)':enable='between(t,4,10.5)'[v2]"
# angry head pops as boss bug during spawn
chain += ";[v2][angry]overlay=x=700:y='980+18*sin(8*PI*t)':enable='between(t,10.5,13.5)'[v3]"
# coins rain-ish (3 copies at different positions)
chain += ";[v3][coins1]overlay=x=120:y='900+mod((t-13.5)*420,900)':enable='between(t,13.5,18)'[v4]"
chain += ";[v4][coins2]overlay=x=760:y='860+mod((t-13.8)*380,900)':enable='between(t,13.8,18)'[v5]"
chain += ";[v5][coins3]overlay=x=430:y='820+mod((t-14.1)*450,900)':enable='between(t,14.1,18)'[vout]"

# audio: simple meme-ish hits using sine + noise bursts
audio = (
    "aevalsrc=0:d=18:s=44100,volume=0[base];"
    # whoosh/hit tones
    "sine=f=120:d=0.18,afade=t=in:st=0:d=0.01,afade=t=out:st=0.08:d=0.1,adelay=150|150,volume=0.5[h1];"
    "sine=f=90:d=0.2,afade=t=in:st=0:d=0.01,afade=t=out:st=0.1:d=0.1,adelay=8000|8000,volume=0.5[h2];"
    "sine=f=70:d=0.25,afade=t=in:st=0:d=0.01,afade=t=out:st=0.12:d=0.13,adelay=10500|10500,volume=0.6[h3];"
    "sine=f=70:d=0.25,afade=t=in:st=0:d=0.01,afade=t=out:st=0.12:d=0.13,adelay=10900|10900,volume=0.55[h4];"
    "sine=f=70:d=0.25,afade=t=in:st=0:d=0.01,afade=t=out:st=0.12:d=0.13,adelay=11300|11300,volume=0.55[h5];"
    "sine=f=160:d=0.15,afade=t=in:st=0:d=0.01,afade=t=out:st=0.06:d=0.09,adelay=13500|13500,volume=0.45[h6];"
    "[base][h1][h2][h3][h4][h5][h6]amix=inputs=7:normalize=0,alimiter=limit=0.9[aout]"
)

cmd = [
    "ffmpeg","-y",
    "-f","lavfi","-i",f"color=c=#0c0f14:s={W}x{H}:d={DUR}:r={FPS}",
    "-loop","1","-t",str(DUR),"-i",os.path.join(ASSETS,"hero-front-head.png"),
    "-loop","1","-t",str(DUR),"-i",os.path.join(ASSETS,"buyer-greedy-head.png"),
    "-loop","1","-t",str(DUR),"-i",os.path.join(ASSETS,"coins.png"),
    "-f","lavfi","-i","anullsrc=r=44100:cl=stereo",
    "-filter_complex", chain + ";" + audio,
    "-map","[vout]","-map","[aout]",
    "-c:v","libx264","-preset","veryfast","-crf","20",
    "-pix_fmt","yuv420p","-r",str(FPS),"-t",str(DUR),
    "-c:a","aac","-b:a","128k",
    out
]

print("font:", font)
print("rendering...")
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode != 0:
    print(r.stderr[-3000:])
    raise SystemExit(r.returncode)
print("DONE", out)
