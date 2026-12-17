#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard -- entry.

Draws one 1024x1024 picture (entry.png under MAKEFUN_OUTPUT_DIR,
default /output) with the pure standard library: a big orange cat
sitting squarely on a keyboard, one paw still planted on the keys,
the other raised palm-out in denial, side-eyeing the monitor where
rows of gibberish glow. Flat bold shapes so the one-frame gag --
caught in the act, denying everything -- reads at thumbnail size.
"""
import os
import struct
import zlib

W = H = 1024
buf = bytearray(W * H * 3)


def blend(x, y, color, a=1.0):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        if a >= 1.0:
            buf[i:i + 3] = bytes(color)
        else:
            for k in range(3):
                buf[i + k] = int(buf[i + k] * (1 - a) + color[k] * a)


def rect(x0, y0, x1, y1, color, a=1.0):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            blend(x, y, color, a)


def ellipse(cx, cy, rx, ry, color, a=1.0):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if d <= 1.0:
                blend(x, y, color, a if d < 0.97 else a * 0.6)


def circle(cx, cy, r, color, a=1.0):
    ellipse(cx, cy, r, r, color, a)


def polygon(points, color, a=1.0):
    ys = [p[1] for p in points]
    for y in range(max(0, min(ys)), min(H, max(ys) + 1)):
        nodes = []
        n = len(points)
        for i in range(n):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            rect(int(nodes[i]), y, int(nodes[i + 1]) + 1, y + 1, color, a)


def thick_line(x1, y1, x2, y2, width, color, a=1.0):
    r = width / 2
    for y in range(int(min(y1, y2) - r), int(max(y1, y2) + r) + 1):
        for x in range(int(min(x1, x2) - r), int(max(x1, x2) + r) + 1):
            dx, dy = x2 - x1, y2 - y1
            t = max(0.0, min(1.0, ((x - x1) * dx + (y - y1) * dy) / (dx * dx + dy * dy)))
            px, py = x1 + t * dx, y1 + t * dy
            if (x - px) ** 2 + (y - py) ** 2 <= r * r:
                blend(x, y, color, a)


def rrect(x0, y0, x1, y1, rad, color, a=1.0):
    rect(x0 + rad, y0, x1 - rad, y1, color, a)
    rect(x0, y0 + rad, x1, y1 - rad, color, a)
    for cx, cy in ((x0 + rad, y0 + rad), (x1 - rad, y0 + rad),
                   (x0 + rad, y1 - rad), (x1 - rad, y1 - rad)):
        circle(cx, cy, rad, color, a)


# palette
NAVY, NAVY2 = (22, 35, 61), (12, 20, 38)
SCREEN, SCREEN2 = (191, 232, 255), (140, 205, 245)
INK = (24, 60, 86)
FRAME = (38, 46, 66)
DESK = (52, 42, 58)
KEYS, KEY = (208, 214, 226), (238, 241, 247)
KEYDARK = (150, 160, 178)
ORANGE, ORANGE_D = (245, 154, 60), (214, 116, 32)
CREAM = (255, 240, 214)
PINK = (244, 140, 160)
DARK = (40, 30, 28)
WHITE = (255, 255, 255)
RED = (232, 76, 76)

# background: night-room gradient + screen glow halo
for y in range(H):
    t = y / H
    rect(0, y, W, y + 1, tuple(int(NAVY[k] + (NAVY2[k] - NAVY[k]) * t) for k in range(3)))
ellipse(350, 280, 420, 300, SCREEN, 0.16)
ellipse(350, 280, 300, 210, SCREEN, 0.14)

# monitor (back left), gibberish glowing on screen
rrect(64, 64, 636, 486, 26, FRAME)
for y in range(92, 458):
    t = (y - 92) / 366
    rect(92, y, 608, y + 1,
         tuple(int(SCREEN[k] + (SCREEN2[k] - SCREEN[k]) * t) for k in range(3)))
rect(300, 486, 400, 540, FRAME)          # stand neck
rrect(230, 532, 470, 562, 12, FRAME)    # stand foot
# typed gibberish: rows of dash-glyphs, denser as the paw mashes on
rows = [(130, [46, 30, 58, 24, 40]), (182, [30, 62, 26, 48, 34, 22]),
        (234, [70, 26, 26, 54, 30]), (286, [24, 24, 24, 24, 24, 24, 24]),
        (338, [52, 38, 66, 28, 44])]
for y, widths in rows:
    x = 128
    for w in widths:
        rrect(x, y, x + w, y + 22, 9, INK, 0.85)
        x += w + 18
rrect(128, 392, 150, 430, 4, RED)       # blinking cursor block
rrect(168, 398, 330, 420, 9, INK, 0.85)

# desk
rect(0, 880, W, H, DESK)
ellipse(512, 985, 520, 90, (0, 0, 0), 0.25)

# keyboard: big trapezoid in the foreground, key grid in perspective
polygon([(120, 1024), (820, 1024), (700, 690), (250, 690)], KEYS)
polygon([(120, 1024), (820, 1024), (800, 972), (150, 972)], KEYDARK)
for row in range(4):
    y0 = 716 + row * 66
    inset = 268 - row * 26
    kw = 52 + row * 7
    for col in range(8):
        x0 = inset + col * (kw + 12)
        if x0 + kw > 830 - row * 4:
            break
        pressed = (row == 2 and col == 3) or (row == 3 and col == 3)
        rrect(x0, y0, x0 + kw, y0 + 46, 9, RED if pressed else KEY)
rrect(330, 958, 640, 1002, 10, KEY)     # spacebar

# tail curling around the left of the keyboard, striped
for i in range(26):
    t = i / 25
    x = 520 - 330 * t
    y = 982 - 96 * (t ** 1.6) + 20 * (t ** 3)
    circle(int(x), int(y), 34, ORANGE_D if i % 6 in (3, 4) else ORANGE)

# cat body sitting on the keyboard
ellipse(712, 790, 238, 262, ORANGE)
ellipse(700, 845, 138, 168, CREAM)      # belly
for i, dx in enumerate((-150, -70, 90, 165)):   # body stripes
    thick_line(712 + dx, 640 + abs(dx) // 3, 712 + dx * 1.12, 730 + abs(dx) // 3,
               17, ORANGE_D, 0.75)

# planted front leg + paw mashing the red keys
thick_line(615, 795, 478, 878, 84, ORANGE)
ellipse(462, 892, 70, 46, ORANGE)
for dx in (-36, 0, 36):
    thick_line(462 + dx, 864, 462 + dx, 896, 7, ORANGE_D)

# raised denying paw, palm out with toe beans
thick_line(855, 770, 905, 640, 80, ORANGE)
ellipse(912, 600, 62, 74, ORANGE)
ellipse(912, 622, 30, 34, PINK)
for dx, dy in ((-38, -34), (0, -48), (38, -34)):
    ellipse(912 + dx, 600 + dy, 15, 19, PINK)

# head
polygon([(566, 330), (596, 168), (692, 282)], ORANGE)    # left ear
polygon([(858, 330), (828, 168), (732, 282)], ORANGE)    # right ear
polygon([(592, 306), (610, 216), (662, 282)], PINK)
polygon([(832, 306), (814, 216), (762, 282)], PINK)
circle(712, 440, 196, ORANGE)
for dx in (-64, 0, 64):                                  # forehead stripes
    thick_line(712 + dx, 262, 712 + dx, 322, 16, ORANGE_D, 0.8)
ellipse(712, 545, 108, 74, CREAM)                        # muzzle
ellipse(640, 520, 44, 26, PINK, 0.45)                    # blush
ellipse(784, 520, 44, 26, PINK, 0.45)

# innocent side-eye: big whites, pupils slid toward the monitor
for cx in (632, 792):
    ellipse(cx, 438, 52, 62, WHITE)
    circle(cx - 26, 446, 21, DARK)
    circle(cx - 33, 438, 7, WHITE)
    thick_line(cx - 46, 352, cx + 40, 338, 11, ORANGE_D)  # raised brows

# nose + tiny denying mouth, whiskers
polygon([(690, 516), (734, 516), (712, 540)], PINK)
thick_line(712, 540, 712, 556, 6, DARK)
thick_line(712, 556, 688, 570, 6, DARK)
thick_line(712, 556, 736, 570, 6, DARK)
for dy, tilt in ((-16, -26), (8, 0), (32, 28)):
    thick_line(600, 528 + dy, 452, 528 + dy + tilt, 6, WHITE, 0.85)
    thick_line(824, 528 + dy, 972, 528 + dy + tilt, 6, WHITE, 0.85)

# sweat drop of the caught: denial is not going well
polygon([(928, 300), (902, 362), (954, 362)], SCREEN)
circle(928, 364, 27, SCREEN)
circle(918, 356, 8, WHITE)


def write_png(path):
    raw = b"".join(b"\x00" + bytes(buf[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    size = write_png(os.path.join(out_dir, "entry.png"))
    print(f"entry.png {W}x{H} {size} bytes")


if __name__ == "__main__":
    main()
