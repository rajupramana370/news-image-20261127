#!/usr/bin/env python3
"""Front page of 'The World in One Day' — Friday 27 November 2026.

Renders one 1024x1024 PNG that sums up the day's world news as a newspaper
front page. Fully deterministic: no network, no randomness, no clock.
    python3 render_front_page.py     # writes entry.png beside this file
"""
import os
from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
C = {
    "paper": (247, 243, 232), "ink": (17, 17, 17), "red": (185, 28, 28),
    "grey": (90, 88, 80), "gold": (202, 138, 4), "blue": (29, 78, 216),
    "teal": (13, 116, 128), "brown": (101, 67, 33),
}
FONTS = {
    "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "serif_b": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "sans_b": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
}


def F(kind, size):
    return ImageFont.truetype(FONTS[kind], size)


def fit_lines(d, text, fnt, max_w):
    """Split text into lines that each fit max_w pixels."""
    done, pending = [], ""
    for word in text.split():
        trial = (pending + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            pending = trial
        else:
            done.append(pending)
            pending = word
    if pending:
        done.append(pending)
    return done


def block(d, x, y, text, fnt, max_w, fill, leading):
    """Draw a wrapped paragraph; return the y just below it."""
    for ln in fit_lines(d, text, fnt, max_w):
        d.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def centred(d, y, text, fnt, fill):
    d.text(((PAGE - d.textlength(text, font=fnt)) / 2, y), text, font=fnt, fill=fill)


def scaled(x, y, s, pts):
    return [(x + px * s, y + py * s) for px, py in pts]


# ---------------- pictograms ----------------

def pic_jet(d, x, y, s):
    d.polygon(scaled(x, y, s, [(0, 16), (52, 4), (92, 10), (104, 16),
                               (92, 22), (52, 26), (8, 26)]), fill=C["ink"])
    d.polygon(scaled(x, y, s, [(34, 8), (52, -14), (62, 8)]), fill=C["ink"])
    d.polygon(scaled(x, y, s, [(30, 22), (48, 40), (58, 22)]), fill=C["ink"])
    d.polygon(scaled(x, y, s, [(2, 6), (12, 16), (2, 26)]), fill=C["red"])
    d.ellipse([x + 66 * s, y + 9 * s, x + 82 * s, y + 15 * s], fill=C["blue"])


def pic_ship(d, x, y, w, h):
    hull = [(0, 0.30), (1, 0.30), (1, 0.62), (0.84, 0.92), (0.72, 0.62), (0, 0.62)]
    d.polygon([(x + fx * w, y + fy * h) for fx, fy in hull], fill=C["brown"])
    for i, col in enumerate((C["red"], C["blue"], C["teal"])):
        bx = x + w * (0.1 + 0.2 * i)
        d.rectangle([bx, y + h * 0.05, bx + w * 0.17, y + h * 0.3], fill=col)
    d.rectangle([x + w * 0.78, y - h * 0.08, x + w * 0.85, y + h * 0.3], fill=C["ink"])
    for f in (1.0, 1.14):
        d.arc([x, y + h * f - 6, x + w, y + h * f + 6], 0, 180, fill=C["blue"], width=3)


def pic_bubbles(d, x, y, s):
    d.rounded_rectangle([x, y, x + 52 * s, y + 34 * s], radius=8 * s,
                        outline=C["ink"], width=3)
    d.polygon(scaled(x, y, s, [(12, 34), (12, 46), (26, 34)]), fill=C["ink"])
    d.rounded_rectangle([x + 34 * s, y + 22 * s, x + 78 * s, y + 50 * s],
                        radius=8 * s, outline=C["red"], width=3)
    d.polygon(scaled(x, y, s, [(62, 50), (62, 60), (50, 50)]), fill=C["red"])
    for bx in (12, 24, 36):
        d.ellipse([x + bx * s, y + 14 * s, x + (bx + 5) * s, y + 19 * s], fill=C["ink"])
    for bx in (46, 56, 66):
        d.ellipse([x + bx * s, y + 33 * s, x + (bx + 5) * s, y + 38 * s], fill=C["red"])


def pic_storm(d, x, y, s):
    d.ellipse([x, y + 8 * s, x + 44 * s, y + 30 * s], fill=C["grey"])
    d.ellipse([x + 22 * s, y, x + 66 * s, y + 30 * s], fill=C["grey"])
    d.rectangle([x + 6 * s, y + 20 * s, x + 60 * s, y + 31 * s], fill=C["grey"])
    for rx in (10, 26, 44):
        d.line([x + rx * s, y + 38 * s, x + (rx - 4) * s, y + 48 * s],
               fill=C["blue"], width=3)
    d.polygon(scaled(x, y, s, [(36, 34), (28, 52), (36, 52), (31, 66),
                               (46, 46), (38, 46)]), fill=C["gold"])


def pic_cart(d, x, y, s):
    d.line([x, y + 6 * s, x + 8 * s, y + 6 * s], fill=C["ink"], width=3)
    d.polygon(scaled(x, y, s, [(8, 6), (62, 6), (56, 34), (14, 34)]),
              outline=C["ink"], width=3)
    for vx in (22, 34, 46):
        d.line([x + vx * s, y + 9 * s, x + (vx - 2) * s, y + 31 * s],
               fill=C["ink"], width=2)
    d.line([x + 11 * s, y + 20 * s, x + 59 * s, y + 20 * s], fill=C["ink"], width=2)
    for wx in (20, 50):
        d.ellipse([x + wx * s, y + 40 * s, x + (wx + 8) * s, y + 48 * s], fill=C["red"])
    d.rectangle([x + 20 * s, y - 8 * s, x + 34 * s, y + 6 * s], fill=C["teal"])
    d.rectangle([x + 38 * s, y - 4 * s, x + 50 * s, y + 6 * s], fill=C["gold"])


def pic_chart(d, x, y, w, h, falling=False):
    fracs = [0.35, 0.55, 0.45, 0.75, 1.0]
    if falling:
        fracs.reverse()
    bw = w / (len(fracs) * 1.6)
    for i, f in enumerate(fracs):
        bx = x + i * (w / len(fracs))
        col = C["red"] if i == len(fracs) - 1 else C["gold"]
        d.rectangle([bx, y + h - h * f, bx + bw, y + h], fill=col)
    d.line([x, y + h, x + w, y + h], fill=C["ink"], width=3)


# ---------------- page sections ----------------

def masthead(d):
    d.rectangle([10, 10, PAGE - 11, PAGE - 11], outline=C["ink"], width=3)
    d.rectangle([20, 20, PAGE - 21, PAGE - 21], outline=C["ink"], width=1)
    centred(d, 34, "THE WORLD IN ONE DAY", F("serif_b", 62), C["ink"])
    d.rectangle([48, 118, PAGE - 48, 122], fill=C["red"])
    centred(d, 132, "FRIDAY, 27 NOVEMBER 2026  •  ONE IMAGE, THE WHOLE DAY",
            F("sans_b", 21), C["red"])


def lead(d):
    d.line([48, 168, PAGE - 48, 168], fill=C["ink"], width=2)
    pic_jet(d, 62, 218, 1.1)
    pic_ship(d, 58, 330, 150, 74)
    d.text((300, 182), "GULF OF OMAN", font=F("sans_b", 20), fill=C["red"])
    y = block(d, 300, 212, "US JET DISABLES CARGO SHIP RUNNING IRAN BLOCKADE",
              F("serif_b", 40), PAGE - 48 - 300, C["ink"], 4)
    d.rectangle([300, y + 2, 420, y + 7], fill=C["red"])
    block(d, 300, y + 8,
          "A US fighter jet disables the Palau-flagged Pacific Archer as it "
          "tries to break the naval blockade of an Iranian port, CENTCOM says.",
          F("sans", 22), PAGE - 48 - 300, C["ink"], 5)
    d.line([48, 462, PAGE - 48, 462], fill=C["ink"], width=2)


STORIES = [
    ("UKRAINE — DIPLOMACY", "ZELENSKY BAFFLED BY 'FRIEND' LABEL",
     "Kyiv's president calls Trump's 'friend' label for Putin 'strange'; "
     "Trump replies he wants a deal, not hostility.", "bubbles", "ink"),
    ("UNITED STATES", "STORM DARKENS THANKSGIVING",
     "Heavy rain and flooding batter the East Coast; up to a million "
     "customers lose power and some 400 flights are cancelled.", "storm", "blue"),
    ("BLACK FRIDAY", "GROCERIES JOIN THE SHOPPING SPREE",
     "Shoppers add everyday essentials to their carts as AI tools and "
     "high prices reshape the biggest shopping day.", "cart", "teal"),
    ("FRANCE — EU", "FRANCE SLIPS INTO RECESSION",
     "Third-quarter GDP is revised down 0.2%, and EU leaders end their "
     "2028–2034 budget summit with no deal.", "chart_down", "red"),
]


def grid(d):
    gx0, gy0, cw, ch, gap = 48, 482, 452, 148, 24
    for i, (kicker, head, body, icon, colour) in enumerate(STORIES):
        cx = gx0 + (i % 2) * (cw + gap)
        cy = gy0 + (i // 2) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], outline=C["grey"], width=1)
        px, py = cx + 12, cy + 16
        if icon == "bubbles":
            pic_bubbles(d, px, py + 6, 0.78)
        elif icon == "storm":
            pic_storm(d, px + 2, py + 2, 0.95)
        elif icon == "cart":
            pic_cart(d, px + 2, py + 10, 0.95)
        else:
            pic_chart(d, px + 2, py + 10, 56, 42, falling=True)
        tx = cx + 92
        d.text((tx, cy + 12), kicker, font=F("sans_b", 15), fill=C[colour])
        y2 = block(d, tx, cy + 34, head, F("serif_b", 21), cw - 92 - 12,
                   C["ink"], 2)
        block(d, tx, y2 + 4, body, F("sans", 16), cw - 92 - 12, C["ink"], 3)


def markets(d):
    d.line([48, 812, PAGE - 48, 812], fill=C["ink"], width=2)
    pic_chart(d, 60, 836, 64, 46)
    d.text((150, 828), "WALL STREET'S BEST WEEK IN OVER A YEAR",
           font=F("serif_b", 26), fill=C["ink"])
    block(d, 150, 864,
          "The S&P 500 jumps 1.6% on Friday to cap a roaring week for US stocks.",
          F("sans", 18), PAGE - 48 - 150, C["ink"], 3)


def ticker(d):
    d.rectangle([48, 916, PAGE - 48, 986], fill=C["ink"])
    text = ("KUWAIT DRONE ATTACK KILLS TWO ITALIAN TECHNICIANS  •  SAP CONFIRMS "
            "SECURITY INCIDENT  •  SPAIN VOTES SUNDAY")
    fnt = F("sans_b", 19)
    lines = fit_lines(d, text, fnt, PAGE - 48 - 48 - 24)
    ty = 951 - (len(lines) * 26) // 2
    for ln in lines:
        centred(d, ty, ln, fnt, C["paper"])
        ty += 26


def main():
    img = Image.new("RGB", (PAGE, PAGE), C["paper"])
    d = ImageDraw.Draw(img)
    masthead(d)
    lead(d)
    grid(d)
    markets(d)
    ticker(d)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
