#!/usr/bin/env python3
# Revision: no-text composition re-checked before submission.
"""World's Worst Alarm Clock: Wake the Cat.

Drawn in pure Python at 1024x1024, with no text anywhere:
a frantic little alarm clock character rings both bells,
waves its arms and leans in shouting, while an orange cat
sleeps curled in a perfect circle, utterly unmoved, one
ear barely twitching. The contrast is the whole joke.
"""
import math
import os
import random
import struct
import zlib

W = H = 1024
buf = bytearray(W * H * 3)
INK = (42, 36, 52)
CREAM = (252, 246, 230)
WHITE = (255, 255, 255)


def setpx(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i:i + 3] = bytes(c)


def rect(x, y, w, h, c):
    x, y, w, h = int(x), int(y), int(w), int(h)
    for yy in range(max(0, y), min(H, y + h)):
        i = (yy * W + max(0, x)) * 3
        n = min(W, x + w) - max(0, x)
        if n > 0:
            buf[i:i + n * 3] = bytes(c) * n


def ell(cx, cy, rx, ry, c):
    for yy in range(int(cy - ry), int(cy + ry) + 1):
        if 0 <= yy < H:
            t = (yy - cy) / ry
            if abs(t) <= 1:
                dx = rx * math.sqrt(1 - t * t)
                rect(cx - dx, yy, 2 * dx, 1, c)


def circ(cx, cy, r, c):
    ell(cx, cy, r, r, c)


def rrect(x, y, w, h, r, c):
    for yy in range(int(y), int(y + h)):
        for xx in range(int(x), int(x + w)):
            qx = max(x + r - xx, 0, xx - (x + w - r))
            qy = max(y + r - yy, 0, yy - (y + h - r))
            if qx * qx + qy * qy <= r * r:
                setpx(xx, yy, c)


