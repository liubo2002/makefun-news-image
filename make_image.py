#!/usr/bin/env python3
"""Render the news-image-20261204 entry: one front page summing up
Friday 4 December 2026. Data-driven: edit STORIES/TICKER and re-run.

Output: entry.png, 1024x1024, PNG (gate: <=1 MiB, <=1024x1024).
Rendered at 2x and downscaled for clean text edges.
"""
from PIL import Image, ImageDraw, ImageFont
import math

# ---------------- data (swap on Dec 5 finalization) ----------------
DATE_LINE = "FRIDAY 4 DECEMBER 2026"
LEAD = {
    "kicker": "CLIMATE · GENEVA",
    "headline": "THE PLANET'S\nPRESSURE COOKER",
    "body": "The strongest El Niño on record — stronger than any since 1950 — "
            "will persist into 2027, the WMO warned. November's world averaged "
            "over 2.05°C above pre-industrial levels, a record by a wide margin.",
    "chips": ["STRONGEST SINCE 1950", "NEAR-100% TO MAR 2027", "PACIFIC +3.7°C"],
}
RIGHT = [
    {
        "kicker": "UKRAINE WAR · KYIV",
        "headline": "BALLISTIC MISSILES HIT KYIV FOR FOURTH STRAIGHT DAY",
        "body": "Russian ballistic missiles struck Kyiv on Friday evening, killing 2 "
                "and wounding 12, including two 16-year-old boys — a fourth straight "
                "day of attacks, on a day of mourning for 14 killed earlier in the "
                "week. Marco Rubio told NATO allies Russia is “not serious” about peace.",
        "stat": "2 KILLED · 12 WOUNDED FRIDAY",
        "icon": "kyiv",
    },
]
BOTTOM = [
    {
        "kicker": "CHIPS · WASHINGTON",
        "headline": "SENATE GRILLS NVIDIA CHIEF OVER CHINA CHIPS",
        "body": "Jensen Huang faced 3+ hours of questioning over chips smuggled to "
                "China, conceding smuggling happens “with our chips in it.” Trump "
                "defended him Friday; Lutnick faces a Dec 17 subpoena.",
        "icon": "chip",
    },
    {
        "kicker": "MARKETS · CRYPTO",
        "headline": "BITCOIN FALLS BELOW $50,000",
        "body": "First time below $50,000 since August 2024, down 15% in 48 hours "
                "after an NSA quantum-encryption warning; the crypto market fell "
                "under $2 trillion.",
        "icon": "chart",
    },
    {
        "kicker": "INDIA · NEW DELHI",
        "headline": "RATES HIKED 50BP; WOMEN'S QUOTA PASSES",
        "body": "The RBI raised its repo rate to 6.00% in a 5–1 vote, its biggest "
                "hike since 2022, as inflation breached 6%. Parliament also cleared "
                "33% women's quota bills (177–65; 363–166).",
        "icon": "india",
    },
    {
        "kicker": "GAZA · KHAN YOUNIS",
        "headline": "CAMPS DECLARED DISASTER ZONES",
        "body": "Storms flooded or damaged 22,500 tents at 67 sites, affecting "
                "~4,900 families; 71 schools were damaged and a 5-year-old boy "
                "drowned near Khan Younis.",
        "icon": "gaza",
    },
]
TICKER = ("ALSO TODAY:  KIM RETURNS FROM BEIJING, FIRST STATE VISIT IN 44 YEARS  ·  "
          "SAROV BLAST KILLS 5, NO RADIATION LEAK  ·  NORRIS TOPS ABU DHABI F1 PRACTICE  ·  "
          "WALTZ NAMED TRUMP PRESS SECRETARY")
FOOTER = "FRIDAY 4 DECEMBER 2026  ·  REPORTS: WMO · REUTERS · AP · THE HINDU · USA TODAY · BBC"

# ---------------- style ----------------
S = 2  # supersample
W = H = 1024 * S
PAPER = (247, 242, 231)
INK = (20, 20, 20)
RED = (190, 16, 40)
NAVY = (13, 32, 56)
MUTED = (92, 86, 76)
RULE = (20, 20, 20)
F = "/usr/share/fonts/truetype/noto/"
def font(name, px):
    return ImageFont.truetype(F + name, int(px * S))

