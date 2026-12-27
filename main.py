"""Draw the penguin's cozy lighthouse night shift as a 1024x1024 PNG."""

import math
import os
import struct
import zlib

W = H = 1024
fb = bytearray(W * H * 3)
DARK = (28, 32, 40)

def rect(x0, y0, x1, y1, c):
    x0, x1 = max(0, int(x0)), min(W, int(x1))
    y0, y1 = max(0, int(y0)), min(H, int(y1))
    if x0 >= x1 or y0 >= y1:
        return
    row = bytes(c) * (x1 - x0)
    for y in range(y0, y1):
        o = (y * W + x0) * 3
        fb[o:o + len(row)] = row

def circle(cx, cy, r, c):
    cx, cy, r = int(cx), int(cy), int(r)
    for dy in range(-r, r + 1):
        dx = math.isqrt(max(0, r * r - dy * dy))
        rect(cx - dx, cy + dy, cx + dx + 1, cy + dy + 1, c)

def ellipse(cx, cy, rx, ry, c):
    cx, cy, rx, ry = int(cx), int(cy), int(rx), int(ry)
    for dy in range(-ry, ry + 1):
        dx = int(rx * math.sqrt(max(0.0, 1.0 - (dy * dy) / max(1, ry * ry))))
        rect(cx - dx, cy + dy, cx + dx + 1, cy + dy + 1, c)

