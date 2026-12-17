#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
COPPER = (224, 138, 90); PEACH = (255, 179, 138); DARK = (23, 13, 8)


def font(size, bold=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()


def gear(d, cx, cy, r, angle):
    # soft gear: rounded teeth around a ring
    for i in range(10):
        a = angle + i * math.tau / 10
        x, y = cx + (r + 18) * math.cos(a), cy + (r + 18) * math.sin(a)
        d.ellipse([x - 30, y - 30, x + 30, y + 30], fill=(184, 115, 51))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(58, 36, 24),
              outline=PEACH, width=5)
    d.ellipse([cx - r + 34, cy - r + 34, cx + r - 34, cy + r - 34],
              outline=COPPER, width=3)


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), DARK)
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(23 + int(14 * y / H), 13 + int(6 * y / H), 8))
    d.ellipse([-200, -240, 430, 330], fill=COPPER + (52,))
    d.ellipse([830, 430, 1380, 920], fill=(150, 70, 90, 42))
    d.rounded_rectangle([48, 36, 640, 92], 28, fill=(255, 233, 220, 20),
                        outline=PEACH + (70,))
    d.text((72, 50), "ARA 1170 · Accessibility Companion", font=font(25, True),
           fill=(255, 233, 220))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28,
                            fill=COPPER if i == 0 else (255, 233, 220, 22))
        d.text((x + 15, 52), lab, font=font(20, True),
               fill=(42, 20, 8) if i == 0 else (240, 196, 168))
    # gear hero card
    d.rounded_rectangle([48, 130, 560, 690], 32, fill=(255, 233, 220, 16),
                        outline=PEACH + (60,), width=2)
    d.text((80, 156), "THE DAY'S GEAR", font=font(22, True), fill=PEACH)
    gear(d, 304, 400, 150, t * 1.6)
    score = 59.6 * min(1.0, 0.25 + t)
    txt = f"{score:.1f}"
    d.text((304 - d.textlength(txt, font=font(74, True)) / 2, 356), txt,
           font=font(74, True), fill=PEACH)
    d.text((252, 446), "SCORE / 100", font=font(20, True), fill=(232, 189, 162))
    # category bars + checklist rows
    cats = [("MOBILITY", 83.3), ("TRANSFERS", 42.9), ("REACH", 75.0),
            ("BREAKS", 50.0), ("EQUIPMENT", 50.0)]
    d.rounded_rectangle([592, 130, 1152, 430], 32, fill=(255, 233, 220, 16),
                        outline=PEACH + (60,), width=2)
    for i, (lab, v) in enumerate(cats):
        y = 162 + i * 52
        d.text((624, y), lab, font=font(19, True), fill=(255, 233, 220))
        d.rounded_rectangle([800, y, 1080, y + 22], 11, fill=(58, 36, 24))
        d.rounded_rectangle([800, y, 800 + 280 * v / 100, y + 22], 11, fill=COPPER)
        d.text((1090, y), f"{v:.0f}", font=font(19, True), fill=PEACH)
    rows = [("Clear main route", "OK", (127, 176, 105)),
            ("Grab bars checked", "MISSING", (217, 108, 79)),
            ("Mobility aid inspected", "ATTENTION", (232, 180, 74))]
    for i, (lab, st, col) in enumerate(rows):
        y = 462 + i * 76
        d.rounded_rectangle([592, y, 1152, y + 62], 20,
                            fill=(255, 233, 220, 16), outline=PEACH + (45,))
        d.text((624, y + 17), lab, font=font(22, True), fill=(255, 233, 220))
        d.rounded_rectangle([958, y + 13, 1124, y + 49], 18, fill=col)
        d.text((958 + (166 - d.textlength(st, font=font(17, True))) / 2, y + 20),
               st, font=font(17, True), fill=(30, 16, 8))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