SERIF_BLACK = "NotoSerifDisplay-Black.ttf"
SERIF_XB = "NotoSerif-ExtraBold.ttf"
SANS_BLACK = "NotoSans-Black.ttf"
SANS_XB = "NotoSans-ExtraBold.ttf"
SANS_B = "NotoSans-Bold.ttf"
SANS_R = "NotoSans-Regular.ttf"
SANS_M = "NotoSans-Medium.ttf"

def X(v): return int(v * S)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text_block(draw, xy, text, fnt, fill, max_w, leading=1.18, align="left"):
    x, y = xy
    lines = []
    for para in text.split("\n"):
        lines += wrap(draw, para, fnt, max_w)
    lh = fnt.size * leading
    for ln in lines:
        w = draw.textlength(ln, font=fnt)
        tx = x if align == "left" else x + (max_w - w) / 2
        draw.text((tx, y), ln, font=fnt, fill=fill)
        y += lh
    return y

def kicker(draw, x, y, label):
    f = font(SANS_BLACK, 15)
    draw.rectangle([x, y + X(2), x + X(22), y + X(12)], fill=RED)
    draw.text((x + X(30), y - X(2)), label, font=f, fill=RED)
    return y + X(24)

def chip(draw, x, y, label):
    f = font(SANS_BLACK, 14.5)
    w = draw.textlength(label, font=f) + X(20)
    draw.rounded_rectangle([x, y, x + w, y + X(30)], radius=X(15), fill=INK)
    draw.text((x + X(10), y + X(5)), label, font=f, fill=(255, 255, 255))
    return x + w + X(10)

