#!/usr/bin/env python3
"""Draw the front page of 'The World in One Day' for Friday 27 November 2026.

A single 1024x1024 PNG newspaper front page summarising the day's world news.
Deterministic: no network, no randomness, no timestamps. Run with:
    python3 render_front_page.py
which writes entry.png next to this script.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (185, 28, 28)
GREY = (90, 88, 80)
GOLD = (202, 138, 4)
BLUE = (29, 78, 216)
TEAL = (13, 116, 128)
BROWN = (101, 67, 33)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, fill=INK, leading=4):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def headline(draw, xy, text, fnt, max_w, fill=INK, leading=2):
    return para(draw, xy, text, fnt, max_w, fill=fill, leading=leading)


def jet(draw, x, y, s):
    """Fighter jet silhouette pictogram, nose to the right."""
    body = [(x, y + 16 * s), (x + 52 * s, y + 4 * s), (x + 92 * s, y + 10 * s),
            (x + 104 * s, y + 16 * s), (x + 92 * s, y + 22 * s),
            (x + 52 * s, y + 26 * s), (x + 8 * s, y + 26 * s)]
    draw.polygon(body, fill=INK)
    draw.polygon([(x + 34 * s, y + 8 * s), (x + 52 * s, y - 14 * s),
                  (x + 62 * s, y + 8 * s)], fill=INK)
    draw.polygon([(x + 30 * s, y + 22 * s), (x + 48 * s, y + 40 * s),
                  (x + 58 * s, y + 22 * s)], fill=INK)
    draw.polygon([(x + 2 * s, y + 6 * s), (x + 12 * s, y + 16 * s),
                  (x + 2 * s, y + 26 * s)], fill=RED)
    draw.ellipse([x + 66 * s, y + 9 * s, x + 82 * s, y + 15 * s], fill=BLUE)


def ship(draw, x, y, w, h):
    """Cargo ship on waves pictogram."""
    draw.rectangle([x, y + h * 0.3, x + w, y + h * 0.62], fill=BROWN)
    draw.polygon([(x + w, y + h * 0.3), (x + w, y + h * 0.62),
                  (x + w * 0.84, y + h * 0.92), (x + w * 0.72, y + h * 0.62)], fill=BROWN)
    for i, col in enumerate((RED, BLUE, TEAL)):
        bx = x + w * (0.1 + 0.2 * i)
        draw.rectangle([bx, y + h * 0.05, bx + w * 0.17, y + h * 0.3], fill=col)
    draw.rectangle([x + w * 0.78, y - h * 0.08, x + w * 0.85, y + h * 0.3], fill=INK)
    for wy in (y + h * 1.0, y + h * 1.14):
        draw.arc([x, wy - 6, x + w, wy + 6], 0, 180, fill=BLUE, width=3)


def bubbles(draw, x, y, s):
    """Two speech bubbles pictogram (diplomatic words)."""
    draw.rounded_rectangle([x, y, x + 52 * s, y + 34 * s], radius=8 * s,
                           outline=INK, width=3)
    draw.polygon([(x + 12 * s, y + 34 * s), (x + 12 * s, y + 46 * s),
                  (x + 26 * s, y + 34 * s)], fill=INK)
    draw.rounded_rectangle([x + 34 * s, y + 22 * s, x + 78 * s, y + 50 * s],
                           radius=8 * s, outline=RED, width=3)
    draw.polygon([(x + 62 * s, y + 50 * s), (x + 62 * s, y + 60 * s),
                  (x + 50 * s, y + 50 * s)], fill=RED)
    for bx in (12, 24, 36):
        draw.ellipse([x + bx * s, y + 14 * s, x + (bx + 5) * s, y + 19 * s], fill=INK)
    for bx in (46, 56, 66):
        draw.ellipse([x + bx * s, y + 33 * s, x + (bx + 5) * s, y + 38 * s], fill=RED)


def storm(draw, x, y, s):
    """Storm cloud with rain and lightning pictogram."""
    draw.ellipse([x, y + 8 * s, x + 44 * s, y + 30 * s], fill=GREY)
    draw.ellipse([x + 22 * s, y, x + 66 * s, y + 30 * s], fill=GREY)
    draw.rectangle([x + 6 * s, y + 20 * s, x + 60 * s, y + 31 * s], fill=GREY)
    for rx in (10, 26, 44):
        draw.line([x + rx * s, y + 38 * s, x + (rx - 4) * s, y + 48 * s],
                  fill=BLUE, width=3)
    draw.polygon([(x + 36 * s, y + 34 * s), (x + 28 * s, y + 52 * s),
                  (x + 36 * s, y + 52 * s), (x + 31 * s, y + 66 * s),
                  (x + 46 * s, y + 46 * s), (x + 38 * s, y + 46 * s)], fill=GOLD)


def cart(draw, x, y, s):
    """Shopping cart pictogram."""
    draw.line([x, y + 6 * s, x + 8 * s, y + 6 * s], fill=INK, width=3)
    draw.polygon([(x + 8 * s, y + 6 * s), (x + 62 * s, y + 6 * s),
                  (x + 56 * s, y + 34 * s), (x + 14 * s, y + 34 * s)], outline=INK, width=3)
    for vx in (22, 34, 46):
        draw.line([x + vx * s, y + 9 * s, x + (vx - 2) * s, y + 31 * s], fill=INK, width=2)
    draw.line([x + 11 * s, y + 20 * s, x + 59 * s, y + 20 * s], fill=INK, width=2)
    for wx in (20, 50):
        draw.ellipse([x + wx * s, y + 40 * s, x + (wx + 8) * s, y + 48 * s], fill=RED)
    draw.rectangle([x + 20 * s, y - 8 * s, x + 34 * s, y + 6 * s], fill=TEAL)
    draw.rectangle([x + 38 * s, y - 4 * s, x + 50 * s, y + 6 * s], fill=GOLD)


def chart(draw, x, y, w, h, falling=False):
    """Bar-chart pictogram, rising by default, falling on request."""
    bars = [0.35, 0.55, 0.45, 0.75, 1.0]
    if falling:
        bars = bars[::-1]
    bw = w / (len(bars) * 1.6)
    for i, f in enumerate(bars):
        bx = x + i * (w / len(bars))
        bh = h * f
        draw.rectangle([bx, y + h - bh, bx + bw, y + h],
                       fill=RED if i == len(bars) - 1 else GOLD)
    draw.line([x, y + h, x + w, y + h], fill=INK, width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Double outer frame.
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
    d.rectangle([20, 20, W - 21, H - 21], outline=INK, width=1)

    # ---- Masthead ----
    mast = font(SERIF_B, 62)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 34), title, font=mast, fill=INK)
    d.rectangle([48, 118, W - 48, 122], fill=RED)
    sub = font(SANS_B, 21)
    line = "FRIDAY, 27 NOVEMBER 2026  •  ONE IMAGE, THE WHOLE DAY"
    lw = d.textlength(line, font=sub)
    d.text(((W - lw) / 2, 132), line, font=sub, fill=RED)

    # ---- Lead story: Gulf of Oman blockade ----
    d.line([48, 168, W - 48, 168], fill=INK, width=2)
    jet(d, 62, 218, 1.1)
    ship(d, 58, 330, 150, 74)
    d.text((300, 182), "GULF OF OMAN", font=font(SANS_B, 20), fill=RED)
    y = headline(d, (300, 212), "US JET DISABLES CARGO SHIP RUNNING IRAN BLOCKADE",
                 font(SERIF_B, 40), W - 48 - 300, leading=4)
    d.rectangle([300, y + 2, 300 + 120, y + 7], fill=RED)
    y = para(d, (300, y + 8),
             "A US fighter jet disables the Palau-flagged Pacific Archer as "
             "it tries to break the naval blockade of an Iranian port, "
             "CENTCOM says.",
             font(SANS, 22), W - 48 - 300, leading=5)
    d.line([48, 462, W - 48, 462], fill=INK, width=2)

    # ---- 2x2 story grid ----
    cells = [
        ("UKRAINE — DIPLOMACY", "ZELENSKY BAFFLED BY 'FRIEND' LABEL",
         "Kyiv's president calls Trump's 'friend' label for Putin 'strange'; "
         "Trump replies he wants a deal, not hostility.", bubbles, INK),
        ("UNITED STATES", "STORM DARKENS THANKSGIVING",
         "Heavy rain and flooding batter the East Coast; up to a million "
         "customers lose power and some 400 flights are cancelled.", storm, BLUE),
        ("BLACK FRIDAY", "GROCERIES JOIN THE SHOPPING SPREE",
         "Shoppers add everyday essentials to their carts as AI tools and "
         "high prices reshape the biggest shopping day.", cart, TEAL),
        ("FRANCE — EU", "FRANCE SLIPS INTO RECESSION",
         "Third-quarter GDP is revised down 0.2%, and EU leaders end their "
         "2028–2034 budget summit with no deal.", chart, RED),
    ]
    gx0, gy0, cw, ch, gap = 48, 482, 452, 148, 24
    for i, (kicker, head, body, pic, colour) in enumerate(cells):
        cx = gx0 + (i % 2) * (cw + gap)
        cy = gy0 + (i // 2) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], outline=GREY, width=1)
        px, py = cx + 12, cy + 16
        if pic is bubbles:
            pic(d, px, py + 6, 0.78)
        elif pic is storm:
            pic(d, px + 2, py + 2, 0.95)
        elif pic is cart:
            pic(d, px + 2, py + 10, 0.95)
        else:
            pic(d, px + 2, py + 10, 56, 42, falling=True)
        tx = cx + 92
        d.text((tx, cy + 12), kicker, font=font(SANS_B, 15), fill=colour)
        y2 = headline(d, (tx, cy + 34), head, font(SERIF_B, 21), cw - 92 - 12, leading=2)
        para(d, (tx, y2 + 4), body, font(SANS, 16), cw - 92 - 12, leading=3)

    # ---- Markets strip ----
    d.line([48, 812, W - 48, 812], fill=INK, width=2)
    chart(d, 60, 836, 64, 46)
    d.text((150, 828), "WALL STREET'S BEST WEEK IN OVER A YEAR", font=font(SERIF_B, 26), fill=INK)
    para(d, (150, 864), "The S&P 500 jumps 1.6% on Friday to cap a roaring "
         "week for US stocks.", font(SANS, 18), W - 48 - 150, leading=3)

    # ---- Footer ticker ----
    d.rectangle([48, 916, W - 48, 986], fill=INK)
    ticker = ("KUWAIT DRONE ATTACK KILLS TWO ITALIAN TECHNICIANS  •  SAP CONFIRMS "
              "SECURITY INCIDENT  •  SPAIN HEADS TO SUNDAY VOTE  •  NZ COALITION "
              "ONE SEAT SHORT")
    tf = font(SANS_B, 19)
    lines = wrap(d, ticker, tf, W - 48 - 48 - 24)
    ty = 928
    for ln in lines:
        lw2 = d.textlength(ln, font=tf)
        d.text(((W - lw2) / 2, ty), ln, font=tf, fill=PAPER)
        ty += 26

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
