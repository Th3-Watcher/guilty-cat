#!/usr/bin/env python3
"""guilty-cat: a very guilty cat, next to a freshly knocked-over coffee
mug, working hard to look like it had nothing to do with it.

The judge compares the IMAGE at /output/entry.png, so the whole scene
is drawn in pure-stdlib Python — no PIL, no ImageMagick, no ffmpeg
(the grading sandbox carries none of them):

* warm cream wall, wood floor with baseboard and board seams,
* a white mug lying on its side, red rim, handle arching up,
  dark coffee pooled under it, splash drops mid-air, steam wisps,
  wobbly motion lines above,
* a trail of tiny coffee paw prints leading from the puddle
  straight to the cat — the evidence it is ignoring,
* the cat sitting stiff as a loaf: grey body, dark stripes, haunches,
  pale belly, tense straight forelegs, tail curled over its paws,
  ears swivelled back, huge white eyes with pinpoint pupils,
  splayed whiskers, pink blush of embarrassment,
* its defense, top of the card, dot-matrix 5x7 at 3x:

    Caught? Define caught. I was stress-testing the vase
    from its flight envelope. The results are on the carpet.

PNG encoding is zlib + struct only; the same line is mirrored to
/output/entry.txt as a text-round backup.
"""
import os
import struct
import zlib
from pathlib import Path

W, H = 900, 600
LINE = ("Caught? Define caught. I was stress-testing the vase "
        "from its flight envelope. The results are on the carpet.")

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

