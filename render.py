#!/usr/bin/env python3
"""Render THE WORLD TODAY - Wednesday 25 November 2026, one-page newspaper.

Draws a 1024x1024 PNG with Pillow only. All text, numbers and pictures are
drawn here from the STORIES table below; nothing is pasted in from outside.
Run: python3 render.py  ->  writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
CREAM = (247, 241, 222)
PAPER = (250, 246, 232)
INK = (20, 20, 20)
RED = (200, 16, 46)
NAVY = (31, 78, 121)
AMBER = (217, 123, 0)
GREEN = (46, 125, 50)
PURPLE = (123, 31, 162)
BROWN = (141, 110, 99)
TEAL = (0, 131, 143)
SEA = (38, 92, 140)
SKY = (168, 208, 232)
GREY = (90, 88, 80)
LINE = (60, 55, 45)

F_SERIF = os.path.join(HERE, "fonts", "DejaVuSerif.ttf")
F_SERIF_B = os.path.join(HERE, "fonts", "DejaVuSerif-Bold.ttf")
F_SERIF_I = os.path.join(HERE, "fonts", "DejaVuSerif-Italic.ttf")
F_SANS = os.path.join(HERE, "fonts", "DejaVuSans.ttf")
F_SANS_B = os.path.join(HERE, "fonts", "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- stories
# (number, region, title, blurb, source, status)
# Status: CONFIRMED / OFFICIAL / REPORTED / CLAIM
STORIES = [
    (1, "MIDDLE EAST", "MINES IN THE STRAIT",
     "Two tankers hit naval mines and burned in the Strait of Hormuz, the IRGC Navy says; a third tanker was claimed later. No independent confirmation.",
     "Reuters / IRNA", "CLAIM"),
    (2, "NORTH AMERICA", "AMERICA'S NEW TARIFF SHOCK",
     "Washington proposes Section 301 tariffs on 14 partners: China 20%, EU 15%, Vietnam 20%, India 17%. Nothing takes effect before a hearing on 25 Jan 2027.",
     "USTR / Reuters", "OFFICIAL"),
    (3, "ASIA", "THE CHIP ROUT GOES GLOBAL",
     "KOSPI -6.16% to 4,697.51; Samsung -9.9%, SK Hynix -11.1%, SoftBank -14.8%. The US chip index SOX fell about 8% in the morning, then closed near -0.7%; Nasdaq -0.62%.",
     "Korea Exchange / Nasdaq", "CONFIRMED"),
    (4, "ASIA", "PAKISTAN REACHES ORBIT",
     "China launches Shenzhou-24. Muhammad Zeeshan Ali is the first Pakistani in orbit and the first foreign astronaut aboard the Tiangong station.",
     "CMSA / AP", "CONFIRMED"),
    (5, "SOUTH AMERICA", "ALL 76 HOSTAGES FREED",
     "Police storm a Cartagena supermarket after a 17-hour siege and free all 76 hostages unhurt. One captor is killed; two more are held.",
     "AFP / Reuters", "CONFIRMED"),
    (6, "MIDDLE EAST", "RIYADH TOWER STRUCK",
     "Houthi forces hit Riyadh's tallest tower in the financial district. Eleven people are wounded, including two Indians, Saudi civil defence says.",
     "Saudi Civil Defence", "REPORTED"),
    (7, "NORTH AMERICA", "HUAWEI RESPONDS",
     "A day after a US jury convicted it on 10 of 12 counts, Huawei welcomes its racketeering acquittal and vows to fight the rest; sentencing is set for 14 Sep 2027.",
     "Reuters", "REPORTED"),
    (8, "AFRICA", "CAIRO TANKER FIRE KILLS 30",
     "A fuel tanker overturns on Cairo's ring road and catches fire, spreading flames to cars and motorcycles. At least 30 people are killed.",
     "Reuters", "REPORTED"),
    (9, "NORTH AMERICA", "FINCEN HIT TOO",
     "The Treasury's FinCEN says it is investigating a cyber incident a day after the CIA breach is reported; a limited set of its systems is affected.",
     "BleepingComputer", "REPORTED"),
    (10, "ASIA", "BANGLADESH RAISES PAY 36%",
     "Bangladesh lifts garment workers' minimum wage by 36% to $139 a month after street protests over pay.",
     "Reuters", "OFFICIAL"),
    (11, "OCEANIA", "PACIFIC TREATY SIGNED",
     "Australia and Solomon Islands sign a major security treaty that strengthens Canberra's position across the Pacific.",
     "Reuters", "OFFICIAL"),
    (12, "EUROPE", "30 NATIONS TO RUSSIA: STOP",
     "More than 30 countries demand Russia stop using toxic chemicals and riot-control agents as a method of war in Ukraine.",
     "Joint statement", "OFFICIAL"),
    (13, "NORTH AMERICA", "CIA AND ODNI BREACHED",
     "The CIA and the Office of the Director of National Intelligence are hit by an apparent cyberattack on unclassified systems.",
     "Reuters", "REPORTED"),
]

# stories 14-35, shown in the numbered ALSO list: (number, region, one-liner, status)
ALSO = [
    (14, "MIDDLE EAST", "Iran claims it downed a US MQ-9 and a Lucas drone over Hormuz", "CLAIM"),
    (15, "MIDDLE EAST", "Saudi-led coalition strikes Yemen's Hodeidah port", "REPORTED"),
    (16, "MIDDLE EAST", "Israel says Iran is building chemical arms; Tehran warns US bases are in range", "CLAIM"),
    (17, "NORTH AMERICA", "Trump: US war funding against Iran is secured through January", "REPORTED"),
    (18, "NORTH AMERICA", "DOJ charges 800+ defendants in 400 cases in a global anti-scam sweep", "OFFICIAL"),
    (19, "NORTH AMERICA", "US Army destroys its lead-azide explosive stockpile in Iowa", "OFFICIAL"),
    (20, "NORTH AMERICA", "Coast Guard recovers all six aboard a Cessna that crashed off Mississippi", "CONFIRMED"),
    (21, "ASIA", "China and Cambodia open Golden Dragon drills, ~3,000 troops", "OFFICIAL"),
    (22, "EUROPE", "China's Wang Yi urges the Dutch to safeguard business ties", "REPORTED"),
    (23, "ASIA", "Ousted leader Hasina sets 16 December for her return from exile in India", "REPORTED"),
    (24, "ASIA", "India and Malaysia drill hostage rescue in Exercise Harimau Shakti", "OFFICIAL"),
    (25, "ASIA", "US officials: Beijing did not direct alleged spy Alice Huang", "REPORTED"),
    (26, "ASIA", "Japan's data-centre boom faces a revolt from city residents", "REPORTED"),
    (27, "EUROPE", "Spain heads to a snap general election on Sunday", "REPORTED"),
    (28, "EUROPE", "Hungary and Ukraine make a 'fresh start' on trade talks", "REPORTED"),
    (29, "EUROPE", "UK watchdog warns on AI as Meta launches an adapted Muse", "REPORTED"),
    (30, "SOUTH AMERICA", "India greets Suriname on its Independence Day", "OFFICIAL"),
    (31, "NORTH AMERICA", "Canada's foreign-student curbs test Carney's research push", "REPORTED"),
    (32, "ASIA", "In landmine-hit Myanmar, a rebel with an artificial leg vows to fight on", "REPORTED"),
    (33, "EUROPE", "London Museum to reopen in a restored Victorian market", "CONFIRMED"),
    (34, "ASIA", "Taiwan comedian tours with guards after jokes anger Beijing", "REPORTED"),
    (35, "EUROPE", "China's Wang Yi urges Britain to back free trade", "REPORTED"),
]

REGION_COUNTS = [
    ("MIDDLE EAST", 5, RED),
    ("NORTH AMERICA", 9, NAVY),
    ("ASIA", 10, AMBER),
    ("EUROPE", 7, GREEN),
    ("SOUTH AMERICA", 2, PURPLE),
    ("AFRICA", 1, BROWN),
    ("OCEANIA", 1, TEAL),
]

BIG_NUMBERS = [
    ("76", "HOSTAGES FREED", "in Cartagena"),
    ("-6.16%", "KOSPI", "to 4,697.51"),
    ("14", "TARIFF PARTNERS", "China 20% - EU 15%"),
    ("$90.72", "BRENT CRUDE", "-0.6% on the day"),
    ("800+", "CHARGED", "in DOJ scam sweep"),
]

TIMELINE = [
    ("00:09", "Korea halts program trading for 5 minutes as KOSPI futures slide 5%"),
    ("00:18", "Shenzhou-24 lifts off from Jiuquan, China"),
    ("03:56", "Shenzhou-24 docks with the Tiangong station"),
    ("09:46", "IRGC claim of two tankers mined in Hormuz is reported"),
    ("21:00", "Wall St closes: Nasdaq -0.62%, Dow +0.33%, S&P -0.25%"),
]

DATE_CHECK = [
    "Huang was reinstated as Nvidia CEO Mon 23 Nov; his apology to staff was Tue 24 Nov - neither is counted above.",
    "Three tankers hit mines in Hormuz on Mon 23 Nov - reported before today; only Wednesday's claims are counted.",
    "The Cartagena siege began Tue 24 Nov - the rescue that freed all 76 hostages was Wed 25 Nov.",
    "Sinner's knee surgery was announced Tue 24 Nov. NOT YET: US tariffs (hearing 25 Jan 2027), OPEC+ (29 Nov),",
    "Spain's vote (Sunday), Hasina's return (16 Dec), the Hong Kong fire anniversary (26 Nov).",
]

STATUS_COLOR = {
    "CONFIRMED": (27, 94, 32),
    "OFFICIAL": NAVY,
    "REPORTED": (120, 72, 0),
    "CLAIM": RED,
}


def wrap(d, text, fnt, width):
    """Greedy word wrap by pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def trunc(d, text, fnt, width):
    """Shorten text to fit width, cutting at a word boundary, never mid-word."""
    if d.textlength(text, font=fnt) <= width:
        return text
    cut = text
    while cut and d.textlength(cut + "...", font=fnt) > width:
        cut = cut[:-1]
    cut = cut.rstrip()
    if " " in cut:
        cut = cut.rsplit(" ", 1)[0]
    return cut + "..."


