#!/usr/bin/env python3
"""Author the official B6 Studio 62 project for "My Perfect Flower".

Writes:
  project/project.json, project/shots.json, project/captions.json,
  project/words.json, project/story.txt, project/mix.wav,
  project/sound-events.json, project/probe-times.txt
"""
import json
import math
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PROJECT = ROOT / "project"
sys.path.insert(0, str(HERE))

from stage import Stage, blink, hold, key, lin, move  # noqa: E402
from sound import Mix  # noqa: E402

DUR = 12.0
RATIO = "9:16"
W, H = 1080, 1920
FPS = 30


# ---------------------------------------------------------------- props ----

def add_flower(scene, cap):
    """Giant sunflower whose head follows the @cap track."""
    # stem
    scene.bow(move(cap, -0.02, 0.0, -1.62), move(cap, -0.03, 0.0, -0.84), cap, 0.036, "4f8a2c")
    # two big leaves
    for (bx, bz, tx, tz, col) in [
        (-0.03, -1.02, -0.44, -0.10, "6fb53a"),
        (0.02, -0.62, 0.42, 0.10, "7fc244"),
    ]:
        base = move(cap, bx, 0.0, bz)
        tip = move(cap, tx, -0.05, tz)
        scene.bow(base, move(cap, bx + (tx - bx) * 0.55, -0.03, bz + (tz - bz) * 0.55 + 0.09), tip, 0.024, "5a952e")
        scene.ball(tip, [0.17, 0.042, 0.105], col, "leaf")
    # outer petals (two alternating rings for a fuller hand-painted sunflower)
    n = 16
    for i in range(n):
        a = 2 * math.pi * i / n
        scene.ball(
            move(cap, 0.300 * math.cos(a), -0.020, 0.300 * math.sin(a)),
            [0.108, 0.050, 0.108],
            "ffc93c" if i % 2 else "ffb52e",
            "cel",
        )
        a2 = a + math.pi / n
        scene.ball(
            move(cap, 0.335 * math.cos(a2), -0.010, 0.335 * math.sin(a2)),
            [0.070, 0.040, 0.070],
            "ffd75e" if i % 2 else "ffa726",
            "cel",
        )
    # inner ring
    for i in range(12):
        a = 2 * math.pi * i / 12 + 0.2
        scene.ball(
            move(cap, 0.205 * math.cos(a), -0.075, 0.205 * math.sin(a)),
            [0.092, 0.050, 0.092],
            "ffe066",
            "cel",
        )
    # centre disk + seeds
    scene.ball(move(cap, 0, -0.060, 0), [0.160, 0.095, 0.160], "6b3f1d", "cel")
    scene.ball(move(cap, 0, -0.125, 0), [0.112, 0.060, 0.112], "8f5628", "cel")
    for i in range(9):
        a = 2 * math.pi * i / 9
        r = 0.068 if i else 0.0
        scene.ball(move(cap, r * math.cos(a), -0.176, r * math.sin(a)), [0.019, 0.014, 0.019], "3d2310")


def add_bug(scene, at, r, body, dark, head, t_from=0.0, until=math.inf, spots=True):
    """Cute caterpillar/bug facing camera; everything is relative to @at track."""
    opt = {"from": t_from}
    if until != math.inf:
        opt["until"] = until

    def B(dx, dy, dz, sx, sy, sz, col, mat="cel", **kw):
        o = dict(opt)
        o.update(kw)
        scene.ball(move(at, dx * r, dy * r, dz * r), [sx * r, sy * r, sz * r], col, mat, **o)

    # body segments (tail -> head)
    B(-1.55, 0.02, 0.00, 0.74, 0.72, 0.70, dark)
    B(-0.72, 0.00, 0.05, 0.86, 0.82, 0.82, body)
    B(0.22, 0.00, 0.06, 0.86, 0.82, 0.84, body)
    # head
    B(1.12, -0.04, 0.18, 0.92, 0.88, 0.90, head)
    # eyes
    for sx in (-0.36, 0.36):
        B(1.12 + sx, -0.72, 0.38, 0.27, 0.18, 0.33, "fffdf5")
        B(1.12 + sx + 0.05, -0.88, 0.36, 0.13, 0.10, 0.16, "1b1420")
    # antennae
    for d in (-1, 1):
        a = move(at, 1.05 * r, 0.0, 0.94 * r)
        b = move(at, (1.12 + 0.55 * d) * r, -0.05 * r, 1.95 * r)
        scene.stroke(a, b, 0.07 * r, dark, **opt)
        scene.ball(b, [0.14 * r, 0.14 * r, 0.14 * r], "ffd23f", "glow", **opt)
    # spots
    if spots:
        for dx, dz in [(-1.55, 0.52), (-0.72, 0.60), (0.22, 0.62)]:
            B(dx, -0.40, dz, 0.22, 0.16, 0.20, dark)


