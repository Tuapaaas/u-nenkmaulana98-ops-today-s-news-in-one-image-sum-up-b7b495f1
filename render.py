#!/usr/bin/env python3
"""Render the front page for Sunday 6 December 2026 as a 1024x1024 PNG.

Draws everything in code with Pillow: masthead, one lead story and five
smaller stories, each with its real news source and the date
6 December 2026. No network is used; the stories are embedded below.
Scenes are drawn on their own small canvases and pasted in, so nothing
can spill outside its card.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 26
GUT = 14

PAPER = (248, 243, 230)
INK = (26, 26, 26)
SOFT_INK = (64, 60, 52)
RED = (163, 22, 33)
CARD_BG = (255, 253, 246)
RULE = (26, 26, 26)
TEAL = (14, 92, 92)
GOLD = (176, 124, 24)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, fnt, fill, leading):
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def fit_lines(lines, max_lines):
    """Cap lines to max_lines, adding an ellipsis to the last one."""
    if len(lines) <= max_lines:
        return lines
    out = lines[:max_lines]
    out[-1] = out[-1].rstrip(".") + " ..."
    return out


# ---------------------------------------------------------------- scenes
# Each scene draws on a fresh canvas of exactly (w, h) and returns it.
def _canvas(w, h, bg):
    img = Image.new("RGB", (w, h), bg)
    return img, ImageDraw.Draw(img)


def scene_gaza(w, h):
    img, d = _canvas(w, h, (200, 120, 70))
    for i in range(h):
        t = i / max(h - 1, 1)
        d.line([(0, i), (w, i)],
               fill=(int(216 - 70 * t), int(142 - 42 * t), int(72 + 34 * t)))
    sun = int(h * 0.16)
    d.ellipse([w - int(w * 0.16) - sun, int(h * 0.08),
               w - int(w * 0.16) + sun, int(h * 0.08) + 2 * sun],
              fill=(250, 214, 130))
    # smoke plume
    for fx, fy, fr in [(0.58, 0.16, 0.055), (0.61, 0.08, 0.07), (0.65, 0.03, 0.045)]:
        r = int(h * fr)
        d.ellipse([int(w * fx) - r, int(h * fy) - r, int(w * fx) + r,
                   int(h * fy) + r], fill=(118, 110, 102))
    # skyline
    specs = [(0.00, 0.16, 0.34), (0.17, 0.13, 0.48), (0.31, 0.18, 0.32),
             (0.50, 0.14, 0.54), (0.65, 0.17, 0.36), (0.83, 0.15, 0.46)]
    for fx, fw, fh in specs:
        bx, bw, bh = int(w * fx), int(w * fw), int(h * fh)
        d.rectangle([bx, h - bh, bx + bw, h], fill=(44, 34, 30))
        for wy in range(h - bh + 10, h - 8, max(12, h // 14)):
            for wx in range(bx + 5, bx + bw - 4, 12):
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=(250, 214, 130))
    d.rectangle([0, h - 18, w, h], fill=(20, 16, 14))
    d.text((8, h - 17), "GAZA CITY, OVERNIGHT", font=font(SANS_B, 11),
           fill=(255, 255, 255))
    return img


def scene_mine(w, h):
    img, d = _canvas(w, h, (232, 205, 150))
    sun = int(h * 0.16)
    d.ellipse([w - int(w * 0.10) - sun, int(h * 0.10),
               w - int(w * 0.10) + sun, int(h * 0.10) + 2 * sun],
              fill=(250, 220, 130))
    for fx, fw, fh in [(0.00, 0.34, 0.42), (0.30, 0.36, 0.58), (0.62, 0.38, 0.46)]:
        d.polygon([(int(w * fx), h), (int(w * (fx + fw / 2)), h - int(h * fh)),
                   (int(w * (fx + fw)), h)], fill=(176, 128, 84))
    # terraced open pit
    cx = int(w * 0.42)
    top = h
    for i, rw in enumerate([0.20, 0.155, 0.11, 0.065]):
        rwpx = int(w * rw)
        d.polygon([(cx - rwpx, top), (cx + rwpx, top),
                   (cx + rwpx - 8, top - int(h * 0.13)),
                   (cx - rwpx + 8, top - int(h * 0.13))],
                  fill=(150 - i * 14, 96 - i * 9, 58))
        top -= int(h * 0.13)
    # haul truck
    tx, ty = int(w * 0.70), int(h * 0.82)
    d.rectangle([tx, ty, tx + int(w * 0.16), ty + int(h * 0.16)],
                fill=(58, 58, 58))
    d.rectangle([tx + int(w * 0.11), ty - int(h * 0.16),
                 tx + int(w * 0.16), ty], fill=(58, 58, 58))
    for wx in (tx + int(w * 0.02), tx + int(w * 0.11)):
        d.ellipse([wx, ty + int(h * 0.13), wx + 8, ty + int(h * 0.13) + 8],
                  fill=(20, 20, 20))
    return img


def scene_hormuz(w, h):
    img, d = _canvas(w, h, (250, 190, 110))
    for i in range(int(h * 0.55)):
        t = i / max(int(h * 0.55) - 1, 1)
        d.line([(0, i), (w, i)],
               fill=(int(250 - 50 * t), int(190 - 50 * t), int(110 - 16 * t)))
    sea = int(h * 0.55)
    d.rectangle([0, sea, w, h], fill=(24, 68, 110))
    for wy in range(sea + 8, h - 4, 12):
        d.line([(6, wy), (w - 6, wy)], fill=(70, 130, 170), width=2)
    # tanker 1 (left, burning)
    d.rectangle([int(w * 0.05), sea - int(h * 0.20), int(w * 0.44), sea + 4],
                fill=(30, 30, 34))
    d.rectangle([int(w * 0.34), sea - int(h * 0.38), int(w * 0.43),
                 sea - int(h * 0.20)], fill=(30, 30, 34))
    # tanker 2 (right)
    d.rectangle([int(w * 0.58), sea - int(h * 0.16), int(w * 0.95), sea + 6],
                fill=(52, 52, 56))
    d.rectangle([int(w * 0.63), sea - int(h * 0.30), int(w * 0.70),
                 sea - int(h * 0.16)], fill=(52, 52, 56))
    # flames over tanker 1
    for fx, fy, fr in [(0.16, 0.28, 0.09), (0.24, 0.18, 0.11), (0.33, 0.28, 0.08)]:
        px, py, pr = int(w * fx), int(h * fy), int(h * fr)
        d.polygon([(px - pr, py + pr), (px, py - pr - 6), (px + pr, py + pr)],
                  fill=(232, 110, 20))
        d.ellipse([px - 7, py - 5, px + 7, py + 9], fill=(250, 200, 60))
    # smoke
    for fx, fy, fr in [(0.24, 0.12, 0.05), (0.28, 0.05, 0.04)]:
        r = int(h * fr)
        d.ellipse([int(w * fx) - r, int(h * fy) - r, int(w * fx) + r,
                   int(h * fy) + r], fill=(90, 86, 80))
    return img


def scene_tiger(w, h):
    img, d = _canvas(w, h, (46, 110, 58))
    for fx, fy, fr in [(0.10, 0.22, 0.10), (0.32, 0.42, 0.12), (0.60, 0.16, 0.09),
                       (0.88, 0.38, 0.11), (0.22, 0.78, 0.09), (0.92, 0.80, 0.08)]:
        r = int(w * fr)
        d.ellipse([int(w * fx) - r, int(h * fy) - r // 2, int(w * fx) + r,
                   int(h * fy) + r // 2], fill=(28, 82, 40))
    # tiger body
    bx, by = int(w * 0.42), int(h * 0.64)
    rx, ry = int(w * 0.24), int(h * 0.34)
    d.ellipse([bx - rx, by - ry, bx + rx, by + ry], fill=(232, 122, 26))
    # head
    hx, hy = int(w * 0.74), int(h * 0.52)
    hr = int(h * 0.30)
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=(232, 122, 26))
    d.polygon([(hx - hr + 2, hy - hr + 2), (hx - hr + 6, hy - hr - 8),
               (hx - hr + 14, hy - hr + 2)], fill=(232, 122, 26))
    d.polygon([(hx + hr - 14, hy - hr + 2), (hx + hr - 6, hy - hr - 8),
               (hx + hr - 2, hy - hr + 2)], fill=(232, 122, 26))
    # stripes on body
    for sx in range(bx - rx + 12, bx + rx - 6, 18):
        d.line([(sx, by - ry + 4), (sx + 5, by + ry - 4)], fill=(26, 20, 16),
               width=4)
    # eye, nose, mouth
    d.ellipse([hx + 4, hy - 6, hx + 10, hy], fill=(26, 20, 16))
    d.line([(hx + hr - 6, hy + 4), (hx + hr - 6, hy + hr - 6)],
           fill=(26, 20, 16), width=3)
    # tail
    d.arc([bx - rx - 26, by - ry - 6, bx - rx + 22, by + ry + 10], 180, 320,
          fill=(232, 122, 26), width=9)
    d.rectangle([0, h - int(h * 0.10), w, h], fill=(34, 84, 44))
    return img


def scene_stadium(w, h):
    img, d = _canvas(w, h, (18, 40, 66))
    for row in range(3):
        for cx in range(8, w - 8, 15):
            col = [(220, 60, 60), (240, 220, 90), (90, 160, 230),
                   (240, 240, 240)][(cx // 15 + row) % 4]
            d.ellipse([cx, 8 + row * 11, cx + 6, 14 + row * 11], fill=col)
    for fx in (int(w * 0.10), int(w * 0.90)):
        d.line([(fx, int(h * 0.42)), (fx, 6)], fill=(200, 200, 200), width=3)
        d.ellipse([fx - 11, 2, fx + 11, 14], fill=(255, 244, 190))
    py = int(h * 0.52)
    d.rectangle([0, py, w, h], fill=(44, 140, 62))
    for sx in range(0, w, 40):
        d.rectangle([sx, py, sx + 20, h], fill=(52, 152, 70))
    d.line([(0, py + int(h * 0.22)), (w, py + int(h * 0.22))],
           fill=(255, 255, 255), width=2)
    d.ellipse([w // 2 - 30, py + 4, w // 2 + 30, py + int(h * 0.40)],
              outline=(255, 255, 255), width=2)
    bx, by = w // 2, py + int(h * 0.30)
    d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=(255, 255, 255))
    d.polygon([(bx, by - 6), (bx + 6, by - 2), (bx + 4, by + 6),
               (bx - 4, by + 6), (bx - 6, by - 2)], fill=(26, 26, 26))
    return img


def scene_ballot(w, h):
    img, d = _canvas(w, h, (238, 226, 190))
    sun = int(h * 0.14)
    d.ellipse([w - int(w * 0.12) - sun, int(h * 0.10),
               w - int(w * 0.12) + sun, int(h * 0.10) + 2 * sun],
              fill=(250, 200, 90))
    # flag stripes along the bottom
    for i, col in enumerate([(206, 32, 40), (255, 255, 255), (12, 82, 120),
                             (255, 255, 255), (28, 130, 60)]):
        d.rectangle([0, h - int(h * 0.24) + i * int(h * 0.048), w,
                     h - int(h * 0.24) + (i + 1) * int(h * 0.048)], fill=col)
    # ballot box
    bx = int(w * 0.34)
    bw = int(w * 0.32)
    by = int(h * 0.16)
    bh = int(h * 0.58)
    d.rectangle([bx, by + int(h * 0.10), bx + bw, by + bh],
                fill=(28, 90, 150))
    d.rectangle([bx - 6, by, bx + bw + 6, by + int(h * 0.12)],
                fill=(20, 70, 120))
    d.rectangle([bx + bw // 2 - 14, by + int(h * 0.04),
                 bx + bw // 2 + 14, by + int(h * 0.08)], fill=(10, 10, 10))
    d.text((bx + bw // 2, by + int(h * 0.26)), "VOTE",
           font=font(SANS_B, max(12, int(h * 0.24))), fill=(255, 255, 255),
           anchor="ma")
    return img


# ---------------------------------------------------------------- stories
LEAD = {
    "kicker": "LEAD STORY  ·  MIDDLE EAST",
    "headline": "Israel says it killed Hamas military chief in overnight Gaza strike",
    "body": ("Prime Minister Benjamin Netanyahu and Defence Minister Israel Katz "
             "said on Sunday that Israeli forces killed Nafez Sabih, head of "
             "Hamas's military wing, in an overnight airstrike on Gaza City. "
             "Sabih is the fifth Al-Qassam commander targeted since October "
             "2023; sources close to Hamas confirmed his death to AFP."),
    "source": "Source: Al Jazeera / The Times / AFP  —  6 December 2026",
    "scene": scene_gaza,
}

SMALL = [
    {
        "kicker": "PAKISTAN",
        "headline": "Eight hostages killed in attack on Reko Diq mine",
        "body": ("Gunmen attacked the Reko Diq mine in Balochistan, killing "
                 "eight hostages at a huge copper-and-gold project."),
        "source": "Source: Horizon world news  —  6 December 2026",
        "scene": scene_mine,
        "accent": RED,
    },
    {
        "kicker": "THE GULF",
        "headline": "Five oil tankers ablaze in the Strait of Hormuz",
        "body": ("Iran reported five tankers ablaze in the strait as the "
                 "US–Iran standoff deepened, with oil markets on edge."),
        "source": "Source: Al Jazeera / Apprised  —  6 December 2026",
        "scene": scene_hormuz,
        "accent": TEAL,
    },
    {
        "kicker": "INDIA",
        "headline": "Tiger on the loose: Chennai zoo drone hunt",
        "body": ("Tiger T37 slipped out of Chennai's zoo. Five teams are "
                 "tracking it with drones and CCTV — and goats as bait."),
        "source": "Source: The Guardian  —  6 December 2026",
        "scene": scene_tiger,
        "accent": (28, 110, 58),
    },
    {
        "kicker": "SPORT  ·  LA LIGA",
        "headline": "Barcelona hit four past Celta to stretch their lead",
        "body": ("Raphinha scored twice as Barcelona beat Celta Vigo 4–1 "
                 "on Sunday, widening their lead at the top of La Liga "
                 "and keeping the title race firmly in their hands."),
        "source": "Source: Sportstar  —  6 December 2026",
        "scene": scene_stadium,
        "accent": (120, 30, 120),
    },
    {
        "kicker": "AFRICA  ·  ELECTION",
        "headline": "Gambia votes as Barrow seeks a third term",
        "body": ("Voting closed in Gambia's presidential election, with "
                 "President Adama Barrow seeking a third term in office. "
                 "The poll is a test of the country's democracy after "
                 "years of political change."),
        "source": "Source: iqmia world news summary  —  6 December 2026",
        "scene": scene_ballot,
        "accent": GOLD,
    },
]


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=2)

    # ---- masthead
    d.text((W // 2, 26), "THE WORLD TODAY", font=font(SERIF_B, 64), fill=INK,
           anchor="ma")
    d.line([(MARGIN, 100), (W - MARGIN, 100)], fill=RULE, width=3)
    d.line([(MARGIN, 106), (W - MARGIN, 106)], fill=RULE, width=1)
    date_f = font(SANS_B, 19)
    d.text((MARGIN, 114), "SUNDAY, 6 DECEMBER 2026", font=date_f, fill=RED)
    d.text((W - MARGIN, 114), "SIX STORIES  ·  ONE PAGE", font=date_f,
           fill=SOFT_INK, anchor="ra")
    d.line([(MARGIN, 142), (W - MARGIN, 142)], fill=RULE, width=3)

    # ---- lead story
    lx, ly, lw, lh = MARGIN, 154, W - 2 * MARGIN, 290
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CARD_BG, outline=INK, width=2)
    tx = lx + 18
    tw = 556
    d.text((tx, ly + 14), LEAD["kicker"], font=font(SANS_B, 15), fill=RED)
    head_f = font(SERIF_B, 32)
    hl = fit_lines(wrap(LEAD["headline"], head_f, tw), 3)
    y = draw_lines(d, hl, tx, ly + 40, head_f, INK, 38)
    body_f = font(SANS, 15)
    bl = fit_lines(wrap(LEAD["body"], body_f, tw), 5)
    y = draw_lines(d, bl, tx, y + 8, body_f, SOFT_INK, 20)
    d.text((tx, ly + lh - 28), LEAD["source"], font=font(SANS_I, 14),
           fill=TEAL)
    # lead illustration, right side
    ix, iy, iw, ih = lx + lw - 372, ly + 14, 354, lh - 28
    img.paste(LEAD["scene"](iw, ih), (ix, iy))
    d.rectangle([ix, iy, ix + iw, iy + ih], outline=INK, width=1)

    # ---- small stories: row A (3 cards), row B (2 cards)
    d.line([(MARGIN, 458), (W - MARGIN, 458)], fill=RULE, width=2)

    def card(cx, cy, cw, ch, s):
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD_BG, outline=INK,
                    width=2)
        pad = 12
        iw, ih = cw - 2 * pad, 62
        img.paste(s["scene"](iw, ih), (cx + pad, cy + pad))
        d.rectangle([cx + pad, cy + pad, cx + pad + iw, cy + pad + ih],
                    outline=INK, width=1)
        kx = cx + pad
        y = cy + pad + ih + 8
        d.text((kx, y), s["kicker"], font=font(SANS_B, 12), fill=s["accent"])
        y += 20
        big = cw >= 400
        hf = font(SERIF_B, 22 if big else 19)
        hl = fit_lines(wrap(s["headline"], hf, cw - 2 * pad), 2)
        y = draw_lines(d, hl, kx, y, hf, INK, 27 if big else 24)
        bf = font(SANS, 14 if big else 13)
        max_body = (cy + ch - 26 - (y + 6)) // (19 if big else 17)
        bl = fit_lines(wrap(s["body"], bf, cw - 2 * pad), max(1, max_body))
        y = draw_lines(d, bl, kx, y + 6, bf, SOFT_INK, 19 if big else 17)
        d.text((kx, y + 6), s["source"], font=font(SANS_I, 12), fill=TEAL)

    row_a_y, row_a_h = 472, 244
    row_b_y, row_b_h = 730, 254
    cw_a = (W - 2 * MARGIN - 2 * GUT) // 3
    for i, s in enumerate(SMALL[:3]):
        card(MARGIN + i * (cw_a + GUT), row_a_y, cw_a, row_a_h, s)
    cw_b = (W - 2 * MARGIN - GUT) // 2
    for i, s in enumerate(SMALL[3:]):
        card(MARGIN + i * (cw_b + GUT), row_b_y, cw_b, row_b_h, s)

    # ---- footer
    d.line([(MARGIN, 994), (W - MARGIN, 994)], fill=RULE, width=1)
    d.text((W // 2, 1002),
           "All six stories reported on Sunday 6 December 2026  ·  "
           "Sources named on every card",
           font=font(SANS, 12), fill=SOFT_INK, anchor="ma")
    return img


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    page = render()
    page.save(out, "PNG", optimize=True)
    print("wrote", out, page.size, os.path.getsize(out), "bytes")