# ---------------- lead visual: Pacific heat map ----------------
def heat_map(base, box):
    x0, y0, x1, y1 = (int(v) for v in box)
    w, h = x1 - x0, y1 - y0
    panel = Image.new("RGB", (w, h), NAVY)
    d = ImageDraw.Draw(panel, "RGBA")
    # ocean shading bands
    for i in range(40):
        yy = int(h * i / 40)
        d.rectangle([0, yy, w, yy + h // 40 + 1], fill=(13 + i // 3, 32 + i // 2, 56 + i))
    # heat blob (concentric ellipses, hot core)
    cx, cy = int(w * 0.52), int(h * 0.46)
    stops = [(255, 214, 90), (255, 160, 60), (244, 96, 44), (214, 40, 40), (160, 20, 50)]
    for i in range(26, 0, -1):
        t = i / 26
        col = stops[min(int((1 - t) * len(stops)), len(stops) - 1)]
        rx, ry = int(w * 0.34 * t), int(h * 0.40 * t)
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col + (90,))
    # stylised continents (silhouettes framing the Pacific)
    land = (216, 208, 186, 255)
    def poly(pts):
        d.polygon([(int(w * a), int(h * b)) for a, b in pts], fill=land)
    # Asia (top-left) with SE-Asia peninsula
    poly([(0, 0), (0.22, 0), (0.26, 0.10), (0.21, 0.22), (0.24, 0.34), (0.18, 0.42),
          (0.16, 0.52), (0.13, 0.44), (0.11, 0.34), (0.07, 0.26), (0, 0.30)])
    # Australia (bottom-left)
    poly([(0.06, 0.68), (0.14, 0.63), (0.24, 0.66), (0.26, 0.78), (0.20, 0.88),
          (0.10, 0.87), (0.05, 0.78)])
    # North America (top-right)
    poly([(1, 0), (0.76, 0), (0.73, 0.10), (0.79, 0.20), (0.76, 0.32), (0.82, 0.38),
          (0.88, 0.30), (0.94, 0.34), (1, 0.26)])
    # South America (bottom-right, tapering)
    poly([(0.82, 0.46), (0.94, 0.48), (0.97, 0.62), (0.92, 0.80), (0.87, 0.96),
          (0.83, 0.80), (0.80, 0.60)])
    d.text((X(12), X(8)), "ASIA", font=font(SANS_BLACK, 13), fill=NAVY)
    d.text((w - X(112), X(8)), "AMERICAS", font=font(SANS_BLACK, 13), fill=NAVY)
    d.text((int(w * 0.09), h - X(52)), "AUSTRALIA", font=font(SANS_BLACK, 11), fill=NAVY)
    # equator dashed
    for xx in range(0, w, X(14)):
        d.line([xx, cy, xx + X(7), cy], fill=(255, 255, 255, 140), width=X(2))
    # labels
    d.text((int(w * 0.40), X(8)), "TROPICAL PACIFIC", font=font(SANS_BLACK, 14), fill=(255, 255, 255))
    d.text((int(w * 0.445), X(30)), "EL NIÑO", font=font(SANS_BLACK, 16), fill=(255, 255, 255))
    d.text((cx - X(74), cy - X(18)), "+3.7°C", font=font(SANS_BLACK, 34), fill=(255, 255, 255))
    d.text((cx - X(74), cy + X(20)), "DEC–FEB AVG", font=font(SANS_B, 13), fill=(255, 255, 255))
    d.text((int(w * 0.36), h - X(28)), "2015–16 PEAK: +2.6°C", font=font(SANS_B, 13), fill=(255, 255, 255))
    base.paste(panel, (x0, y0))
    ImageDraw.Draw(base).rectangle([x0, y0, x1, y1], outline=INK, width=X(2))

# ---------------- small icons ----------------
def icon_kyiv(d, x, y, w):
    # skyline + burst
    base = y + X(64)
    for i, (bx, bh) in enumerate([(0, 44), (26, 62), (56, 36), (84, 54), (116, 40)]):
        d.rectangle([x + X(bx), base - X(bh), x + X(bx + 22), base], fill=INK)
    cx, cy = x + X(158), y + X(16)
    for a in range(0, 360, 30):
        r = math.radians(a)
        d.line([cx, cy, cx + X(20) * math.cos(r), cy + X(20) * math.sin(r)], fill=RED, width=X(3))
    d.ellipse([cx - X(6), cy - X(6), cx + X(6), cy + X(6)], fill=RED)

def icon_chip(d, x, y, w):
    cx, cy, s = x + X(56), y + X(32), X(24)
    for i in range(-2, 3):
        d.line([cx + i * X(11), cy - s - X(8), cx + i * X(11), cy - s], fill=INK, width=X(3))
        d.line([cx + i * X(11), cy + s, cx + i * X(11), cy + s + X(8)], fill=INK, width=X(3))
        d.line([cx - s - X(8), cy + i * X(11), cx - s, cy + i * X(11)], fill=INK, width=X(3))
        d.line([cx + s, cy + i * X(11), cx + s + X(8), cy + i * X(11)], fill=INK, width=X(3))
    d.rounded_rectangle([cx - s, cy - s, cx + s, cy + s], radius=X(6), fill=NAVY)
    d.text((cx - X(13), cy - X(10)), "AI", font=font(SANS_BLACK, 17), fill=(255, 255, 255))

def icon_chart(d, x, y, w):
    pts = [(0, 6), (30, 13), (58, 10), (86, 25), (112, 37), (140, 52)]
    xy = [(x + X(a), y + X(b)) for a, b in pts]
    d.line(xy, fill=RED, width=X(5), joint="curve")
    ex, ey = xy[-1]
    d.polygon([(ex, ey + X(12)), (ex - X(12), ey - X(4)), (ex + X(2), ey - X(8))], fill=RED)
    d.line([x, y + X(62), x + X(150), y + X(62)], fill=INK, width=X(2))

def icon_india(d, x, y, w):
    # parliament dome + columns
    cx = x + X(52)
    d.pieslice([cx - X(32), y + X(8), cx + X(32), y + X(44)], 180, 360, fill=RED)
    d.line([cx, y + X(2), cx, y + X(10)], fill=RED, width=X(3))
    d.rectangle([cx - X(38), y + X(26), cx + X(38), y + X(32)], fill=INK)
    for i in range(5):
        px = cx - X(30) + i * X(15)
        d.rectangle([px, y + X(36), px + X(7), y + X(56)], fill=INK)
    d.rectangle([cx - X(40), y + X(58), cx + X(40), y + X(64)], fill=INK)
    d.text((x + X(108), y + X(8)), "passed\nby 2/3+", font=font(SANS_B, 14), fill=INK)

def icon_gaza(d, x, y, w):
    # tent + rain
    d.polygon([(x + X(10), y + X(58)), (x + X(58), y + X(16)), (x + X(106), y + X(58))], outline=INK, width=X(4))
    d.line([x + X(58), y + X(16), x + X(58), y + X(58)], fill=INK, width=X(3))
    for i in range(5):
        rx = x + X(118 + i * 8)
        d.line([rx, y + X(4 + (i % 2) * 8), rx - X(5), y + X(22 + (i % 2) * 8)], fill=NAVY, width=X(3))
    d.line([x, y + X(66), x + X(160), y + X(66)], fill=NAVY, width=X(4))

ICONS = {"kyiv": icon_kyiv, "chip": icon_chip, "chart": icon_chart, "india": icon_india, "gaza": icon_gaza}

# ---------------- page ----------------
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = X(28)
    # masthead
    d.line([M, X(22), W - M, X(22)], fill=INK, width=X(3))
    d.text((W // 2, X(30)), "THE WORLD", font=font(SERIF_BLACK, 84), fill=INK, anchor="ma")
    d.line([M, X(124), W - M, X(124)], fill=INK, width=X(3))
    d.line([M, X(131), W - M, X(131)], fill=INK, width=X(1))
    d.text((M, X(140)), DATE_LINE, font=font(SANS_BLACK, 17), fill=INK)
    d.text((W // 2, X(140)), "ONE DAY'S NEWS IN ONE PICTURE", font=font(SANS_M, 15), fill=MUTED, anchor="ma")
    d.text((W - M, X(140)), "WORLD EDITION", font=font(SANS_BLACK, 17), fill=INK, anchor="ra")

    # lead (left, wide)
    lx, lw = M, X(612)
    y = kicker(d, lx, X(178), LEAD["kicker"])
    y = text_block(d, (lx, y), LEAD["headline"], font(SERIF_BLACK, 47), INK, lw, leading=1.04)
    heat_map(img, (lx, y + X(8), lx + lw, y + X(194)))
    y += X(206)
    y = text_block(d, (lx, y), LEAD["body"], font(SANS_R, 18.5), INK, lw, leading=1.24)
    cx = lx
    for c in LEAD["chips"]:
        cx = chip(d, cx, y + X(6), c)

    # right column: Kyiv
    rx, rw = X(664), W - M - X(664)
    d.line([X(648), X(178), X(648), X(592)], fill=RULE, width=X(1))
    ry = X(178)
    for s in RIGHT:
        ry = kicker(d, rx, ry, s["kicker"])
        ry = text_block(d, (rx, ry), s["headline"], font(SERIF_XB, 28), INK, rw, leading=1.1)
        ICONS[s["icon"]](d, rx, ry + X(4), rw)
        ry = text_block(d, (rx, ry + X(88)), s["body"], font(SANS_R, 17.5), INK, rw, leading=1.26)
        d.text((rx, ry + X(6)), s["stat"], font=font(SANS_BLACK, 16), fill=RED)

    # bottom row: 4 boxes
    by = X(608)
    d.line([M, by, W - M, by], fill=INK, width=X(3))
    colw = (W - 2 * M - X(48)) // 4
    for i, s in enumerate(BOTTOM):
        bx = M + i * (colw + X(16))
        if i: d.line([bx - X(8), by + X(14), bx - X(8), by + X(258)], fill=RULE, width=X(1))
        yy = kicker(d, bx, by + X(16), s["kicker"])
        yy = text_block(d, (bx, yy), s["headline"], font(SERIF_XB, 20.5), INK, colw, leading=1.08)
        ICONS[s["icon"]](d, bx, yy + X(4), colw)
        text_block(d, (bx, yy + X(72)), s["body"], font(SANS_R, 14.5), INK, colw, leading=1.23)

    # ticker
    ty = X(900)
    d.rectangle([M, ty, W - M, ty + X(58)], fill=INK)
    text_block(d, (M + X(14), ty + X(8)), TICKER, font(SANS_B, 15.5), (255, 255, 255),
               W - 2 * M - X(28), leading=1.3)
    d.text((W // 2, X(970)), FOOTER, font=font(SANS_M, 13.5), fill=MUTED, anchor="ma")

    out = img.resize((1024, 1024), Image.LANCZOS)
    out.save("entry.png", optimize=True)
    print("saved entry.png", out.size)

if __name__ == "__main__":
    render()