def pill(d, x, y, status, fnt):
    """Small status pill; returns its width."""
    w = int(d.textlength(status, font=fnt)) + 12
    h = 14
    col = STATUS_COLOR[status]
    d.rounded_rectangle([x, y, x + w, y + h], radius=7, fill=col)
    d.text((x + 6, y + 2), status, font=fnt, fill=(255, 255, 255))
    return w


def num_badge(d, x, y, n, size=15):
    """Red circle with a white story number."""
    r = size // 2
    d.ellipse([x, y, x + size, y + size], fill=RED)
    f = font(F_SANS_B, 10 if size <= 15 else 12)
    t = str(n)
    tw = d.textlength(t, font=f)
    d.text((x + (size - tw) / 2, y + (size - 12) / 2 - 1), t, font=f, fill=(255, 255, 255))


# ------------------------------------------------------------------ header
def draw_header(d):
    d.text((W // 2, 16), "W E D N E S D A Y  -  T H E  W O R L D  I N  O N E  D A Y",
           font=font(F_SANS_B, 14), fill=RED, anchor="ma")
    mast = font(F_SERIF_B, 86)
    d.text((W // 2, 34), "THE WORLD TODAY", font=mast, fill=INK, anchor="ma")
    d.line([(28, 128), (996, 128)], fill=INK, width=3)
    d.line([(28, 133), (996, 133)], fill=INK, width=1)
    d.text((W // 2, 140), "WEDNESDAY 25 NOVEMBER 2026",
           font=font(F_SERIF_B, 25), fill=INK, anchor="ma")
    d.text((W // 2, 172),
           "Mines in Hormuz, a tariff shock in Washington, and a chip rout that swept Asia.",
           font=font(F_SERIF_I, 16), fill=(60, 55, 45), anchor="ma")
    d.text((W // 2, 196), "35 STORIES  \u2022  7 REGIONS  \u2022  13 DRAWN  \u2022  22 ALSO LISTED",
           font=font(F_SANS_B, 14), fill=INK, anchor="ma")


def draw_region_bar(d):
    x0, y0, total_w = 28, 216, 968
    per = total_w / 35.0
    x = x0
    f_count = font(F_SANS_B, 10)
    for name, count, col in REGION_COUNTS:
        wseg = per * count
        d.rectangle([x, y0, x + wseg - 1, y0 + 16], fill=col)
        d.text((x + wseg / 2, y0 + 3), str(count), font=f_count,
               fill=(255, 255, 255), anchor="ma")
        x += wseg
    # one legend line under the bar: coloured "NAME n" entries
    f = font(F_SANS_B, 10)
    parts, widths = [], []
    for name, count, col in REGION_COUNTS:
        parts.append(("%s %d" % (name, count), col))
        widths.append(d.textlength(parts[-1][0], font=f))
    sep_w = d.textlength("  \u2022  ", font=f)
    total = sum(widths) + sep_w * (len(parts) - 1)
    x = (W - total) / 2
    for i, (label, col) in enumerate(parts):
        d.text((x, y0 + 20), label, font=f, fill=col)
        x += widths[i]
        if i < len(parts) - 1:
            d.text((x, y0 + 20), "  \u2022  ", font=f, fill=GREY)
            x += sep_w


def draw_big_numbers(d):
    x0, y0, w, h, gap = 28, 250, 186, 46, 9
    f_num = font(F_SERIF_B, 22)
    f_lab = font(F_SANS_B, 10)
    f_sub = font(F_SANS, 9)
    for i, (num, lab, sub) in enumerate(BIG_NUMBERS):
        x = x0 + i * (w + gap)
        d.rectangle([x, y0, x + w, y0 + h], outline=LINE, width=1, fill=PAPER)
        d.rectangle([x, y0, x + w, y0 + 3], fill=RED)
        nw = d.textlength(num, font=f_num)
        d.text((x + 8, y0 + 12), num, font=f_num, fill=RED)
        tx = x + 12 + nw
        d.text((tx, y0 + 9), lab, font=f_lab, fill=INK)
        d.text((tx, y0 + 24), sub, font=f_sub, fill=GREY)


# ---------------------------------------------------------------------- trio
def draw_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + h - 52, x + w, y + h], fill=SEA)
    d.rectangle([x, y + h - 52, x + w, y + h - 48], fill=(255, 255, 255))
    # tanker: dark hull, deck boxes, funnel
    hx, hy = x + 28, y + h - 52
    d.polygon([(hx, hy), (hx + 200, hy), (hx + 188, hy + 26), (hx + 8, hy + 26)],
              fill=(25, 25, 25))
    for i, bw in enumerate([34, 30, 26]):
        bx = hx + 18 + i * 52
        d.rectangle([bx, hy - 22, bx + bw, hy], fill=(200, 60, 40) if i % 2 == 0 else (240, 180, 40))
    d.rectangle([hx + 168, hy - 34, hx + 192, hy], fill=(240, 240, 240))
    d.rectangle([hx + 168, hy - 40, hx + 192, hy - 34], fill=RED)
    # explosion starburst above the bow
    ex, ey = x + w - 62, y + 34
    for ang in range(0, 360, 30):
        import math
        r1, r2 = 12, 30
        a = math.radians(ang)
        a2 = math.radians(ang + 15)
        d.polygon([(ex, ey),
                   (ex + r2 * math.cos(a), ey + r2 * math.sin(a)),
                   (ex + r1 * math.cos(a2), ey + r1 * math.sin(a2))],
                  fill=(255, 140, 0) if ang % 60 == 0 else (255, 200, 0))
    d.ellipse([ex - 11, ey - 11, ex + 11, ey + 11], fill=(255, 80, 0))
    # two naval mines in the water
    for mx, my in [(x + 42, y + h - 26), (x + w - 96, y + h - 18)]:
        for ang in range(0, 360, 45):
            import math
            a = math.radians(ang)
            d.line([(mx, my), (mx + 13 * math.cos(a), my + 13 * math.sin(a))],
                   fill=(20, 20, 20), width=2)
        d.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=(20, 20, 20))
    d.text((x + 8, y + 6), "STRAIT OF HORMUZ", font=font(F_SANS_B, 10), fill=INK)


def draw_tariffs(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    bars = [("CHINA", 20, RED), ("EU", 15, NAVY), ("VIETNAM", 20, RED), ("INDIA", 17, AMBER)]
    base = y + h - 26
    top = y + 22
    bw, gap = 52, 18
    bx = x + 22
    d.text((x + 10, y + 5), "PROPOSED SECTION 301 RATE, %", font=font(F_SANS_B, 10), fill=INK)
    d.line([(x + 14, base), (x + w - 14, base)], fill=INK, width=2)
    for name, val, col in bars:
        bh = (base - top) * val / 22.0
        d.rectangle([bx, base - bh, bx + bw, base], fill=col)
        d.text((bx + bw / 2, base - bh - 15), "%d%%" % val,
               font=font(F_SANS_B, 12), fill=INK, anchor="ma")
        d.text((bx + bw / 2, base + 5), name, font=font(F_SANS_B, 10), fill=INK, anchor="ma")
        bx += bw + gap


def draw_selloff(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    d.text((x + 10, y + 5), "MARKETS, 25 NOV  -  % CHANGE", font=font(F_SANS_B, 10), fill=INK)
    # axes
    ox, oy = x + 34, y + h - 30
    d.line([(ox, y + 20), (ox, oy)], fill=GREY, width=1)
    d.line([(ox, oy), (x + w - 12, oy)], fill=GREY, width=1)
    d.text((x + 6, oy - 6), "0", font=font(F_SANS, 9), fill=GREY)
    pts = [("KOSPI", -6.16), ("NIKKEI", -2.78), ("TAIEX", -4.8), ("SOX*", -0.7), ("NASDAQ", -0.62)]
    step = (w - 60) / (len(pts) - 1)
    scale = (oy - (y + 26)) / 7.0
    prev = None
    for i, (name, val) in enumerate(pts):
        px = ox + 12 + i * step
        py = oy + val * scale
        if prev:
            d.line([prev, (px, py)], fill=RED, width=3)
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)
        d.text((px, py - 16), "%.1f" % val if abs(val) >= 1 else "%.2f" % val,
               font=font(F_SANS_B, 10), fill=RED, anchor="ma")
        d.text((px, oy + 5), name, font=font(F_SANS_B, 9), fill=INK, anchor="ma")
        prev = (px, py)
    d.text((x + 10, y + h - 13), "*SOX fell ~8% in the morning, then recovered.",
           font=font(F_SANS, 9), fill=GREY)


TRIO_DRAW = {1: draw_hormuz, 2: draw_tariffs, 3: draw_selloff}


def draw_trio(d):
    y0, ph, pw, gap = 308, 248, 312, 16
    f_title = font(F_SERIF_B, 18)
    f_blurb = font(F_SANS, 10)
    f_src = font(F_SANS, 9)
    for i, s in enumerate(STORIES[:3]):
        n, region, title, blurb, src, status = s
        x = 28 + i * (pw + gap)
        d.rectangle([x, y0, x + pw, y0 + ph], outline=LINE, width=1, fill=PAPER)
        TRIO_DRAW[n](d, x + 1, y0 + 1, pw - 2, 112)
        num_badge(d, x + 8, y0 + 120, n, 18)
        rc = dict((r[0], r[2]) for r in REGION_COUNTS)[region]
        d.text((x + 32, y0 + 123), region, font=font(F_SANS_B, 10), fill=rc)
        lines = wrap(d, title, f_title, pw - 16)
        ty = y0 + 142
        for ln in lines[:2]:
            d.text((x + 8, ty), ln, font=f_title, fill=INK)
            ty += 21
        blines = wrap(d, blurb, f_blurb, pw - 16)
        if len(blines) > 3:
            keep = blines[2].rsplit(" ", 1)[0]
            blines = blines[:2] + [keep + " ..."]
        by = ty + 2
        for ln in blines[:3]:
            d.text((x + 8, by), ln, font=f_blurb, fill=INK)
            by += 13
        d.text((x + 8, y0 + ph - 18), "Source: " + src, font=f_src, fill=GREY)
        pill(d, x + pw - 82, y0 + ph - 20, status, font(F_SANS_B, 8))


# ---------------------------------------------------------------- timeline
def draw_timeline(d):
    y0 = 560
    d.text((28, y0), "THE DAY IN UTC", font=font(F_SANS_B, 12), fill=RED)
    d.line([(150, y0 + 6), (996, y0 + 6)], fill=RED, width=1)
    f_time = font(F_SANS_B, 11)
    f_txt = font(F_SANS, 9)
    col_w = 192
    for i, (t, txt) in enumerate(TIMELINE):
        x = 28 + i * col_w
        d.text((x, y0 + 16), t, font=f_time, fill=RED)
        for j, ln in enumerate(wrap(d, txt, f_txt, col_w - 8)[:2]):
            d.text((x, y0 + 30 + j * 11), ln, font=f_txt, fill=INK)


# ------------------------------------------------------- ten drawn stories
ICON_BG = {4: NAVY, 5: TEAL, 6: RED, 7: NAVY, 8: BROWN, 9: (20, 20, 20),
           10: GREEN, 11: TEAL, 12: PURPLE, 13: (20, 20, 20)}


def draw_icon(d, n, x, y, w, h):
    """A small flat pictogram for story n inside box x,y,w,h (white on colour)."""
    cx, cy = x + w // 2, y + h // 2
    WHT = (255, 255, 255)
    if n == 4:  # rocket
        d.polygon([(cx, cy - 12), (cx + 7, cy + 2), (cx - 7, cy + 2)], fill=WHT)
        d.rectangle([cx - 7, cy + 2, cx + 7, cy + 10], fill=WHT)
        d.polygon([(cx, cy + 10), (cx + 4, cy + 16), (cx - 4, cy + 16)], fill=(255, 200, 0))
        d.ellipse([cx - 16, cy - 2, cx - 8, cy + 6], fill=WHT)
        d.ellipse([cx + 8, cy - 2, cx + 16, cy + 6], fill=WHT)
    elif n == 5:  # three freed people + check
        for dx in (-14, 0, 14):
            d.ellipse([cx + dx - 4, cy - 10, cx + dx + 4, cy - 2], fill=WHT)
            d.rectangle([cx + dx - 5, cy, cx + dx + 5, cy + 12], fill=WHT)
        d.line([(cx + 12, cy + 10), (cx + 16, cy + 14), (cx + 20, cy + 4)],
               fill=(255, 220, 0), width=3)
    elif n == 6:  # tower + burst
        d.rectangle([cx - 8, cy - 12, cx + 8, cy + 14], fill=WHT)
        d.line([(cx, cy - 12), (cx, cy - 15)], fill=WHT, width=3)
        d.ellipse([cx - 3, cy - 15, cx + 3, cy - 9], fill=(255, 200, 0))
        for dx in (-16, 16):
            d.line([(cx + dx, cy + 8), (cx + dx + 4, cy + 3)], fill=(255, 200, 0), width=2)
    elif n == 7:  # gavel
        d.rectangle([cx - 14, cy - 8, cx + 6, cy + 0], fill=WHT)
        d.line([(cx + 2, cy - 2), (cx + 16, cy + 12)], fill=WHT, width=4)
        d.rectangle([cx - 16, cy + 10, cx + 18, cy + 14], fill=WHT)
    elif n == 8:  # crashed tanker + flame
        d.polygon([(cx - 18, cy + 4), (cx + 14, cy - 6), (cx + 18, cy + 6), (cx - 12, cy + 12)],
                  fill=WHT)
        d.polygon([(cx + 8, cy - 14), (cx + 13, cy - 4), (cx + 3, cy - 4)], fill=(255, 140, 0))
        d.polygon([(cx + 12, cy - 12), (cx + 17, cy - 2), (cx + 7, cy - 2)], fill=(255, 200, 0))
    elif n == 9:  # shield with a check
        d.polygon([(cx, cy - 14), (cx + 11, cy - 10), (cx + 11, cy + 1),
                   (cx, cy + 15), (cx - 11, cy + 1), (cx - 11, cy - 10)], fill=WHT)
        d.line([(cx - 5, cy), (cx - 1, cy + 4), (cx + 6, cy - 5)],
               fill=(20, 20, 20), width=3)
    elif n == 10:  # banknote
        d.rectangle([cx - 17, cy - 9, cx + 17, cy + 9], fill=WHT)
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], outline=(46, 125, 50), width=2)
        d.text((cx, cy - 5), "$", font=font(F_SANS_B, 10), fill=(46, 125, 50), anchor="ma")
    elif n == 11:  # two flags
        d.line([(cx - 8, cy - 14), (cx - 8, cy + 14)], fill=WHT, width=2)
        d.line([(cx + 8, cy - 14), (cx + 8, cy + 14)], fill=WHT, width=2)
        d.polygon([(cx - 8, cy - 14), (cx + 6, cy - 10), (cx - 8, cy - 6)], fill=WHT)
        d.polygon([(cx + 8, cy - 14), (cx + 22, cy - 10), (cx + 8, cy - 6)], fill=(255, 220, 0))
    elif n == 12:  # flask
        d.polygon([(cx - 4, cy - 14), (cx + 4, cy - 14), (cx + 4, cy - 2),
                   (cx + 11, cy + 12), (cx - 11, cy + 12), (cx - 4, cy - 2)], fill=WHT)
        d.rectangle([cx - 8, cy + 4, cx + 8, cy + 12], fill=PURPLE)
    elif n == 13:  # padlock
        d.rectangle([cx - 10, cy - 4, cx + 10, cy + 13], fill=WHT)
        d.arc([cx - 7, cy - 14, cx + 7, cy + 2], 180, 360, fill=WHT, width=3)
        d.ellipse([cx - 2, cy + 1, cx + 2, cy + 5], fill=(20, 20, 20))


SHORT_BLURBS = {
    4: "Shenzhou-24 lifts off; Ali is the first Pakistani in orbit.",
    5: "Police free all 76 hostages in Cartagena unhurt.",
    6: "Houthi forces hit Riyadh's tallest tower; 11 are wounded.",
    7: "Huawei welcomes racketeering acquittal.",
    8: "A fuel tanker overturns on Cairo's ring road; at least 30 die.",
    9: "FinCEN probes a cyber incident after the CIA breach.",
    10: "Bangladesh lifts garment workers' pay 36% to $139 a month.",
    11: "Australia and Solomon Islands sign a major security treaty.",
    12: "30+ nations tell Russia: stop chemicals.",
    13: "The CIA and ODNI are hit by an apparent cyberattack.",
}


def draw_ten(d):
    y0, ph, pw, gap = 614, 96, 186, 10
    f_title = font(F_SERIF_B, 12)
    f_blurb = font(F_SANS, 9)
    f_src = font(F_SANS, 8)
    for row in range(2):
        for col in range(5):
            s = STORIES[3 + row * 5 + col]
            n, region, title, blurb, src, status = s
            x = 28 + col * (pw + gap)
            y = y0 + row * (ph + 8)
            d.rectangle([x, y, x + pw, y + ph], outline=LINE, width=1, fill=PAPER)
            d.rectangle([x + 1, y + 1, x + pw - 1, y + 30], fill=ICON_BG[n])
            draw_icon(d, n, x + 1, y + 1, 46, 30)
            num_badge(d, x + pw - 22, y + 6, n, 16)
            rc = dict((r[0], r[2]) for r in REGION_COUNTS)[region]
            d.text((x + 50, y + 5), region, font=font(F_SANS_B, 8), fill=(255, 255, 255))
            d.text((x + 50, y + 16), src, font=f_src, fill=(235, 230, 215))
            lines = wrap(d, title, f_title, pw - 12)
            ty = y + 34
            for ln in lines[:2]:
                d.text((x + 6, ty), ln, font=f_title, fill=INK)
                ty += 14
            blines = wrap(d, SHORT_BLURBS[n], f_blurb, pw - 12)
            by = ty + 1
            if blines:
                d.text((x + 6, by), blines[0], font=f_blurb, fill=INK)
                by += 11
            if len(blines) > 1:
                d.text((x + 6, by), trunc(d, blines[1], f_blurb, pw - 78),
                       font=f_blurb, fill=INK)
            pill(d, x + pw - 66, y + ph - 15, status, font(F_SANS_B, 7))


# ------------------------------------------------------------- map + ALSO
def lonlat_to_xy(lon, lat, x0, y0, w, h):
    return (x0 + (lon + 170.0) / 360.0 * w, y0 + (75.0 - lat) / 130.0 * h)


CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70), (-75, 73),
     (-60, 60), (-55, 47), (-65, 45), (-75, 35), (-80, 25), (-85, 15), (-95, 15),
     (-105, 20), (-115, 28), (-125, 40), (-125, 48), (-140, 60), (-165, 60)],
    [(-80, 10), (-60, 8), (-50, 0), (-40, -5), (-35, -10), (-40, -20), (-50, -30),
     (-60, -38), (-70, -50), (-73, -40), (-70, -20), (-80, -5), (-80, 5)],
    [(-10, 36), (0, 44), (-5, 48), (0, 51), (5, 53), (8, 57), (10, 59), (18, 56),
     (21, 55), (28, 60), (30, 62), (25, 65), (20, 70), (15, 70), (5, 60), (-5, 58),
     (-10, 50), (-9, 43)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (43, 12),
     (51, 10), (48, 0), (40, -10), (35, -20), (30, -30), (20, -35), (15, -25),
     (12, -10), (9, 0), (8, 4), (-8, 5), (-15, 10)],
    [(30, 62), (40, 68), (60, 70), (80, 73), (100, 76), (120, 73), (140, 72), (160, 70),
     (170, 66), (162, 60), (158, 52), (142, 50), (140, 40), (130, 35), (127, 33),
     (120, 25), (110, 20), (105, 10), (100, 5), (95, 10), (90, 22), (85, 20), (80, 8),
     (75, 8), (70, 20), (60, 25), (55, 26), (50, 29), (45, 30), (40, 35), (35, 36), (30, 40)],
    [(113, -22), (114, -30), (120, -34), (130, -32), (140, -38), (150, -37), (153, -27),
     (146, -19), (142, -11), (135, -12), (130, -13), (122, -14), (114, -20)],
]

