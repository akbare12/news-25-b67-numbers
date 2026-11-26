#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261125 (Wednesday 25 Nov 2026).
Draws a dense 1024x1024 front page: 50 stories, 10 regions, 3 heroes,
10 cards, world map, ALSO list, DATE CHECK. Flat vector art, PIL only.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
NAVY = (20, 33, 61)
NAVY2 = (36, 56, 94)
RED = (192, 0, 32)
RED_DK = (150, 0, 24)
INK = (26, 26, 26)
GREY = (110, 110, 105)
LINE = (180, 172, 155)
GREEN = (31, 122, 62)
ORANGE = (198, 96, 0)
CREAM2 = (238, 231, 214)
SLATE = (168, 180, 190)

FD = "/usr/share/fonts/truetype/dejavu"
_cache = {}


def F(size, bold=False, serif=False, italic=False):
    key = (size, bold, serif, italic)
    if key in _cache:
        return _cache[key]
    if serif:
        name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
    elif italic:
        name = "DejaVuSans-BoldOblique.ttf" if bold else "DejaVuSans-Oblique.ttf"
    else:
        name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    try:
        f = ImageFont.truetype(os.path.join(FD, name), size)
    except OSError:
        f = ImageFont.load_default()
    _cache[key] = f
    return f


def tw(d, text, font, maxw):
    """Wrap text to lines fitting maxw pixels."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def cert_color(c):
    return {"C": GREEN, "R": NAVY2, "CL": ORANGE}[c]


def cert_label(c):
    return {"C": "CONFIRMED", "R": "REPORTED", "CL": "CLAIM"}[c]


# ---------------- DATA ----------------
# cert: C = confirmed/official, R = reported by wires, CL = one side's claim
HEROES = [
    dict(n=1, region="GLOBAL", scene="ship", badge="20%",
         kicker="WASHINGTON · TRADE", cert="C",
         head="TRUMP SLAPS TARIFFS ON 14 PARTNERS",
         deck="China 20%, EU 15%, Indonesia 18% after an 8-month probe; hearings into January.",
         why="WHY IT MATTERS: Costs rise on goods from 14 economies.",
         src="Reuters · USTR"),
    dict(n=2, region="EAST ASIA", scene="chart", badge="-6.2%",
         kicker="SEOUL · MARKETS", cert="C",
         head="KOSPI CRASHES 6.2% IN AI SELL-OFF",
         deck="Kospi 4,697.51, down 308.52; Samsung -9.9%, SK Hynix -11.1%; breaker trips.",
         why="WHY IT MATTERS: Tuesday's 6% rebound wiped out in a day.",
         src="Korea Exchange · Reuters"),
    dict(n=3, region="EAST ASIA", scene="rocket", badge="1ST",
         kicker="JIUQUAN · SPACE", cert="C",
         head="FIRST FOREIGNER ABOARD TIANGONG",
         deck="Shenzhou-24 docks 11:56 Beijing time; Pakistan's Zeeshan Ali, 40, stays 5-10 days.",
         why="WHY IT MATTERS: China's station opens to the world.",
         src="Xinhua · Reuters"),
]

CARDS = [
    dict(n=4, region="SOUTHEAST ASIA", scene="mine", badge="9 DEAD",
         kicker="BOGOR · GOLD MINE", cert="R",
         head="9 DEAD IN FLOODED GOLD MINE",
         deck="26 miners in a 100-m shaft since Mon; 11 escape.",
         src="AP · Reuters"),
    dict(n=5, region="AFRICA", scene="flame", badge="31",
         kicker="CAIRO · ROAD DISASTER", cert="R",
         head="FUEL TANKER FIRE KILLS 31 IN CAIRO",
         deck="Tanker overturns on the Ring Road; fire hits 27 vehicles.",
         src="AP · CNN"),
    dict(n=6, region="LATIN AMERICA", scene="store", badge="76",
         kicker="CARTAGENA · RESCUE", cert="R",
         head="76 HOSTAGES FREED AFTER 18-HOUR SIEGE",
         deck="Troops storm an Exito store at 01:30; 1 killed, 4 arrested.",
         src="Reuters · BBC"),
    dict(n=7, region="MIDDLE EAST", scene="tower", badge="4",
         kicker="GAZA · WAR", cert="R",
         head="ISRAEL KILLS HAMAS SECURITY CHIEF",
         deck="Abuelouf, 47, wife and 2 daughters die in a Shati strike.",
         src="Reuters"),
    dict(n=8, region="OCEANIA", scene="flags", badge="$740M",
         kicker="CANBERRA · TREATY", cert="C",
         head="AUSTRALIA SIGNS $740M PACT",
         deck="Solomons pact: Canberra is 'primary security partner'.",
         src="PM Australia"),
    dict(n=9, region="NORTH AMERICA", scene="blast", badge="9,500",
         kicker="IOWA · BLAST", cert="C",
         head="ARMY BLOWS UP TOXIC STOCKPILE",
         deck="9,500 lbs of lead azide blown up; EPA finds no lead.",
         src="AP"),
    dict(n=10, region="EUROPE", scene="plane", badge="90 DAYS",
         kicker="MADRID · EXILE", cert="R",
         head="ABREGO GARCIA LANDS IN SPAIN",
         deck="Arrives on a tourist visa: 'I leave with my freedom.'",
         src="Reuters"),
    dict(n=11, region="NORTH AMERICA", scene="balloon", badge="100TH",
         kicker="NEW YORK · PARADE", cert="R",
         head="MACY'S PARADE DELAYED AT 100",
         deck="100th parade moves to Sat 28 Nov; gusts hit 65 mph.",
         src="Reuters · AP"),
    dict(n=12, region="NORTH AMERICA", scene="gdp", badge="+4.3%",
         kicker="WASHINGTON · ECONOMY", cert="R",
         head="US GDP REVISED UP TO 4.3% IN Q3",
         deck="Growth beats forecasts; core inflation 3.3%.",
         src="Reuters"),
    dict(n=13, region="AFRICA", scene="drone", badge="19",
         kicker="SUDAN · WAR", cert="R",
         head="RSF DRONE STRIKES KILL 19 CIVILIANS",
         deck="Reported Wed: Damazin hit Tue night; 6 women dead, 20 hurt.",
         src="Reuters"),
]

# ALSO items 14-50: (number, region, one-line headline, cert)
ALSO = [
    (14, "SOUTH ASIA", "Bangladesh: garment wage +36%", "R"),
    (15, "EUROPE", "Sinner out after knee surgery", "R"),
    (16, "NORTH AMERICA", "LeBron triple-double, 76ers win", "R"),
    (17, "NORTH AMERICA", "Rams beat Packers 26-13", "R"),
    (18, "NORTH AMERICA", "Duke beats No. 10 UConn 77-63", "R"),
    (19, "EUROPE", "Lille stuns Bayern 2-1", "R"),
    (20, "EUROPE", "Liverpool wins 3-0 at Brugge", "R"),
    (21, "EUROPE", "Barcelona beats Sabah 4-1", "R"),
    (22, "EUROPE", "Man City draws 2-2, Napoli", "R"),
    (23, "NORTH AMERICA", "Wembanyama 44 in Spurs loss", "R"),
    (24, "NORTH AMERICA", "Knicks beat Cavaliers 121-102", "R"),
    (25, "NORTH AMERICA", "Wolves beat Thunder 113-106", "R"),
    (26, "EUROPE", "Italy wins Davis Cup QF 2-1", "R"),
    (27, "NORTH AMERICA", "Hunger Games eyes $80-90m", "R"),
    (28, "EUROPE", "London Museum reopens Saturday", "R"),
    (29, "EAST ASIA", "Taiwan comic gets security detail", "R"),
    (30, "EAST ASIA", "Hong Kong marks year since fire", "R"),
    (31, "NORTH AMERICA", "US charges 800 in scam sweep", "C"),
    (32, "SOUTH ASIA", "India, Malaysia drill hostage rescue", "R"),
    (33, "NORTH AMERICA", "Coast Guard recovers 6 after crash", "R"),
    (34, "EUROPE", "Spain snap vote; far right leads", "R"),
    (35, "EUROPE", "30+ nations: Russia halt chemicals", "R"),
    (36, "EUROPE", "Medvedev warns nuclear attack", "CL"),
    (37, "NORTH AMERICA", "Canada: 'answers to no one in US'", "R"),
    (38, "MIDDLE EAST", "Iran flogs singer 74 times", "R"),
    (39, "MIDDLE EAST", "Trump: Iran war funds till January", "R"),
    (40, "NORTH AMERICA", "S&P 500 slips 0.25%", "R"),
    (41, "EAST ASIA", "Taiex -4.8%, Nikkei -2.8%", "R"),
    (42, "GLOBAL", "WFP: wars hit food aid for millions", "R"),
    (43, "MIDDLE EAST", "Gaza officials warn meningitis", "R"),
    (44, "SOUTH ASIA", "HRW: Modi weakened checks", "R"),
    (45, "MIDDLE EAST", "Stars defend Panahi, sentenced", "R"),
    (46, "NORTH AMERICA", "US court shields ICC contacts", "R"),
    (47, "LATIN AMERICA", "Man falls off cruise ship, Bahamas", "R"),
    (48, "NORTH AMERICA", "Nor'easter threatens 81m trips", "R"),
    (49, "SOUTHEAST ASIA", "Myanmar rebel vows to fight on", "R"),
    (50, "EUROPE", "Inter beats Stuttgart 2-0", "R"),
]

NUMBERS = [
    ("20%", "tariff on China,\nhighest of 14 partners"),
    ("-6.2%", "Kospi fall;\nSamsung -9.9%"),
    ("31", "killed in Cairo\ntanker fire"),
    ("76", "hostages freed\nin Cartagena"),
    ("$740m", "Australia pact\nwith Solomons"),
    ("9,500", "lbs of lead azide\nblown up in Iowa"),
]

UTC = [
    ("00:08", "Kospi sidecar"),
    ("00:18", "Shenzhou up"),
    ("03:56", "Tiangong dock"),
    ("06:30", "Hostages freed"),
    ("15:00", "Iowa blast"),
    ("17:00", "Cairo fire"),
]

REGIONS = [
    ("NORTH AMERICA", 16, (31, 78, 140)),
    ("EUROPE", 12, (120, 60, 140)),
    ("EAST ASIA", 5, (192, 0, 32)),
    ("MIDDLE EAST", 5, (198, 96, 0)),
    ("SOUTH ASIA", 3, (31, 122, 62)),
    ("LATIN AMERICA", 2, (0, 120, 120)),
    ("SOUTHEAST ASIA", 2, (200, 140, 0)),
    ("AFRICA", 2, (140, 90, 20)),
    ("GLOBAL", 2, (90, 90, 90)),
    ("OCEANIA", 1, (0, 90, 160)),
]

# Map pins for stories 1-13: (lon, lat)
PINS = {
    1: (116.4, 39.9), 2: (127.0, 37.5), 3: (100.3, 39.7), 4: (106.8, -6.6),
    5: (31.2, 30.0), 6: (-75.5, 10.4), 7: (34.5, 31.5), 8: (160.0, -9.4),
    9: (-91.4, 40.8), 10: (-3.7, 40.4), 11: (-74.0, 40.7), 12: (-77.0, 38.9),
    13: (34.5, 11.8),
}

# Simplified continent outlines (lon, lat), equirectangular.
CONTINENTS = [
    # North America
    [(-168, 66), (-158, 58), (-140, 60), (-130, 54), (-125, 49), (-124, 42),
     (-120, 34), (-114, 29), (-110, 24), (-105, 20), (-97, 16), (-92, 15),
     (-86, 12), (-83, 9), (-79, 9), (-81, 13), (-84, 16), (-87, 21),
     (-90, 21), (-97, 26), (-93, 30), (-89, 30), (-84, 30), (-81, 25),
     (-80, 32), (-76, 35), (-74, 40), (-70, 42), (-68, 45), (-65, 44),
     (-60, 47), (-55, 47), (-60, 52), (-65, 58), (-68, 55), (-78, 62),
     (-85, 66), (-92, 66), (-110, 68), (-125, 70), (-140, 70), (-155, 71),
     (-165, 68)],
    # Greenland
    [(-58, 64), (-52, 60), (-44, 60), (-40, 64), (-32, 68), (-22, 70),
     (-25, 74), (-32, 76), (-45, 76), (-58, 74), (-62, 70)],
    # South America
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-70, -54),
     (-66, -55), (-62, -52), (-58, -45), (-52, -40), (-48, -32), (-41, -23),
     (-39, -15), (-35, -8), (-40, -3), (-44, -2), (-50, 0), (-53, 4),
     (-58, 6), (-62, 9), (-70, 11), (-75, 11)],
    # Africa
    [(-17, 15), (-17, 21), (-15, 27), (-10, 31), (-5, 35), (0, 36), (10, 37),
     (11, 34), (19, 32), (25, 32), (32, 31), (35, 28), (37, 22), (39, 18),
     (43, 12), (51, 11), (51, 2), (48, -2), (40, -10), (40, -16), (36, -20),
     (33, -26), (28, -33), (20, -35), (17, -32), (15, -27), (12, -18),
     (13, -12), (12, -6), (9, -1), (9, 4), (-8, 4), (-13, 8), (-17, 12)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (-5, 48), (0, 50), (5, 53), (8, 57),
     (10, 59), (5, 60), (12, 64), (18, 68), (25, 71), (32, 70), (45, 68),
     (60, 69), (75, 72), (95, 76), (110, 74), (130, 72), (150, 70),
     (170, 67), (178, 65), (170, 60), (162, 56), (156, 51), (142, 50),
     (140, 44), (135, 43), (127, 40), (122, 38), (120, 32), (118, 25),
     (110, 20), (108, 14), (105, 9), (103, 2), (100, 6), (98, 12),
     (94, 16), (91, 22), (87, 21), (80, 13), (77, 8), (73, 15), (70, 20),
     (66, 25), (61, 25), (57, 26), (53, 27), (50, 29), (48, 29), (56, 26),
     (59, 22), (55, 17), (50, 15), (44, 13), (42, 15), (39, 20), (37, 24),
     (35, 28), (34, 28), (35, 31), (36, 36), (30, 36), (27, 37), (23, 36),
     (19, 40), (15, 38), (12, 38), (10, 37), (8, 39), (3, 42), (0, 39),
     (-2, 37), (-6, 36), (-9, 37)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20), (114, -22)],
]


# ---------------- DRAW HELPERS ----------------
def chip(d, x, y, text, fill, fg=(255, 255, 255), size=11, bold=True):
    f = F(size, bold=bold)
    w = d.textlength(text, font=f) + 10
    d.rounded_rectangle([x, y, x + w, y + size + 7], radius=3, fill=fill)
    d.text((x + 5, y + 3), text, font=f, fill=fg)
    return w


def cert_chip(d, x, y, cert, size=11):
    return chip(d, x, y, cert, cert_color(cert), size=size)


def num_badge(d, x, y, text, size=13):
    f = F(size, bold=True)
    w = d.textlength(text, font=f) + 12
    d.rounded_rectangle([x, y, x + w, y + size + 8], radius=3, fill=RED)
    d.text((x + 6, y + 4), text, font=f, fill=(255, 255, 255))
    return w


def scene_icon(d, kind, x, y, w, h, dark=True):
    """Flat icon drawn inside a scene band at (x,y,w,h)."""
    fg = (255, 255, 255) if dark else NAVY
    acc = (255, 205, 60)
    cx, cy = x + w // 2, y + h // 2
    if kind == "ship":
        d.polygon([(x + 8, cy + 8), (x + w - 8, cy + 8), (x + w - 16, cy + 16),
                   (x + 16, cy + 16)], fill=fg)
        d.rectangle([x + 14, cy - 12, x + 30, cy + 6], fill=acc)
        d.rectangle([x + 32, cy - 12, x + 48, cy + 6], fill=(120, 200, 220))
        d.rectangle([x + 50, cy - 12, x + 64, cy + 6], fill=(255, 120, 120))
        d.line([x + 66, cy - 12, x + 66, cy + 6], fill=fg, width=3)
    elif kind == "chart":
        pts = [(x + 8, cy + 12), (x + w // 3, cy + 2), (x + 2 * w // 3, cy + 6),
               (x + w - 8, cy - 12)]
        d.line(pts, fill=RED, width=4)
        for px, py in pts[1:]:
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED)
        d.rectangle([x + 10, cy + 2, x + 20, cy + 14], fill=fg)
        d.rectangle([x + 24, cy + 6, x + 34, cy + 14], fill=fg)
    elif kind == "rocket":
        d.polygon([(cx, y + 4), (cx + 8, cy + 2), (cx + 4, cy + 8),
                   (cx - 4, cy + 8), (cx - 8, cy + 2)], fill=fg)
        d.polygon([(cx - 3, cy + 8), (cx, cy + 18), (cx + 3, cy + 8)], fill=acc)
        d.ellipse([x + w - 18, y + 4, x + w - 8, y + 14], fill=acc)
        d.ellipse([x + 6, y + 6, x + 12, y + 12], fill=fg)
    elif kind == "mine":
        d.rectangle([cx - 8, y + 4, cx + 8, y + h - 6], fill=fg)
        d.rectangle([cx - 16, y + 4, cx + 16, y + 10], fill=fg)
        d.ellipse([cx - 4, cy - 2, cx + 4, cy + 6], fill=acc)
        d.line([x + 6, y + h - 6, x + w - 6, y + h - 6], fill=fg, width=3)
    elif kind == "flame":
        d.polygon([(cx, y + 2), (cx + 10, cy), (cx + 8, cy + 10),
                   (cx - 8, cy + 10), (cx - 10, cy)], fill=acc)
        d.polygon([(cx, cy + 2), (cx + 6, cy + 8), (cx - 6, cy + 8)], fill=RED)
    elif kind == "store":
        d.rectangle([x + 8, cy - 8, x + w - 8, cy + 14], fill=fg)
        d.rectangle([cx - 8, cy + 2, cx + 8, cy + 14], fill=PAPER)
        d.rectangle([x + 12, cy - 4, x + 24, cy + 4], fill=acc)
        d.rectangle([x + w - 24, cy - 4, x + w - 12, cy + 4], fill=acc)
    elif kind == "tower":
        d.rectangle([cx - 10, y + 4, cx + 10, y + h - 4], fill=fg)
        for yy in range(y + 8, y + h - 8, 7):
            d.rectangle([cx - 6, yy, cx + 6, yy + 3], fill=acc)
    elif kind == "flags":
        d.line([x + 12, y + 4, x + 12, y + h - 4], fill=fg, width=2)
        d.line([x + w - 12, y + 4, x + w - 12, y + h - 4], fill=fg, width=2)
        d.polygon([(x + 12, y + 4), (x + 30, y + 8), (x + 12, y + 13)], fill=acc)
        d.polygon([(x + w - 12, y + 4), (x + w - 30, y + 8),
                   (x + w - 12, y + 13)], fill=(120, 200, 220))
    elif kind == "blast":
        for a in range(0, 360, 45):
            import math
            r1, r2 = 6, 16
            x1 = cx + r1 * math.cos(math.radians(a))
            y1 = cy + r1 * math.sin(math.radians(a))
            x2 = cx + r2 * math.cos(math.radians(a))
            y2 = cy + r2 * math.sin(math.radians(a))
            d.line([x1, y1, x2, y2], fill=acc, width=4)
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=fg)
    elif kind == "plane":
        d.polygon([(x + 6, cy), (x + w - 6, cy - 4), (x + w - 6, cy + 4)],
                  fill=fg)
        d.polygon([(cx - 4, cy - 10), (cx + 6, cy - 2), (cx - 2, cy - 2)],
                  fill=fg)
        d.polygon([(cx - 4, cy + 10), (cx + 6, cy + 2), (cx - 2, cy + 2)],
                  fill=fg)
    elif kind == "balloon":
        d.ellipse([cx - 12, y + 2, cx + 12, y + 20], fill=acc)
        d.line([cx - 8, y + 20, cx - 4, y + 26], fill=fg, width=2)
        d.line([cx + 8, y + 20, cx + 4, y + 26], fill=fg, width=2)
        d.rectangle([cx - 5, y + 26, cx + 5, y + 30], fill=fg)
    elif kind == "gdp":
        bars = [(10, 14), (26, 10), (42, 12), (58, 6)]
        for bx, bh in bars:
            d.rectangle([x + bx, y + h - 4 - bh, x + bx + 12, y + h - 4],
                        fill=fg)
        d.rectangle([x + 58, y + h - 4 - 6, x + 70, y + h - 4], fill=acc)
    elif kind == "drone":
        d.ellipse([cx - 14, cy - 10, cx - 6, cy - 2], fill=fg)
        d.ellipse([cx + 6, cy - 10, cx + 14, cy - 2], fill=fg)
        d.ellipse([cx - 14, cy + 2, cx - 6, cy + 10], fill=fg)
        d.ellipse([cx + 6, cy + 2, cx + 14, cy + 10], fill=fg)
        d.rectangle([cx - 8, cy - 5, cx + 8, cy + 5], fill=acc)


def scene_band(d, kind, x, y, w, h, bg, badge=None):
    d.rectangle([x, y, x + w, y + h], fill=bg)
    if badge:
        f = F(20 if len(badge) <= 5 else 16, bold=True)
        bw = d.textlength(badge, font=f)
        d.text((x + 10, y + h // 2 - 11), badge, font=f, fill=(255, 255, 255))
        scene_icon(d, kind, x + bw + 18, y + 2, w - bw - 26, h - 4)
    else:
        scene_icon(d, kind, x, y, w, h)


# ---------------- LAYOUT ----------------
def draw(img):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, H], fill=PAPER)

    # Kicker bar
    d.rectangle([0, 0, W, 22], fill=NAVY)
    d.text((8, 5), "THE WORLD IN ONE DAY", font=F(11, bold=True),
           fill=(255, 255, 255))
    r = "50 STORIES  ·  10 REGIONS  ·  EVERY ONE DATED WEDNESDAY 25 NOVEMBER 2026"
    d.text((W - 8 - d.textlength(r, font=F(11, bold=True)), 5), r,
           font=F(11, bold=True), fill=(255, 205, 60))

    # Masthead
    d.text((8, 24), "Wednesday 25 November 2026", font=F(50, bold=True, serif=True),
           fill=NAVY)
    d.line([8, 92, W - 8, 92], fill=LINE, width=1)

    # Sub-kicker
    d.text((8, 96),
           "TRUMP TARIFFS HIT 14 PARTNERS  •  KOSPI -6.2%  •  FIRST FOREIGN ASTRONAUT ABOARD TIANGONG",
           font=F(16, italic=True), fill=RED)

    # NUMBERS strip
    y0, y1 = 118, 166
    d.rectangle([8, y0, W - 8, y1], fill=CREAM2, outline=LINE)
    cw = (W - 16) / 6
    for i, (num, lab) in enumerate(NUMBERS):
        x = 8 + i * cw
        if i:
            d.line([x, y0 + 6, x, y1 - 6], fill=LINE, width=1)
        nf = F(32, bold=True)
        nw = d.textlength(num, font=nf)
        d.text((x + (cw - nw) / 2, y0 + 3), num, font=nf, fill=RED)
        for j, ll in enumerate(lab.split("\n")):
            lf = F(10, bold=True)
            lw = d.textlength(ll, font=lf)
            d.text((x + (cw - lw) / 2, y0 + 36 + j * 12), ll, font=lf, fill=INK)

    # UTC strip
    y0, y1 = 168, 188
    d.rectangle([8, y0, W - 8, y1], fill=NAVY)
    chip(d, 14, y0 + 4, "WEDNESDAY IN UTC", RED, size=10)
    ux = 150
    uw = (W - 8 - ux) / 6
    for i, (t, ev) in enumerate(UTC):
        x = ux + i * uw
        d.text((x, y0 + 4), t, font=F(11, bold=True), fill=(255, 205, 60))
        d.text((x + 34, y0 + 4), ev, font=F(10), fill=(255, 255, 255))

    # Region bar
    y0, y1 = 190, 210
    total = sum(c for _, c, _ in REGIONS)
    x = 8
    for name, cnt, col in REGIONS:
        w = (W - 16) * cnt / total
        d.rectangle([x, y0, x + w, y1], fill=col)
        lab = f"{name} {cnt}"
        lf = F(9, bold=True)
        if d.textlength(lab, font=lf) <= w - 6:
            d.text((x + 3, y0 + 5), lab, font=lf, fill=(255, 255, 255))
        x += w

    # Heroes
    hx = [8, 348, 688]
    for h, x in zip(HEROES, hx):
        w = 328
        y = 212
        scene_band(d, h["scene"], x, y, w, 86, NAVY2, badge=h["badge"])
        d.ellipse([x + 8, y + 66, x + 32, y + 90], fill=RED, outline=(255, 255, 255), width=2)
        nf = F(13, bold=True)
        t = str(h["n"])
        d.text((x + 20 - d.textlength(t, font=nf) / 2, y + 71), t, font=nf,
               fill=(255, 255, 255))
        cert_chip(d, x + w - 34, y + 6, h["cert"], size=11)
        yy = 302
        d.text((x, yy), h["kicker"], font=F(11, bold=True), fill=RED)
        yy += 15
        for ln in tw(d, h["head"], F(22, bold=True), w)[:2]:
            d.text((x, yy), ln, font=F(22, bold=True), fill=INK)
            yy += 24
        for ln in tw(d, h["deck"], F(12), w)[:2]:
            d.text((x, yy), ln, font=F(12), fill=(60, 60, 60))
            yy += 14
        for ln in tw(d, h["why"], F(11, italic=True), w)[:1]:
            d.text((x, yy), ln, font=F(11, italic=True), fill=NAVY2)
            yy += 14
        d.text((x, 414), h["src"], font=F(10), fill=GREY)

    # Cards 4-13
    for i, c in enumerate(CARDS):
        row, col = divmod(i, 5)
        x = 8 + col * 200
        y = 434 + row * 132
        w = 192
        scene_band(d, c["scene"], x, y, w, 40, NAVY2, badge=c["badge"])
        d.ellipse([x + 6, y + 26, x + 26, y + 46], fill=RED,
                  outline=(255, 255, 255), width=2)
        nf = F(11, bold=True)
        t = str(c["n"])
        d.text((x + 16 - d.textlength(t, font=nf) / 2, y + 30), t, font=nf,
               fill=(255, 255, 255))
        cert_chip(d, x + w - 30, y + 4, c["cert"], size=10)
        yy = y + 44
        d.text((x, yy), c["kicker"], font=F(10, bold=True), fill=RED)
        yy += 13
        for ln in tw(d, c["head"], F(14, bold=True), w)[:2]:
            d.text((x, yy), ln, font=F(14, bold=True), fill=INK)
            yy += 15
        for ln in tw(d, c["deck"], F(11), w)[:2]:
            d.text((x, yy), ln, font=F(11), fill=(60, 60, 60))
            yy += 12
        d.text((x, y + 118), c["src"], font=F(9), fill=GREY)

    # Section headers
    d.text((8, 698), "WHERE IT HAPPENED", font=F(13, bold=True), fill=NAVY)
    d.text((340, 698), "ALSO ON WEDNESDAY  —  STORIES 14–50",
           font=F(13, bold=True), fill=NAVY)

    # Map
    mx, my, mw, mh = 8, 718, 320, 160
    d.rectangle([mx, my, mx + mw, my + mh], fill=(233, 236, 238),
                outline=LINE)
    def proj(lon, lat):
        return (mx + (lon + 180) / 360 * mw, my + (90 - lat) / 180 * mh)
    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=SLATE,
                  outline=(120, 130, 140))
    off = {1: (8, 8), 2: (10, 6), 3: (-9, -8), 5: (-12, 7), 7: (11, -8)}
    for n, (lon, lat) in PINS.items():
        px, py = proj(lon, lat)
        dx, dy = off.get(n, (0, 0))
        cx, cy = px + dx, py + dy
        if (dx, dy) != (0, 0):
            d.line([px, py, cx, cy], fill=RED, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED,
                  outline=(255, 255, 255), width=1)
        nf = F(10, bold=True)
        t = str(n)
        d.text((cx - d.textlength(t, font=nf) / 2, cy - 6), t, font=nf,
               fill=(255, 255, 255))
    d.text((mx, my + mh + 4), "Pins carry story numbers 1–13.",
           font=F(9, italic=True), fill=GREY)

    # Legend HOW SURE
    ly = 902
    d.text((8, ly), "HOW SURE", font=F(11, bold=True), fill=RED)
    for j, (c, txt) in enumerate([
            ("C", "CONFIRMED = on the record"),
            ("R", "REPORTED = wires / outlets"),
            ("CL", "CLAIM = one side's account, unverified")]):
        yy = ly + 15 + j * 13
        chip(d, 8, yy, c, cert_color(c), size=9)
        d.text((8 + (26 if c == "CL" else 22), yy + 1), txt, font=F(10),
               fill=INK)

    # ALSO, 3 columns
    cols = [ALSO[0:13], ALSO[13:26], ALSO[26:37]]
    colx = [340, 566, 792]
    for ci, (items, cx) in enumerate(zip(cols, colx)):
        for j, (n, region, text, cert) in enumerate(items):
            yy = 718 + j * 17
            chip(d, cx, yy, cert, cert_color(cert), size=9)
            nx = cx + (26 if cert == "CL" else 22)
            nf = F(10, bold=True)
            d.text((nx, yy + 1), f"{n}.", font=nf, fill=NAVY)
            tx = nx + d.textlength(f"{n}. ", font=nf)
            tf = F(10)
            maxw = cx + 220 - tx
            s = text
            while s and d.textlength(s, font=tf) > maxw:
                s = s.rsplit(" ", 1)[0]
            if s != text:
                s = s.rstrip(",;") + "…"
            d.text((tx, yy + 1), s, font=tf, fill=INK)

    # DATE CHECK
    y0, y1 = 948, 1010
    d.rectangle([8, y0, W - 8, y1], outline=RED, width=2)
    d.rectangle([8, y0, 128, y1], fill=RED)
    d.text((16, y0 + 12), "DATE", font=F(14, bold=True), fill=(255, 255, 255))
    d.text((16, y0 + 30), "CHECK", font=F(14, bold=True), fill=(255, 255, 255))
    d.text((138, y0 + 8),
           "LEFT OUT — happened other days. Mon 24 Nov: PIF Tower drone, 11 hurt · Huawei guilty 10 of 12 · Kospi +6% on Huang return",
           font=F(11), fill=INK)
    d.text((138, y0 + 24),
           "Tue 24 Nov: Abrego Garcia flies out of US · Steelers bench Rodgers · Naeem Abu Nahel killed, Gaza · Mon 23 Nov: Huang reinstated as Nvidia CEO",
           font=F(11), fill=INK)
    d.text((138, y0 + 42), "Compiled after Wednesday ended in UTC · Pictures drawn in code, not photos",
           font=F(10, italic=True), fill=GREY)

    # Footer
    d.text((8, 1014), "Sources: Reuters · AP · BBC · CNN · Xinhua · Korea Exchange · PM Australia",
           font=F(9), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw(img)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.png")
    img.save(path, optimize=True)
    print("wrote", path, img.size, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()