def poly(pts, c):
    ys = [p[1] for p in pts]
    for yy in range(int(min(ys)), int(max(ys)) + 1):
        xs = []
        for i in range(len(pts)):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % len(pts)]
            if (y1 <= yy < y2) or (y2 <= yy < y1):
                xs.append(x1 + (yy - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            rect(xs[i], yy, xs[i + 1] - xs[i], 1, c)


def line(x1, y1, x2, y2, w, c):
    steps = max(1, int(math.hypot(x2 - x1, y2 - y1)))
    for i in range(steps + 1):
        t = i / steps
        circ(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, w / 2, c)


def arc(cx, cy, rx, ry, a0, a1, w, c):
    steps = 90
    for i in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * i / steps)
        circ(cx + rx * math.cos(a), cy + ry * math.sin(a), w / 2, c)


def save(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    raw = b"".join(b"\x00" + bytes(buf[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(kind, data):
        body = kind + data
        return (struct.pack(">I", len(data)) + body
                + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as handle:
        handle.write(png)


# --- dawn bedroom wall and floor ---
rect(0, 0, W, H, (250, 226, 196))
rect(0, 756, W, 268, (196, 138, 96))
rect(0, 756, W, 12, (222, 168, 120))
circ(872, 150, 74, (255, 196, 84))          # rising sun through
circ(872, 150, 58, (255, 220, 130))         # an implied window
rrect(748, 44, 248, 248, 18, (255, 255, 255))
rrect(766, 62, 212, 212, 12, (255, 238, 200))
circ(872, 168, 52, (255, 196, 84))
rect(766, 160, 212, 10, WHITE)
rect(866, 62, 10, 212, WHITE)
ell(512, 884, 452, 104, (232, 120, 110))    # round rug
ell(512, 884, 402, 86, (244, 158, 140))
ell(512, 884, 330, 66, (250, 196, 170))

# --- the sleeping orange cat, curled in a perfect circle ---
ORANGE = (244, 152, 62)
DEEP = (214, 110, 36)
ell(620, 796, 300, 168, INK)
ell(620, 786, 286, 156, ORANGE)
ell(620, 772, 196, 104, (250, 178, 96))     # curled inner ring
# tail wrapped around the outside, striped
arc(620, 792, 262, 132, 8, 172, 54, INK)
arc(620, 792, 262, 132, 8, 172, 42, ORANGE)
for ang in (28, 58, 88, 118, 148):
    a = math.radians(ang)
    x = 620 + 262 * math.cos(a)
    y = 792 + 132 * math.sin(a)
    line(x, y - 18, x, y + 18, 15, DEEP)
# back stripes
for sx in (520, 620, 720):
    arc(sx, 742, 44, 66, 200, 340, 15, DEEP)
# head resting on paws, eyes shut in total peace
circ(452, 730, 128, INK)
circ(452, 722, 117, ORANGE)
for ex in (372, 532):                        # ears, one twitching
    poly([(ex - 52, 668), (ex - 30, 540), (ex + 62, 622)], INK)
    poly([(ex - 34, 650), (ex - 20, 572), (ex + 42, 618)], ORANGE)
    poly([(ex - 20, 632), (ex - 12, 592), (ex + 24, 616)],
         (250, 180, 170))
arc(542, 556, 40, 30, -70, 40, 9, DEEP)      # ear-twitch motion
arc(556, 548, 58, 44, -70, 40, 8, DEEP)
ell(452, 782, 78, 52, CREAM)                 # muzzle
arc(402, 726, 34, 22, 15, 165, 11, INK)      # closed eyes
arc(502, 726, 34, 22, 15, 165, 11, INK)
poly([(436, 756), (468, 756), (452, 776)], (226, 102, 118))
arc(452, 782, 26, 18, 10, 170, 8, INK)       # content little mouth
for bx in (352, 552):
    ell(bx, 770, 32, 19, (250, 170, 150))    # blush
for px in (392, 512):                        # paws tucked under chin
    ell(px, 852, 62, 32, INK)
    ell(px, 846, 53, 26, CREAM)
# sleep bubbles drifting up, unbothered
for bx, by, br in ((356, 560, 20), (316, 496, 28), (262, 416, 38)):
    circ(bx, by, br, (190, 220, 245))
    circ(bx - br // 3, by - br // 3, max(5, br // 3), WHITE)

# --- the frantic alarm clock, giving it everything ---
RED = (226, 62, 62)
# legs mid-jump, arms waving
line(196, 700, 150, 806, 34, INK)
line(150, 806, 104, 806, 30, INK)
line(300, 700, 352, 792, 34, INK)
line(352, 792, 404, 778, 30, INK)
line(118, 540, 40, 420, 30, INK)             # left arm flung up
circ(36, 408, 26, INK)
circ(36, 408, 19, CREAM)
line(378, 520, 486, 452, 30, INK)            # right arm pointing
circ(498, 446, 26, INK)
circ(498, 446, 19, CREAM)
# bells and hammer, ringing hard
for bx, tilt in ((140, -1), (356, 1)):
    ell(bx, 330, 78, 52, INK)
    ell(bx, 322, 68, 44, (250, 190, 70))
    line(bx - tilt * 30, 372, 248, 420, 20, INK)
line(248, 420, 248, 330, 18, INK)
circ(248, 316, 26, INK)
circ(248, 316, 19, RED)
for bx in (140, 356):                        # ring waves
    for rr in (104, 140):
        arc(bx, 330, rr, rr * 0.72, 150, 330, 10, (226, 120, 60))
# round red body and cream face
circ(248, 548, 178, INK)
circ(248, 548, 166, RED)
circ(248, 548, 138, INK)
circ(248, 548, 128, CREAM)
for k in range(12):                          # hour ticks, no numerals
    a = math.radians(k * 30)
    r0 = 104 if k % 3 else 96
    line(248 + r0 * math.cos(a), 548 + r0 * math.sin(a),
         248 + 118 * math.cos(a), 548 + 118 * math.sin(a),
         9 if k % 3 else 13, INK)
line(248, 548, 248, 452, 17, INK)            # hands at seven sharp
line(248, 548, 326, 548, 17, INK)
circ(248, 548, 17, RED)
# desperate face over the dial: squeezed eyes, shouting mouth
arc(196, 516, 30, 20, 180, 345, 12, INK)
arc(300, 516, 30, 20, 195, 360, 12, INK)
ell(248, 622, 40, 48, INK)
ell(248, 626, 31, 39, (140, 44, 56))
ell(248, 648, 20, 16, (244, 130, 140))
for sx, sy in ((92, 452), (404, 452), (70, 620), (426, 620)):
    line(sx, sy, sx + (26 if sx < 248 else -26), sy - 30, 9,
         (226, 120, 60))                     # sweat / effort marks
    circ(sx + (30 if sx < 248 else -30), sy - 40, 8, (120, 190, 235))

save("/output/entry.png")