PINS = {1: (57, 26.5), 2: (-77, 39), 3: (127, 37.5), 4: (100, 40), 5: (-75.5, 10.4),
        6: (46.7, 24.6), 7: (-74, 40.7), 8: (31.2, 30), 9: (-121, 37.4),
        10: (90.4, 23.8), 11: (159, -9), 12: (30.5, 50.4), 13: (-79, 41)}


def draw_map(d):
    x0, y0, w, h = 28, 818, 302, 120
    d.rectangle([x0, y0, x0 + w, y0 + h], outline=LINE, width=1, fill=(232, 226, 208))
    d.text((x0 + 8, y0 + 4), "WHERE IT HAPPENED", font=font(F_SANS_B, 11), fill=INK)
    mx, my, mw, mh = x0 + 4, y0 + 22, w - 8, h - 26
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat, mx, my, mw, mh) for lon, lat in poly]
        d.polygon(pts, fill=(203, 192, 160), outline=(120, 110, 90))
    f_pin = font(F_SANS_B, 7)
    for n, (lon, lat) in PINS.items():
        px, py = lonlat_to_xy(lon, lat, mx, my, mw, mh)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255))
        t = str(n)
        tw = d.textlength(t, font=f_pin)
        d.text((px - tw / 2, py - 5), t, font=f_pin, fill=(255, 255, 255))