# 5x7 dot-matrix font, drawn at 3x scale.
FONT = {
    "A": (0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "B": (0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E),
    "C": (0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E),
    "D": (0x1C, 0x12, 0x11, 0x11, 0x11, 0x12, 0x1C),
    "E": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F),
    "F": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10),
    "G": (0x0E, 0x11, 0x10, 0x17, 0x11, 0x11, 0x0F),
    "H": (0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "I": (0x0E, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "J": (0x07, 0x02, 0x02, 0x02, 0x02, 0x12, 0x0C),
    "K": (0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11),
    "L": (0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F),
    "M": (0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11),
    "N": (0x11, 0x11, 0x19, 0x15, 0x13, 0x11, 0x11),
    "O": (0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "P": (0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10),
    "Q": (0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D),
    "R": (0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11),
    "S": (0x0F, 0x10, 0x10, 0x0E, 0x01, 0x01, 0x1E),
    "T": (0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
    "U": (0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "V": (0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04),
    "W": (0x11, 0x11, 0x11, 0x15, 0x15, 0x1B, 0x11),
    "X": (0x11, 0x11, 0x0A, 0x04, 0x0A, 0x11, 0x11),
    "Y": (0x11, 0x11, 0x0A, 0x04, 0x04, 0x04, 0x04),
    "Z": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F),
    "a": (0x00, 0x00, 0x0E, 0x01, 0x0D, 0x11, 0x0F),
    "b": (0x10, 0x10, 0x1E, 0x11, 0x11, 0x11, 0x1E),
    "c": (0x00, 0x00, 0x0E, 0x11, 0x10, 0x11, 0x0E),
    "d": (0x01, 0x01, 0x0F, 0x11, 0x11, 0x11, 0x0F),
    "e": (0x00, 0x00, 0x0E, 0x11, 0x1F, 0x10, 0x0E),
    "f": (0x06, 0x09, 0x08, 0x1C, 0x08, 0x08, 0x08),
    "g": (0x00, 0x0F, 0x11, 0x11, 0x0F, 0x01, 0x0E),
    "h": (0x10, 0x10, 0x1E, 0x11, 0x11, 0x11, 0x11),
    "i": (0x04, 0x00, 0x0C, 0x04, 0x04, 0x04, 0x0E),
    "j": (0x02, 0x00, 0x06, 0x02, 0x02, 0x12, 0x0C),
    "k": (0x10, 0x10, 0x12, 0x14, 0x18, 0x14, 0x12),
    "l": (0x0C, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "m": (0x00, 0x00, 0x1A, 0x15, 0x15, 0x15, 0x15),
    "n": (0x00, 0x00, 0x1E, 0x11, 0x11, 0x11, 0x11),
    "o": (0x00, 0x00, 0x0E, 0x11, 0x11, 0x11, 0x0E),
    "p": (0x00, 0x00, 0x1E, 0x11, 0x1E, 0x10, 0x10),
    "q": (0x00, 0x00, 0x0F, 0x11, 0x0F, 0x01, 0x01),
    "r": (0x00, 0x00, 0x0F, 0x10, 0x10, 0x10, 0x10),
    "s": (0x00, 0x00, 0x0F, 0x10, 0x0E, 0x01, 0x1E),
    "t": (0x08, 0x08, 0x1C, 0x08, 0x08, 0x09, 0x06),
    "u": (0x00, 0x00, 0x11, 0x11, 0x11, 0x13, 0x0D),
    "v": (0x00, 0x00, 0x11, 0x11, 0x11, 0x0A, 0x04),
    "w": (0x00, 0x00, 0x11, 0x15, 0x15, 0x15, 0x0A),
    "x": (0x00, 0x00, 0x11, 0x0A, 0x04, 0x0A, 0x11),
    "y": (0x00, 0x00, 0x11, 0x11, 0x0F, 0x01, 0x0E),
    "z": (0x00, 0x00, 0x1F, 0x02, 0x04, 0x08, 0x1F),
    " ": (0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00),
    ".": (0x00, 0x00, 0x00, 0x00, 0x00, 0x0C, 0x0C),
    ",": (0x00, 0x00, 0x00, 0x0C, 0x0C, 0x04, 0x08),
    "-": (0x00, 0x00, 0x00, 0x1F, 0x00, 0x00, 0x00),
    "'": (0x04, 0x04, 0x08, 0x00, 0x00, 0x00, 0x00),
    "?": (0x0E, 0x11, 0x01, 0x06, 0x04, 0x00, 0x04),
}

# Scene palette (RGB).
WALL = (247, 238, 224)
FLOOR = (210, 180, 140)
BASE = (170, 130, 95)
INK = (35, 31, 30)
CAT = (150, 150, 155)
CAT_D = (105, 105, 112)
BELLY = (205, 203, 208)
EYE_W = (255, 255, 255)
COFFEE = (75, 46, 28)
MUG_W = (252, 250, 246)
MUG_R = (200, 70, 60)
SHADOW = (185, 160, 128)
BLUSH = (222, 120, 116)
STEAM = (200, 196, 190)

img = bytearray(b"\x00" * (W * H * 3))


def fill_rect(x0, y0, x1, y1, color):
    x0 = max(0, x0); x1 = min(W - 1, x1)
    y0 = max(0, y0); y1 = min(H - 1, y1)
    r, g, b = color
    for y in range(y0, y1 + 1):
        base = y * W
        for x in range(x0, x1 + 1):
            off = (base + x) * 3
            img[off] = r; img[off + 1] = g; img[off + 2] = b


def fill_ellipse(cx, cy, rx, ry, color):
    r, g, b = color
    for dy in range(-ry, ry + 1):
        yy = cy + dy
        if yy < 0 or yy >= H:
            continue
        span = rx * (1 - (dy * dy) / (ry * ry)) if ry else rx
        half = int(span)
        for x in range(cx - half, cx + half + 1):
            if 0 <= x < W:
                off = (yy * W + x) * 3
                img[off] = r; img[off + 1] = g; img[off + 2] = b


def draw_dot(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        off = (y * W + x) * 3
        img[off], img[off + 1], img[off + 2] = color


def draw_line(x0, y0, x1, y1, color, width=1):
    dx, dy = abs(x1 - x0), abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy
    x, y = x0, y0
    while True:
        for wx in range(width):
            for wy in range(width):
                draw_dot(x + wx, y + wy, color)
        if x == x1 and y == y1:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy; x += sx
        if e2 < dx:
            err += dx; y += sy


def draw_polygon(pts, color):
    ys = [p[1] for p in pts]
    for y in range(min(ys), max(ys) + 1):
        xs = []
        for i in range(len(pts)):
            x_a, y_a = pts[i]
            x_b, y_b = pts[(i + 1) % len(pts)]
            if (y_a <= y < y_b) or (y_b <= y < y_a):
                t = (y - y_a) / (y_b - y_a)
                xs.append(int(x_a + t * (x_b - x_a)))
        if not xs:
            continue
        xs.sort()
        for pair in range(0, len(xs) - 1, 2):
            for x in range(xs[pair], xs[pair + 1] + 1):
                draw_dot(x, y, color)


def draw_char(ch, x, y, color, scale=3):
    glyph = FONT.get(ch)
    if not glyph:
        return
    for gy in range(7):
        bits = glyph[gy]
        if not bits:
            continue
        for bit in range(5):
            if bits & (1 << (4 - bit)):
                fill_rect(x + bit * scale, y + gy * scale,
                          x + bit * scale + scale - 1,
                          y + gy * scale + scale - 1, color)


def text_width(s, scale=3):
    return len(s) * 6 * scale - scale


def draw_text_centered(s, y, color, scale=3):
    x0 = (W - text_width(s, scale)) // 2
    for i, ch in enumerate(s):
        draw_char(ch, x0 + i * 6 * scale, y, color, scale)


def save_png(path):
    raw = b"".join(
        b"\x00" + bytes(img[y * W * 3:(y + 1) * W * 3]) for y in range(H)
    )

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    Path(path).write_bytes(png)


def paw_print(x, y, color):
    """One tiny paw print: a pad plus three toes, angled by (dx, dy)."""
    fill_ellipse(x, y, 9, 6, color)                 # pad
    for tx, ty in ((-8, -8), (0, -11), (8, -8)):    # toes
        fill_ellipse(x + tx, y + ty, 3, 3, color)


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)

    # --- room ---
    fill_rect(0, 0, W - 1, H - 1, WALL)
    floor_y = 470
    fill_rect(0, floor_y, W - 1, H - 1, FLOOR)
    fill_rect(0, floor_y - 14, W - 1, floor_y - 1, BASE)
    for fx in range(0, W, 90):
        draw_line(fx, floor_y, fx - 24, H - 1, (190, 158, 118))
    for fy in range(floor_y + 60, H, 70):
        draw_line(0, fy, W - 1, fy, (198, 168, 128), width=1)

    # --- ground shadows ---
    fill_ellipse(300, 502, 150, 24, SHADOW)
    fill_ellipse(560, 506, 170, 28, SHADOW)

    # --- coffee spill and splash (fresh: still steaming) ---
    fill_ellipse(330, 497, 95, 20, COFFEE)
    fill_ellipse(248, 505, 26, 9, COFFEE)
    for sx, sy in ((405, 470), (418, 448), (392, 455), (372, 440)):
        fill_ellipse(sx, sy, 5, 3, COFFEE)
    draw_line(400, 480, 415, 455, COFFEE, width=2)
    draw_line(388, 484, 372, 445, COFFEE, width=2)
    # steam wisps curling off the fresh puddle
    draw_line(300, 470, 296, 452, STEAM, width=3)
    draw_line(296, 452, 304, 438, STEAM, width=3)
    draw_line(352, 468, 348, 450, STEAM, width=3)
    draw_line(348, 450, 356, 436, STEAM, width=3)

    # --- fallen mug (lying on its side, handle up) ---
    fill_rect(275, 452, 395, 496, MUG_W)
    fill_ellipse(275, 474, 22, 22, MUG_W)
    fill_ellipse(395, 474, 22, 22, MUG_W)
    fill_ellipse(275, 474, 14, 14, COFFEE)
    fill_rect(275, 448, 395, 458, MUG_R)
    draw_line(275, 490, 395, 490, MUG_R, width=2)
    draw_line(400, 452, 430, 430, MUG_W, width=8)
    draw_line(430, 430, 462, 448, MUG_W, width=8)
    draw_line(462, 448, 466, 466, MUG_W, width=8)
    # a last drop dripping off the rim
    fill_ellipse(388, 462, 3, 5, COFFEE)
    # wobbly motion lines above the fallen mug
    for mx in range(250, 380, 30):
        draw_line(mx, 415, mx + 14, 422, (120, 100, 88), width=2)

    # --- evidence: coffee paw prints puddle -> cat ---
    for px, py in ((240, 470), (290, 452), (340, 448), (390, 452),
                   (440, 460), (490, 468)):
        paw_print(px, py, COFFEE)

    # --- the cat, sitting stiffly, staring wide-eyed ---
    cx = 560
    draw_line(cx + 88, 470, cx + 130, 480, CAT_D, width=12)   # tail
    draw_line(cx + 130, 480, cx + 138, 500, CAT_D, width=12)
    fill_ellipse(cx, 400, 95, 78, CAT)                        # body
    fill_ellipse(cx - 60, 455, 55, 48, CAT)                   # haunches
    fill_ellipse(cx + 58, 455, 55, 48, CAT)
    fill_ellipse(cx - 8, 452, 52, 40, BELLY)                  # belly
    for i, ox in enumerate((-70, -40, -10, 20, 50)):          # stripes
        fill_ellipse(cx + ox, 340 + (i % 2) * 10, 9, 26, CAT_D)
    fill_rect(cx - 26, 450, cx - 12, 508, CAT)                # forelegs
    fill_rect(cx + 12, 450, cx + 26, 508, CAT)
    fill_ellipse(cx - 19, 508, 17, 10, BELLY)                 # paws
    fill_ellipse(cx + 19, 508, 17, 10, BELLY)
    fill_ellipse(cx, 300, 78, 66, CAT)                        # head
    draw_polygon([(cx - 72, 262), (cx - 38, 236), (cx - 46, 272)], CAT_D)
    draw_polygon([(cx + 38, 236), (cx + 72, 262), (cx + 46, 272)], CAT_D)
    fill_ellipse(cx, 326, 34, 24, BELLY)                      # muzzle
    fill_ellipse(cx - 30, 292, 22, 25, EYE_W)                 # eyes
    fill_ellipse(cx + 30, 292, 22, 25, EYE_W)
    fill_ellipse(cx - 30, 296, 5, 9, INK)                     # pupils
    fill_ellipse(cx + 30, 296, 5, 9, INK)
    draw_polygon([(cx - 7, 318), (cx + 7, 318), (cx, 326)], (200, 90, 90))
    draw_line(cx, 326, cx, 332, INK, width=2)                 # mouth
    draw_line(cx - 14, 336, cx, 332, INK, width=2)
    draw_line(cx, 332, cx + 14, 336, INK, width=2)
    for wy, dy in ((318, -2), (324, 0), (330, 2)):            # whiskers
        draw_line(cx - 40, wy, cx - 92, wy + dy - 6, INK, width=2)
        draw_line(cx + 40, wy, cx + 92, wy + dy - 6, INK, width=2)
    fill_ellipse(cx - 52, 322, 12, 7, BLUSH)                  # blush
    fill_ellipse(cx + 52, 322, 12, 7, BLUSH)

    # --- the cat's line ---
    draw_text_centered("Caught? Define caught. I was stress-testing", 40, INK)
    draw_text_centered("the vase from its flight envelope.", 84, INK)
    draw_text_centered("The results are on the carpet.", 128, INK)

    save_png(OUT / "entry.png")
    (OUT / "entry.txt").write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
