import subprocess, os

out = "b6-meme-story/b6-meme-bug.mp4"
font_candidates = [
    "/system/fonts/DroidSans-Bold.ttf",
    "/system/fonts/Roboto-Bold.ttf",
    "/system/fonts/Roboto-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
]
font = next((p for p in font_candidates if os.path.exists(p)), "DejaVu-Sans-Bold")

def dt(text, fs, y, start, end, color="white", x="(w-text_w)/2"):
    t = text.replace("\\", "\\\\").replace("'", "\\'").replace(":", "\\:").replace("%", "\\%")
    return f"drawtext=fontfile='{font}':text='{t}':fontcolor={color}:fontsize={fs}:x={x}:y={y}:enable='between(t,{start},{end})'"

vf = [
    "scale=1080:1920",
    "drawbox=x=0:y=0:w=1080:h=1920:color=#0f1115@1:t=fill",
    "drawbox=x=0:y=260:w=1080:h=10:color=#ff3b3b@1:t=fill:enable='between(t,0,3)'",
    "drawbox=x=0:y=260:w=1080:h=10:color=#3bff7a@1:t=fill:enable='between(t,3,6)'",
    "drawbox=x=0:y=260:w=1080:h=10:color=#ff3b3b@1:t=fill:enable='between(t,6,10)'",
    "drawbox=x=0:y=260:w=1080:h=10:color=#ffd43b@1:t=fill:enable='between(t,10,15)'",
    # scene 1
    dt("WHEN YOU FIX", 96, 420, 0, 3, "white"),
    dt("ONE BUG", 140, 540, 0, 3, "#ff4d4d"),
    dt("(confidence 100 pct)", 52, 720, 0.5, 3, "#aaaaaa"),
    # scene 2
    dt("PRODUCTION", 90, 380, 3, 6, "white"),
    dt("BUG FOUND", 120, 500, 3.2, 6, "#7CFF6B"),
    dt("\"easy fix\"", 64, 660, 3.8, 6, "#dddddd"),
    # scene 3
    dt("I FIXED IT", 130, 420, 6, 8.2, "#3bff7a"),
    dt("NAILED IT", 80, 600, 6.5, 8.2, "white"),
    # scene 4
    dt("3 NEW BUGS", 130, 380, 8.2, 12, "#ff4d4d"),
    dt("SPAWNED", 150, 520, 8.5, 12, "#ff4d4d"),
    dt("WHY.", 110, 740, 9.5, 12, "white"),
    # scene 5
    dt("SHIP IT", 150, 450, 12, 15, "#ffd43b"),
    dt("ANYWAY", 130, 620, 12.4, 15, "white"),
    dt("#devlife", 54, 820, 13, 15, "#888888"),
    # stage box
    "drawbox=x=140:y=1100:w=800:h=520:color=#1a1d24@1:t=fill",
    "drawbox=x=140:y=1100:w=800:h=520:color=#333844@1:t=6",
    # stickman base (scene 1-3)
    dt("  O", 90, 1180, 0, 8.2, "white", "470"),
    dt(" /|\\\\", 90, 1260, 0, 8.2, "white", "440"),
    dt(" / \\\\", 90, 1340, 0, 8.2, "white", "445"),
    dt("[BUG]", 70, 1280, 3, 6, "#7CFF6B", "700"),
    dt("HAMMER!", 50, 1500, 6, 8.2, "#ffd43b", "620"),
    # panic (scene 4)
    dt("x_X", 90, 1180, 8.2, 12, "white", "470"),
    dt(" /|\\\\", 90, 1260, 8.2, 12, "white", "440"),
    dt(" / \\\\", 90, 1340, 8.2, 12, "white", "445"),
    dt("BUG", 70, 1200, 8.2, 12, "#ff4d4d", "220"),
    dt("BUG", 70, 1200, 8.6, 12, "#ff4d4d", "760"),
    dt("BUG", 70, 1460, 9.0, 12, "#ff4d4d", "700"),
    # walk off (scene 5)
    dt("  O", 90, 1220, 12, 15, "white", "620"),
    dt(" /|", 90, 1300, 12, 15, "white", "600"),
    dt(" / \\\\", 90, 1380, 12, 15, "white", "605"),
    dt("->", 80, 1300, 12.5, 15, "#ffd43b", "760"),
]

vf_str = ",".join(vf)
cmd = [
    "ffmpeg","-y",
    "-f","lavfi","-i","color=c=#111318:s=1080x1920:d=15:r=30",
    "-f","lavfi","-i","anullsrc=r=44100:cl=stereo",
    "-vf", vf_str,
    "-map","0:v","-map","1:a",
    "-c:v","libx264","-preset","veryfast","-crf","23",
    "-pix_fmt","yuv420p","-r","30","-t","15",
    "-c:a","aac","-b:a","96k","-shortest", out
]
print("using font:", font)
print("running ffmpeg...")
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode != 0:
    print(r.stderr[-2000:])
    raise SystemExit(r.returncode)
print("DONE", out)