def poly(pts, c):
    ys = [p[1] for p in pts]
    for y in range(max(0, int(min(ys))), min(H - 1, int(max(ys))) + 1):
        xs = []
        py = y + 0.5
        for i in range(len(pts)):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % len(pts)]
            if (y1 <= py < y2) or (y2 <= py < y1):
                xs.append(x1 + (py - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            rect(int(xs[i]), y, int(xs[i + 1]) + 1, y + 1, c)

def line(x0, y0, x1, y1, w, c):
    n = max(1, int(max(abs(x1 - x0), abs(y1 - y0))))
    for i in range(n + 1):
        t = i / n
        circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, max(1, w // 2), c)

def outline(pts, w=5, c=DARK):
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        line(a[0], a[1], b[0], b[1], w, c)

def oc(cx, cy, r, fill, w=5):
    circle(cx, cy, r + w, DARK)
    circle(cx, cy, r, fill)

def oe(cx, cy, rx, ry, fill, w=5):
    ellipse(cx, cy, rx + w, ry + w, DARK)
    ellipse(cx, cy, rx, ry, fill)

# Sky gradient
for i in range(14):
    t = i / 13
    c = (int(12 + 22 * t), int(20 + 38 * t), int(52 + 52 * t))
    rect(0, i * 50, W, (i + 1) * 50 + 1, c)
crescent_sky = (20, 36, 72)

# Moon and stars
circle(138, 132, 52, DARK)
circle(138, 132, 46, (255, 232, 164))
circle(162, 116, 44, crescent_sky)
for sx, sy, sr in [(285,76,3),(392,118,2),(720,68,3),(872,128,2),(952,54,3),
                   (620,142,2),(104,268,2),(248,218,2),(770,232,2),(920,258,3)]:
    circle(sx, sy, sr, (255, 242, 194))
for sx, sy in [(255,102),(846,104),(970,298)]:
    line(sx - 10, sy, sx + 10, sy, 3, (255, 244, 200))
    line(sx, sy - 10, sx, sy + 10, 3, (255, 244, 200))

# Warm lighthouse beam over sky and sea
poly([(586, 176), (1024, 520), (1024, 872), (586, 286)], (214, 144, 58))
poly([(590, 192), (1024, 584), (1024, 820), (590, 266)], (246, 194, 92))
poly([(594, 204), (1024, 648), (1024, 780), (594, 250)], (255, 230, 150))
poly([(596, 214), (1024, 690), (1024, 752), (596, 238)], (255, 248, 202))

# Sea and distant waves
rect(0, 680, W, H, (18, 66, 86))
for x, y, w in [(40,712,80),(180,736,65),(320,708,90),(590,730,70),(760,700,80),(900,746,60)]:
    line(x, y, x + w, y, 4, (42, 110, 128))

# Rock base
ellipse(430, 730, 195, 88, DARK)
ellipse(430, 727, 186, 79, (62, 72, 86))
ellipse(368, 700, 112, 52, (84, 98, 112))
ellipse(502, 712, 98, 58, (72, 84, 99))
ellipse(378, 684, 76, 36, (108, 122, 136))

# Tapered striped tower
def half(y):
    return 62 + (y - 360) * 44 / 340

def tower_band(y0, y1, c):
    poly([(430 - half(y0), y0), (430 + half(y0), y0),
          (430 + half(y1), y1), (430 - half(y1), y1)], c)

tower_band(356, 692, (250, 235, 205))
for y0, y1 in [(398, 452), (512, 566), (616, 670)]:
    tower_band(y0, y1, (203, 72, 58))
line(366, 360, 318, 692, 7, DARK)
line(494, 360, 542, 692, 7, DARK)
line(318, 691, 542, 691, 7, DARK)

# Door and porthole
rect(404, 600, 456, 690, DARK)
rect(408, 604, 452, 690, (35, 60, 86))
circle(430, 602, 26, DARK)
circle(430, 602, 20, (35, 60, 86))
circle(444, 650, 5, (244, 190, 70))
oc(430, 502, 17, (70, 120, 150), 5)

# Oversized cutaway lantern room
rect(262, 130, 654, 360, DARK)
rect(270, 138, 646, 352, (24, 44, 58))
ellipse(510, 246, 150, 92, (70, 54, 48))
ellipse(530, 228, 110, 68, (112, 78, 52))

# Roof and finial
poly([(236, 136), (678, 136), (466, 54)], (203, 72, 58))
outline([(236, 136), (678, 136), (466, 54)], 7)
line(466, 56, 466, 30, 7, DARK)
oc(466, 24, 10, (244, 190, 70), 4)

# Lamp halo behind machinery
circle(558, 218, 74, (154, 94, 45))
circle(558, 218, 60, (226, 146, 58))
circle(558, 218, 48, (255, 205, 102))

# Belt connecting bicycle wheel to lamp gear
line(430, 318, 548, 252, 5, DARK)
line(430, 330, 548, 282, 5, DARK)
for i in range(6):
    t = i / 5
    line(438 + t * 92, 316 + t * 12, 448 + t * 92, 318 + t * 10, 3, (203, 72, 58))

# Tiny bicycle
oc(366, 316, 21, (54, 68, 84), 5)
oc(438, 316, 21, (54, 68, 84), 5)
line(366, 316, 404, 274, 6, (203, 72, 58))
line(404, 274, 438, 316, 6, (203, 72, 58))
line(390, 316, 404, 274, 6, (203, 72, 58))
line(438, 316, 448, 258, 5, DARK)
line(436, 259, 464, 259, 6, DARK)
oc(390, 316, 9, (244, 146, 46), 4)
line(372, 328, 404, 308, 4, DARK)
line(406, 329, 388, 306, 4, DARK)

# Penguin body, larger and centered on bicycle
oe(392, 262, 46, 60, (30, 34, 42), 6)
oe(398, 274, 30, 44, (250, 247, 235), 4)
# Head and face
oc(400, 192, 34, (30, 34, 42), 6)
ellipse(406, 193, 24, 20, (250, 247, 235))
# Wide determined eye and sleepy half-lidded eye
oc(389, 185, 9, (255, 255, 240), 3)
oc(420, 187, 10, (255, 255, 240), 3)
circle(391, 185, 4, DARK)
circle(423, 188, 4, DARK)
line(413, 179, 431, 183, 4, DARK)
line(381, 176, 396, 175, 4, DARK)
# Beak and tiny smile
poly([(420, 200), (462, 208), (422, 220)], (244, 146, 46))
outline([(420, 200), (462, 208), (422, 220)], 4)
line(430, 222, 446, 226, 3, DARK)
# Tiny keeper cap askew
poly([(374, 166), (434, 152), (440, 169), (371, 184)], (38, 62, 110))
outline([(374, 166), (434, 152), (440, 169), (371, 184)], 5)
line(370, 183, 442, 168, 5, DARK)
line(378, 176, 432, 163, 3, (244, 190, 70))
# Flippers
line(432, 262, 462, 258, 11, (30, 34, 42))
ellipse(348, 254, 14, 26, (30, 34, 42))
# Feet on pedals
ellipse(376, 318, 19, 9, (244, 146, 46))
ellipse(418, 304, 19, 9, (244, 146, 46))
# Cocoa mug and steam
rect(326, 230, 362, 266, DARK)
rect(331, 234, 359, 263, (203, 72, 58))
line(326, 252, 315, 252, 6, DARK)
line(338, 226, 334, 210, 3, (255, 242, 205))
line(350, 224, 354, 210, 3, (255, 242, 205))
# Sweat, effort puff, motion arcs
circle(438, 172, 6, (112, 180, 206))
circle(452, 158, 5, (112, 180, 206))
circle(342, 204, 9, (226, 206, 190))
circle(326, 196, 6, (226, 206, 190))
line(338, 326, 362, 336, 3, (250, 235, 205))
line(348, 340, 374, 348, 3, (250, 235, 205))
# Lamp globe and gear
oc(558, 218, 38, (255, 246, 190), 6)
circle(558, 218, 23, (255, 255, 226))
oc(548, 258, 11, (203, 72, 58), 4)
line(548, 258, 558, 240, 4, DARK)

# Room edge and gallery rail
outline([(262, 130), (262, 360), (654, 360), (654, 130)], 7)
rect(244, 361, 672, 371, DARK)
for x in (270, 340, 410, 480, 550, 620):
    line(x, 361, x, 384, 5, DARK)

# Sleepy boats under the beam
def boat(cx, cy, s, cap=False):
    hull = [(cx - 50*s, cy - 8*s), (cx + 52*s, cy - 8*s),
            (cx + 36*s, cy + 30*s), (cx - 38*s, cy + 30*s)]
    poly(hull, (44, 54, 76))
    outline(hull, 5)
    rect(cx - 24*s, cy - 46*s, cx + 24*s, cy - 5*s, DARK)
    rect(cx - 19*s, cy - 41*s, cx + 19*s, cy - 10*s, (250, 235, 205))
    for ex in (-10, 10):
        line(cx + (ex - 6)*s, cy - 27*s, cx + ex*s, cy - 22*s, 3, DARK)
        line(cx + ex*s, cy - 22*s, cx + (ex + 6)*s, cy - 27*s, 3, DARK)
    circle(cx, cy - 15*s, 2, DARK)
    line(cx - 32*s, cy + 4*s, cx + 32*s, cy + 4*s, 4, (244, 190, 70))
    if cap:
        poly([(cx - 17*s, cy - 46*s), (cx + 18*s, cy - 46*s),
              (cx + 38*s, cy - 28*s), (cx + 32*s, cy - 3*s)], (203, 72, 58))
        line(cx - 17*s, cy - 44*s, cx + 38*s, cy - 20*s, 4, (250, 235, 205))
        circle(cx + 42*s, cy - 2*s, 5*s, (250, 235, 205))

boat(802, 792, 1.05, False)
boat(918, 740, 0.78, True)

# Cradling waves and highlights
for x, y, rx in [(728, 840, 74), (832, 830, 92), (922, 798, 66), (678, 868, 92)]:
    ellipse(x, y, rx, 23, (28, 92, 112))
for x, y, w in [(684,846,96),(788,854,84),(886,818,60),(738,790,58),(858,764,48)]:
    line(x, y, x + w, y, 5, (255, 220, 140))
# Foreground rolling sea
rect(0, 900, W, H, (16, 58, 78))
for x, y, rx in [(80, 930, 120), (300, 948, 150), (560, 928, 130), (820, 946, 160), (1010, 920, 100)]:
    ellipse(x, y, rx, 34, (22, 78, 98))
for x, y, w in [(90,904,95),(430,900,110),(690,910,120),(900,900,80)]:
    line(x, y, x + w, y, 5, (54, 132, 146))
# Small buoy
oc(960, 866, 12, (203, 72, 58), 5)
line(960, 850, 960, 826, 5, DARK)
poly([(946, 830), (974, 830), (960, 814)], (244, 190, 70))
outline([(946, 830), (974, 830), (960, 814)], 4)

# Encode RGB PNG
def chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xffffffff)

raw = bytearray((W * 3 + 1) * H)
for y in range(H):
    o = y * (W * 3 + 1)
    raw[o] = 0
    raw[o + 1:o + 1 + W * 3] = fb[y * W * 3:(y + 1) * W * 3]
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
       + chunk(b"IEND", b""))

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(png)
except OSError:
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"), "wb") as f:
        f.write(png)