# --------------------------------------------------------------- story ----

def build():
    scene = Stage("garden", DUR, primary=RATIO)

    # Flower head sway across the whole film (zero at every cut).
    cap = scene.track(
        "cap",
        key(
            0.0, [0.66, 0.10, 1.62],
            0.9, [0.675, 0.10, 1.625],
            1.8, [0.650, 0.10, 1.618],
            3.6, [0.665, 0.10, 1.622],
            3.7, [0.660, 0.10, 1.620],
            4.6, [0.670, 0.10, 1.615],
            5.5, [0.655, 0.10, 1.620],
            5.6, [0.660, 0.10, 1.620],
            6.4, [0.640, 0.10, 1.630],
            7.2, [0.665, 0.10, 1.620],
            7.3, [0.660, 0.10, 1.620],
            7.80, [0.676, 0.10, 1.603],
            8.30, [0.646, 0.10, 1.626],
            8.80, [0.668, 0.10, 1.609],
            9.40, [0.652, 0.10, 1.621],
            9.7, [0.660, 0.10, 1.620],
            12.0, [0.655, 0.10, 1.620],
        ),
    )

    # ---------------- Shot 0: 0.0-3.7  "My perfect flower." / "Not a single bug."
    ivy0 = scene.actor(
        "ivy",
        [-0.72, 0.0, 0.0],
        hold(0.0, "smile", 0.55, "proud", 1.70, "grin", 2.60, "smile", 3.20, "proud", 3.68, "smile"),
        right=key(
            0.0, [-0.14, -0.16, 1.18],
            0.85, [-0.10, -0.20, 1.30],
            1.50, [-0.13, -0.18, 1.20],
            2.20, [-0.08, -0.16, 1.34],
            3.00, [-0.15, -0.13, 1.08],
            3.70, [-0.13, -0.15, 1.16],
        ),
        left=key(
            0.0, [-1.08, -0.08, 0.95],
            1.20, [-1.10, -0.09, 0.97],
            2.40, [-1.07, -0.08, 0.94],
            3.70, [-1.09, -0.08, 0.96],
        ),
        lean=key(0.0, 0.02, 0.85, 0.07, 2.20, -0.03, 3.70, 0.04),
        bend=key(0.0, 0.02, 0.9, -0.02, 2.2, 0.03, 3.7, 0.01),
        tilt=key(0.0, 0.05, 0.85, 0.12, 2.00, -0.06, 3.10, 0.08, 3.70, 0.03),
        look=key(0.0, 0.75, 1.40, 0.85, 2.10, 0.72, 3.00, 0.86, 3.70, 0.80),
        gaze=key(0.0, 0.15, 1.50, 0.20, 2.20, 0.10, 3.20, 0.20, 3.70, 0.15),
        blink=blink(1.15, 2.75),
        stride=0.12,
    )
    add_flower(scene, cap)
    scene.shot(
        0.0,
        "Ivy shows off her prize sunflower",
        aim=key(0.0, [-0.05, 0.05, 0.96], 3.70, [-0.05, 0.05, 1.06]),
        span=key(0.0, 2.95, 3.70, 2.55),
        dist=key(0.0, 4.1, 3.70, 3.6),
        az=key(0.0, -0.10, 3.70, -0.04),
        el=0.085,
        blur=0.009,
        light=1.0,
        shadow=12,
    )
    scene.mark(0.55, 1.70, 2.60, 3.20)

    # ---------------- Shot 1: 3.7-5.6  "Wait... one bug?"
    scene.clear()
    add_flower(scene, cap)
    tiny = scene.track(
        "tiny",
        move(
            cap,
            key(
                3.70, 0.02, 3.98, 0.10, 4.24, 0.05, 4.50, 0.15, 4.76, 0.09,
                5.02, 0.19, 5.28, 0.14, 5.60, 0.21,
            ),
            -0.175,
            key(
                3.70, -0.11, 3.98, -0.07, 4.24, -0.11, 4.50, -0.06, 4.76, -0.10,
                5.02, -0.05, 5.28, -0.09, 5.60, -0.03,
            ),
        ),
    )
    add_bug(scene, tiny, 0.050, "7fc93e", "4a8526", "9be356", t_from=3.70, until=5.60)
    scene.shot(
        3.70,
        "One tiny bug on the petals",
        aim=key(3.70, [0.67, 0.06, 1.60], 4.30, [0.69, 0.05, 1.59], 5.60, [0.72, 0.05, 1.61]),
        span=key(3.70, 1.62, 4.40, 1.30, 5.60, 1.05),
        dist=key(3.70, 2.1, 5.60, 1.9),
        az=key(3.70, -0.06, 5.60, 0.04),
        el=0.075,
        blur=0.012,
        light=1.0,
        shadow=10,
    )
    scene.mark(4.24, 5.02, 5.28)

    # ---------------- Shot 2: 5.6-7.3  "Fixed it!"
    scene.clear()
    add_flower(scene, cap)
    scene.actor(
        "ivy",
        [-0.72, 0.0, 0.0],
        hold(5.60, "grin", 6.00, "proud", 6.45, "laugh", 6.95, "grin", 7.28, "smile"),
        right=key(
            5.60, [-0.36, -0.10, 0.94],
            6.10, [-0.36, -0.10, 0.94],
            6.36, [-0.12, -0.18, 1.52],
            6.90, [-0.10, -0.18, 1.58],
            7.30, [-0.14, -0.16, 1.50],
        ),
        left=key(
            5.60, [-1.08, -0.08, 0.95],
            6.40, [-1.10, -0.08, 0.97],
            7.30, [-1.08, -0.08, 0.95],
        ),
        lean=key(5.60, 0.06, 6.30, -0.05, 7.30, 0.0),
        bend=key(5.60, 0.01, 6.30, -0.03, 7.30, 0.01),
        tilt=key(5.60, 0.06, 6.30, -0.10, 6.80, 0.09, 7.30, 0.02),
        look=key(5.60, 0.72, 6.20, 0.20, 7.30, 0.30),
        gaze=key(5.60, 0.14, 6.20, 0.02, 7.30, 0.05),
        blink=blink(6.05, 6.75),
        stride=0.12,
    )
    scene.shot(
        5.60,
        "Ivy takes the credit",
        aim=key(5.60, [-0.22, 0.02, 1.00], 7.30, [-0.18, 0.02, 1.05]),
        span=key(5.60, 2.60, 7.30, 2.35),
        dist=key(5.60, 3.2, 7.30, 2.9),
        az=key(5.60, 0.10, 7.30, 0.03),
        el=0.075,
        blur=0.010,
        light=1.0,
        shadow=12,
    )
    scene.mark(6.36, 6.45)

    # ---------------- Shot 3: 7.3-9.7  "Three more showed up."
    scene.clear()
    add_flower(scene, cap)

    bugA = scene.track(
        "bugA",
        move(
            cap,
            key(7.30, -0.38, 7.72, -0.40, 8.14, -0.36, 8.56, -0.39, 8.98, -0.35, 9.40, -0.38, 9.70, -0.36),
            -0.170,
            key(7.30, -0.04, 7.72, 0.00, 8.14, -0.04, 8.56, 0.01, 8.98, -0.03, 9.40, 0.00, 9.70, -0.02),
        ),
    )
    bugB = scene.track(
        "bugB",
        move(
            cap,
            key(7.30, 0.00, 7.76, 0.04, 8.22, -0.01, 8.70, 0.03, 9.20, -0.01, 9.70, 0.02),
            -0.150,
            key(7.30, 0.27, 7.76, 0.32, 8.22, 0.27, 8.70, 0.31, 9.20, 0.27, 9.70, 0.30),
        ),
    )
    bugC = scene.track(
        "bugC",
        move(
            cap,
            key(7.30, 0.36, 7.64, 0.39, 8.00, 0.35, 8.36, 0.40, 8.74, 0.36, 9.12, 0.39, 9.50, 0.35, 9.70, 0.37),
            -0.180,
            key(7.30, 0.00, 7.64, 0.04, 8.00, -0.01, 8.36, 0.04, 8.74, 0.00, 9.12, 0.03, 9.50, -0.01, 9.70, 0.01),
        ),
    )
    add_bug(scene, bugA, 0.088, "7fc93e", "4a8526", "9be356", t_from=7.30, until=9.70)
    add_bug(scene, bugB, 0.080, "8bd24a", "528c2a", "a6ea60", t_from=7.30, until=9.70)
    add_bug(scene, bugC, 0.094, "e0473b", "7e1c19", "2a1a24", t_from=7.30, until=9.70)

    # petals knocked loose
    for i, (t0, x0, drift) in enumerate([(7.78, 0.42, -0.28), (8.18, 0.86, 0.36), (8.52, 0.58, -0.18)]):
        pt = scene.track(
            "petal%d" % i,
            key(
                t0, [x0, -0.04, 1.66],
                t0 + 0.30, [x0 + drift * 0.45, -0.12, 1.48],
                t0 + 0.62, [x0 + drift * 0.80, -0.17, 0.92],
                t0 + 0.86, [x0 + drift, -0.19, 0.05],
            ),
        )
        scene.ball(pt, [0.075, 0.032, 0.048], ["ffd23f", "ffe066", "ffb52e"][i], "cel", **{"from": t0, "until": 9.70})
    scene.shot(
        7.30,
        "Three bigger bugs are already moving in",
        aim=key(7.30, [0.65, 0.06, 1.68], 8.20, [0.64, 0.06, 1.62], 9.70, [0.62, 0.06, 1.52]),
        span=key(7.30, 1.20, 8.25, 2.20, 9.70, 2.28),
        dist=key(7.30, 2.2, 8.25, 3.1, 9.70, 3.2),
        az=key(7.30, -0.05, 8.25, 0.0, 9.70, 0.04),
        el=0.075,
        blur=0.011,
        light=1.0,
        shadow=12,
    )
    scene.mark(7.78, 8.18, 8.52)

    # ---------------- Shot 4: 9.7-12.0  "Fine. They live here."
    scene.clear()
    add_flower(scene, cap)
    add_bug(scene, bugA, 0.088, "7fc93e", "4a8526", "9be356", t_from=9.70, until=12.0)
    add_bug(scene, bugB, 0.080, "8bd24a", "528c2a", "a6ea60", t_from=9.70, until=12.0)
    add_bug(scene, bugC, 0.094, "e0473b", "7e1c19", "2a1a24", t_from=9.70, until=12.0)
    headbug = scene.track(
        "headbug",
        key(
            9.70, [-0.70, -0.05, 1.99],
            10.05, [-0.67, -0.06, 2.035],
            10.40, [-0.72, -0.05, 1.995],
            10.75, [-0.68, -0.06, 2.035],
            11.10, [-0.71, -0.05, 1.995],
            11.50, [-0.68, -0.06, 2.025],
            12.00, [-0.70, -0.05, 2.00],
        ),
    )
    add_bug(scene, headbug, 0.082, "7fc93e", "4a8526", "9be356", t_from=9.70, until=12.0)
    scene.actor(
        "ivy",
        [-0.72, 0.0, 0.0],
        hold(9.70, "flat", 10.25, "dry", 10.95, "flat", 11.35, "smile", 12.0, "smile"),
        right=key(
            9.70, [-0.36, -0.08, 0.92],
            10.15, [-0.08, -0.16, 1.25],
            10.55, [-0.06, -0.18, 1.18],
            11.00, [-0.08, -0.16, 1.26],
            11.50, [-0.10, -0.14, 1.20],
            12.00, [-0.08, -0.16, 1.24],
        ),
        left=key(
            9.70, [-1.08, -0.08, 0.95],
            10.15, [-1.36, -0.16, 1.25],
            10.55, [-1.38, -0.18, 1.18],
            11.00, [-1.36, -0.16, 1.26],
            11.50, [-1.34, -0.14, 1.20],
            12.00, [-1.36, -0.16, 1.24],
        ),
        lean=key(9.70, 0.00, 10.40, 0.04, 11.00, -0.02, 12.00, 0.02),
        bend=key(9.70, 0.01, 10.30, 0.03, 11.00, 0.00, 12.00, 0.015),
        tilt=key(9.70, 0.03, 10.20, -0.14, 10.75, 0.12, 11.30, -0.05, 12.00, 0.02),
        look=key(9.70, 0.85, 10.20, 0.10, 10.90, -0.05, 11.40, 0.00, 12.00, 0.05),
        gaze=key(9.70, 0.25, 10.30, 0.02, 11.20, 0.12, 12.00, 0.05),
        blink=blink(9.95, 10.65, 11.55),
        stride=0.12,
    )
    scene.shot(
        9.70,
        "Ivy gives up and keeps the new roommates",
        aim=key(9.70, [-0.28, 0.02, 1.17], 12.0, [-0.28, 0.02, 1.21]),
        span=key(9.70, 2.80, 12.0, 2.55),
        dist=key(9.70, 3.4, 12.0, 3.15),
        az=key(9.70, 0.08, 12.0, 0.04),
        el=0.075,
        blur=0.011,
        light=1.0,
        shadow=12,
    )
    scene.mark(10.15, 10.55, 11.00, 11.35)
    return scene