def draw_also(d):
    x0, y0 = 342, 818
    d.text((x0, y0 + 4), "ALSO ON WEDNESDAY 25 NOVEMBER  -  14-35",
           font=font(F_SANS_B, 11), fill=INK)
    d.line([(x0, y0 + 20), (996, y0 + 20)], fill=INK, width=1)
    f_txt = font(F_SANS, 8)
    col_w, rows = 322, 11
    for i, (n, region, text, status) in enumerate(ALSO):
        col = i // rows
        row = i % rows
        x = x0 + col * (col_w + 10)
        y = y0 + 26 + row * 9
        # leave room for the status tag at the end of the line
        tag = " " + status
        tw = d.textlength(tag, font=font(F_SANS_B, 8))
        body = trunc(d, "%d. %s" % (n, text), f_txt, col_w - tw - 2)
        d.text((x, y), body, font=f_txt, fill=INK)
        d.text((x + d.textlength(body, font=f_txt) + 2, y + 1), status,
               font=font(F_SANS_B, 7), fill=STATUS_COLOR[status])


# -------------------------------------------------- date check + footer
def draw_datecheck(d):
    x0, y0, w = 28, 944, 968
    d.rectangle([x0, y0, x0 + w, y0 + 52], outline=RED, width=2, fill=(255, 244, 240))
    f_head = font(F_SANS_B, 10)
    f_txt = font(F_SANS, 9)
    lines = [
        "DATE CHECK - LEFT OUT (first reported before 25 Nov): Huang was reinstated as Nvidia CEO Mon 23 Nov; his apology to staff was Tue 24 Nov - neither is counted above; 3 Hormuz tankers mined Mon 23 Nov; Cartagena siege began Tue 24 Nov; Sinner surgery Tue 24 Nov.",
        "NOT YET: US tariffs (hearing 25 Jan 2027) - OPEC+ meets 29 Nov - Spain votes Sunday - Hasina returns 16 Dec - Hong Kong fire anniversary 26 Nov.",
    ]
    d.text((x0 + 8, y0 + 5), "DATE CHECK", font=f_head, fill=RED)
    ly = y0 + 19
    for ln in lines:
        for sub in wrap(d, ln, f_txt, w - 16):
            d.text((x0 + 8, ly), sub, font=f_txt, fill=INK)
            ly += 11


def draw_footer(d):
    f = font(F_SANS, 8)
    d.text((28, 1000),
           "HOW SURE - CONFIRMED: verified by 2+ independent reports  -  OFFICIAL: announced by a government or authority",
           font=f, fill=GREY)
    d.text((28, 1011),
           "REPORTED: named news agency  -  CLAIM: one side's claim, not independently confirmed. All events happened or were first reported Wed 25 Nov 2026.",
           font=f, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=2)
    draw_header(d)
    draw_region_bar(d)
    draw_big_numbers(d)
    draw_trio(d)
    draw_timeline(d)
    draw_ten(d)
    draw_map(d)
    draw_also(d)
    draw_datecheck(d)
    draw_footer(d)
    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