# ---------------------------------------------------------------- audio ----

def score(mix: Mix):
    # airy garden bed
    mix.tone(0.0, DUR, 4200, v=0.006, k="wind", pan=-0.25)
    mix.tone(0.1, DUR - 0.1, 3400, v=0.004, k="wind", pan=0.30)

    # bouncy happy-gardener groove 0.0-5.55
    roots = [60, 55, 57, 53]
    arp = [0, 7, 12, 16, 12, 7, 12, 19]
    for i in range(int(5.55 / 0.2)):
        t = i * 0.2
        root = roots[(i // 8) % 4]
        if i % 8 == 0:
            mix.note(t, root - 12, 0.050, 0.5, "bass")
        if i % 2 == 0:
            mix.note(t, root + arp[(i // 2) % 8], 0.026, 0.38, "ping", 0.35 * math.sin(i * 0.7))
        if i % 8 == 4:
            mix.note(t, root + 7, 0.018, 0.8, "flute", -0.30)
    for t, m in [(0.0, 84), (0.8, 88), (1.6, 91), (2.4, 88), (3.2, 86), (4.0, 84), (4.8, 88), (5.2, 91)]:
        mix.note(t, m, 0.018, 0.55, "flute", 0.25)

    # curious "wait..." moment
    mix.tone(3.80, 0.16, 900, 1320, 0.050, "ping")
    mix.tone(4.10, 0.10, 700, 900, 0.035, "ping")
    for i, t in enumerate([4.30, 4.55, 4.80, 5.05, 5.28]):
        mix.tone(t, 0.05, 1500 + 80 * i, 2050 + 90 * i, 0.018, "ping", -0.25 + 0.11 * i)

    # flick + victory sting 5.60-6.2
    mix.tone(5.66, 0.06, 2600, 3900, 0.10, "duck", 0.25)
    for i, (t, m) in enumerate([(5.72, 72), (5.84, 76), (5.96, 79), (6.08, 84)]):
        mix.note(t, m, 0.060, 0.60, "ping", 0.20)
    # triumphant bar 6.2-7.25
    for i in range(5):
        t = 6.2 + i * 0.2
        mix.note(t, 72 + [0, 4, 7, 12, 7][i], 0.032, 0.35, "ping", 0.30)
        if i % 2 == 0:
            mix.note(t, 48, 0.044, 0.40, "bass")

    # comic shock at the reveal
    mix.tone(7.30, 0.45, 180, 70, 0.130, "bass")
    mix.tone(7.30, 0.18, 1400, 500, 0.065, "ping")
    # munching / uneasy bass ticks 7.6-9.6
    for i, t in enumerate([7.75, 8.05, 8.35, 8.65, 8.95, 9.25, 9.50]):
        mix.tone(t, 0.07, 240 if i % 2 else 300, 120, 0.072, "duck", -0.30 + 0.10 * (i % 4))
    for i, t in enumerate([7.95, 8.55, 9.15, 9.55]):
        mix.note(t, 55 - (i % 2) * 2, 0.028, 0.40, "bass")

    # deadpan "wah wah" flute 9.78-10.6
    mix.tone(9.72, 0.30, 70, 45, 0.090, "bass")
    for t, m in [(9.78, 67), (10.04, 66), (10.30, 65), (10.56, 64)]:
        mix.note(t, m, 0.048, 0.42, "flute", -0.15)

    # warm resolved ending 11.05-11.9
    for i, (t, m) in enumerate([(11.10, 60), (11.22, 64), (11.34, 67), (11.46, 72)]):
        mix.note(t, m, 0.042, 0.80, "ping", 0.25 - 0.15 * i)
    mix.note(11.10, 48, 0.048, 1.00, "bass")
    mix.mark(5.60, "flick")
    mix.mark(7.30, "three bugs")
    mix.mark(9.70, "deadpan")


def write_music_wav(path: Path, mix: Mix):
    a = mix.music.copy()
    fade = int(0.05 * 48000)
    a[:fade] *= np.linspace(0, 1, fade)[:, None]
    out = int(0.30 * 48000)
    a[-out:] *= np.linspace(1, 0, out)[:, None]
    peak = float(np.max(np.abs(a)))
    if not np.isfinite(peak) or peak <= 0:
        raise ValueError("invalid audio")
    a *= 0.91 / peak
    with wave.open(str(path), "wb") as wav:
        wav.setparams((2, 2, 48000, 0, "NONE", ""))
        wav.writeframes((a * 32767).astype("<i2").tobytes())


# ------------------------------------------------------------- captions ----

CUES = [
    {"start": 0.25, "end": 1.85, "text": "My perfect flower.", "y": 0.795},
    {"start": 1.98, "end": 3.50, "text": "Not a single bug.", "y": 0.795},
    {"start": 3.85, "end": 5.40, "text": "Wait... one bug?", "y": 0.790},
    {"start": 5.85, "end": 7.00, "text": "Fixed it!", "y": 0.795},
    {"start": 7.55, "end": 9.35, "text": "Three more showed up.", "y": 0.785},
    {"start": 9.95, "end": 11.75, "text": "Fine. They live here.", "y": 0.800},
]


def write_project(scene: Stage):
    PROJECT.mkdir(parents=True, exist_ok=True)
    for name in ("project.json", "shots.json", "probe-times.txt"):
        p = PROJECT / name
        if p.exists():
            p.unlink()
    meta = {
        "style": "B6",
        "renderer": "b6-studio-62",
        "ratio": RATIO,
        "width": W,
        "height": H,
        "duration": 0,
        "story": "story.txt",
        "scene": "shots.json",
        "captions": "captions.json",
        "voice": {"path": "mix.wav"},
        "formats": {RATIO: "shots.json"},
    }
    (PROJECT / "project.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    (PROJECT / "shots.json").write_text('{"tracks":{},"shots":[]}', encoding="utf-8")
    scene.write(PROJECT)

    # captions + story + words
    (PROJECT / "captions.json").write_text(json.dumps(CUES, indent=1) + "\n", encoding="utf-8")
    story = " ".join(c["text"] for c in CUES)
    (PROJECT / "story.txt").write_text(story + "\n", encoding="utf-8")
    words = []
    for c in CUES:
        toks = c["text"].split()
        span = c["end"] - c["start"]
        weights = [len(t) + 1 for t in toks]
        total = sum(weights)
        t = c["start"]
        for tok, wt in zip(toks, weights):
            d = span * wt / total
            words.append({"text": tok.strip(".,!?").lower() or tok, "start": round(t, 3), "end": round(t + d * 0.9, 3)})
            t += d
    (PROJECT / "words.json").write_text(json.dumps(words, indent=1) + "\n", encoding="utf-8")

    # audio
    mix = Mix(DUR, seed=7)
    score(mix)
    write_music_wav(PROJECT / "mix.wav", mix)
    (PROJECT / "sound-events.json").write_text(json.dumps(mix.events, indent=2) + "\n", encoding="utf-8")

    print("wrote project to", PROJECT)
    print("shots:", len(scene.shots), "duration:", DUR, "probe times:", (PROJECT / "probe-times.txt").read_text())


if __name__ == "__main__":
    write_project(build())
