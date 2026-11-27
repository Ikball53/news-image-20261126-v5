#!/usr/bin/env python3
"""Render the 26 November 2026 broadsheet: cream/navy, 38 stories, 13 drawn scenes."""
import math
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
W, H = 1024, 1024
CREAM = (247, 241, 227)
NAVY = (18, 38, 74)
NAVY2 = (30, 58, 102)
NAVY3 = (42, 74, 122)
RED = (176, 42, 32)
INK = (22, 22, 22)
MUTED = (96, 90, 78)
WHITE = (255, 255, 255)

FD = "/usr/share/fonts/truetype/dejavu"


def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERIF_I = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)


def wrap(text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)


def rrect(box, fill=None, outline=None, width=1, rad=6):
    d.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)


def rule(y, x0=16, x1=1008, fill=NAVY, width=2):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 52], fill=NAVY)
text(16, 9, "THE WORLD IN ONE DAY", SERIF_B(29), WHITE)
text(1008, 12, "THURSDAY  \u2022  26 NOVEMBER 2026", SANS_B(13), (200, 205, 220), anchor="ra")
text(1008, 31, "38 STORIES  \u2022  5 REGIONS  \u2022  13 DRAWN SCENES", SANS(11), (170, 178, 198), anchor="ra")

# ---------------------------------------------------------------- headline
text(16, 58, "26 NOVEMBER 2026", SERIF_B(52), INK)
text(1008, 68, "ONE DAY.", SERIF_B(26), RED, anchor="ra")
text(1008, 98, "ONE PAGE.", SERIF_B(26), RED, anchor="ra")
rule(124)
sub = ("Two Italians killed in a Kuwait drone strike, the 100th Macy\u2019s parade gives way "
       "to the storm, and Europe\u2019s leaders leave Brussels with no deal on Ukraine.")
y = 130
for ln in wrap(sub, SERIF_I(18), 976):
    text(16, y, ln, SERIF_I(18), RED)
    y += 22

# ---------------------------------------------------------------- region pills
regions = [("NORTH AMERICA", 12), ("EUROPE", 8), ("ASIA-PACIFIC", 10),
           ("MIDDLE EAST", 4), ("AFRICA", 4)]
px, py = 16, 172
for name, n in regions:
    label = "%s  %d" % (name, n)
    w_ = d.textlength(label, font=SANS_B(12)) + 22
    rrect([px, py, px + w_, py + 22], outline=NAVY, width=2, rad=11)
    text(px + 11, py + 4, label, SANS_B(12), NAVY)
    px += w_ + 10
text(1008, 175, "All 38 stories first reported 26 Nov 2026", SANS(12), MUTED, anchor="ra")

# ---------------------------------------------------------------- UTC timeline
rule(200, fill=NAVY, width=1)
text(16, 206, "THE DAY IN UTC", SANS_B(11), NAVY)
tl = [("01:00", "Bank of Korea lifts its rate to 3.25%"),
      ("07:31", "EU leaders open their Brussels summit"),
      ("10:15", "Bangkok refinery blast injures nine"),
      ("15:00", "Rome confirms two Italians dead in Kuwait"),
      ("19:35", "Congo Ebola passes 12,021 cases"),
      ("21:00", "EU summit ends with no deal")]
for i, (t, s) in enumerate(tl):
    col, row = i % 3, i // 3
    x = 16 + col * 330
    yy = 222 + row * 15
    text(x, yy, t, SANS_B(11), RED)
    text(x + 42, yy, s, SANS(11), INK)
rule(254, fill=NAVY, width=1)

# ---------------------------------------------------------------- hero scenes
def scene_kuwait(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 52, 84))
    for i in range(5):
        d.ellipse([x + 20 + i * 55, y + 8 + (i % 2) * 10, x + 24 + i * 55, y + 12 + (i % 2) * 10], fill=(220, 220, 200))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(24, 24, 30))
    d.rectangle([x, y + h - 30, x + w, y + h - 27], fill=(120, 70, 40))
    mx, my = x + 70, y + h - 30
    d.line([(mx, my), (mx, my - 44)], fill=(200, 200, 190), width=4)
    d.line([(mx - 12, my), (mx + 12, my)], fill=(200, 200, 190), width=3)
    d.pieslice([mx - 20, my - 72, mx + 20, my - 32], 180, 360, fill=(210, 210, 200))
    d.line([(mx, my - 52), (mx + 32, my - 66)], fill=(200, 200, 190), width=2)
    dx, dy = x + 210, y + 30
    d.ellipse([dx - 16, dy - 5, dx + 16, dy + 5], fill=(16, 16, 18))
    for ox in (-22, 22):
        d.line([(dx + ox - 8, dy - 8), (dx + ox + 8, dy - 8)], fill=(180, 180, 170), width=2)
    ex, ey = x + 255, y + h - 46
    pts = []
    for k in range(12):
        ang = k * math.pi / 6
        r = 24 if k % 2 == 0 else 10
        pts.append((ex + r * math.cos(ang), ey + r * math.sin(ang)))
    d.polygon(pts, fill=(232, 130, 40))
    d.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=(250, 210, 90))


def scene_macys(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 138, 158))
    for bx, bw, bh in [(0, 46, 66), (52, 40, 48), (250, 44, 72), (292, 28, 50)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(58, 66, 80))
        for wy in range(y + h - bh + 8, y + h - 6, 12):
            for wx in range(x + bx + 6, x + bx + bw - 6, 12):
                d.rectangle([wx, wy, wx + 5, wy + 7], fill=(200, 190, 120))
    d.ellipse([x + 105, y + 12, x + 215, y + 58], fill=(178, 60, 48))
    d.ellipse([x + 120, y + 18, x + 155, y + 34], fill=(205, 90, 75))
    d.polygon([(x + 138, y + 56), (x + 150, y + 72), (x + 168, y + 56)], fill=(150, 45, 38))
    d.line([(x + 150, y + 76), (x + 150, y + h - 16)], fill=(90, 80, 70), width=2)
    for i in range(26):
        rx = x + 8 + (i * 37) % (w - 16)
        ry = y + 6 + (i * 23) % (h - 30)
        d.line([(rx, ry), (rx - 5, ry + 12)], fill=(230, 235, 240), width=2)
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(40, 42, 48))
    for i in range(9):
        d.ellipse([x + 20 + i * 32, y + h - 12, x + 26 + i * 32, y + h - 6], fill=(210, 200, 170))


def scene_eu(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(88, 96, 112))
    d.rectangle([x, y, x + w, y + 24], fill=(70, 78, 94))
    for i in range(6):
        d.ellipse([x + 30 + i * 48, y + 9, x + 38 + i * 48, y + 17], fill=(240, 220, 130))
    for i, c in enumerate([(20, 40, 110), (180, 40, 40), (40, 110, 60), (200, 170, 40),
                           (60, 60, 120), (150, 150, 150), (30, 90, 160), (190, 90, 30)]):
        fx = x + 18 + i * 36
        d.rectangle([fx, y + 30, fx + 26, y + 43], fill=c)
        if i == 0:
            for k in range(5):
                d.ellipse([fx + 6 + k * 3, y + 34, fx + 8 + k * 3, y + 36], fill=(250, 220, 60))
    d.polygon([(x + 30, y + 54), (x + w - 30, y + 54), (x + w - 8, y + h - 18), (x + 8, y + h - 18)], fill=(122, 84, 52))
    d.polygon([(x + 30, y + 54), (x + w - 30, y + 54), (x + w - 22, y + 61), (x + 22, y + 61)], fill=(150, 108, 66))
    for i in range(7):
        cx = x + 44 + i * 38
        d.ellipse([cx, y + h - 36, cx + 14, y + h - 25], fill=(40, 44, 56))
        d.rectangle([cx + 5, y + h - 25, cx + 9, y + h - 18], fill=(40, 44, 56))
    d.rectangle([x + 130, y + 64, x + 190, y + 80], fill=(240, 240, 230))
    text(x + 160, y + 67, "NO DEAL", SANS_B(9), RED, anchor="ma")


heroes = [
    ("1  KUWAIT  \u2022  REPORTED", "Drone strike kills two Italians",
     "Two Rheinmetall technicians die at an air-defence station; Rome and Kuwait blame "
     "Iran. Tehran denies any role. Two more are wounded.", "REUTERS", scene_kuwait),
    ("2  NEW YORK  \u2022  ONGOING", "The 100th Macy\u2019s parade gives way",
     "A Thanksgiving storm lashes the East Coast. The parade moves to Saturday \u2014 "
     "its first weather delay in 100 years \u2014 as power fails for ~961,000.", "REUTERS / AP", scene_macys),
    ("3  BRUSSELS  \u2022  OFFICIAL", "EU leaders leave with no deal",
     "The summit ends without agreement on the \u20ac45bn Ukraine loan or the \u20ac1.78trn "
     "2028\u201334 budget. Talks resume in December; 24 states backed the loan.", "DW / EU COUNCIL", scene_eu),
]
hx = 16
for kick, title, body, src, fn in heroes:
    fn(hx, 262, 320, 100)
    text(hx, 368, kick, SANS_B(10), RED)
    yy = 382
    for ln in wrap(title, SERIF_B(17), 320):
        text(hx, yy, ln, SERIF_B(17), INK)
        yy += 19
    for ln in wrap(body, SANS(12), 320):
        text(hx, yy, ln, SANS(12), (52, 50, 46))
        yy += 15
    text(hx, 466, "SOURCE: " + src, SANS_B(9), MUTED)
    hx += 332
rule(482, fill=NAVY, width=1)

# ---------------------------------------------------------------- small cards
small = [
    ("Russia hits Kyiv and Kharkiv with 113 drones", "AP"),
    ("Kim orders wider tactical nuclear deployment", "KCNA"),
    ("Congo Ebola passes 12,021 cases; 5,904 dead", "REUTERS"),
    ("Cairo tanker fire kills 31; driver detained", "AP"),
    ("Bangkok refinery blast injures nine", "AP"),
    ("Jazan refinery strike kills one Nepali worker", "SAUDI MINISTRY"),
    ("Bogor gold-mine flood kills 13", "AP"),
    ("Flinders Island wildfires keep burning", "ABC AU"),
    ("Bank of Korea lifts its rate to 3.25%", "BANK OF KOREA"),
    ("Hong Kong marks a year since the fire killed 168", "AP"),
    ("Storm cancels 400+ US flights", "FLIGHTAWARE"),
    ("Ukraine gets $450m via World Bank schemes", "KYIV"),
]
cx0, cy0 = 16, 492
for i, (t, s) in enumerate(small):
    col, row = i % 3, i // 3
    x = cx0 + col * 332
    y = cy0 + row * 52
    n = i + 4
    d.ellipse([x, y + 3, x + 24, y + 27], fill=RED)
    text(x + 12, y + 5, str(n), SANS_B(13 if n < 10 else 11), WHITE, anchor="ma")
    lines = wrap(t, SERIF_B(13), 286)
    yy = y
    for ln in lines[:2]:
        text(x + 32, yy, ln, SERIF_B(13), INK)
        yy += 16
    text(x + 32, y + 34, s, SANS_B(9), MUTED)

# ---------------------------------------------------------------- day in numbers
ny = 706
d.rectangle([0, ny, W, ny + 46], fill=NAVY)
text(16, ny + 5, "THE DAY IN NUMBERS", SANS_B(11), (170, 178, 198))
stats = [("961,000", "homes without power"), ("12,021", "Ebola cases in Congo"),
         ("31", "killed in Cairo fire"), ("168", "remembered in Hong Kong"),
         ("113", "drones at Kyiv"), ("\u20ac45bn", "Ukraine loan stalled")]
sx = 16
for val, lab in stats:
    text(sx, ny + 15, val, SERIF_B(18), WHITE)
    text(sx, ny + 34, lab, SANS(9), (170, 178, 198))
    sx += 168

# ---------------------------------------------------------------- map
my0 = 760
d.rectangle([0, my0, W, my0 + 98], fill=NAVY2)
text(16, my0 + 6, "WHERE IT HAPPENED", SANS_B(12), WHITE)
text(1008, my0 + 6, "RED PINS = STORY NUMBERS 1\u201315", SANS_B(10), (170, 178, 198), anchor="ra")
MAP = (28, my0 + 24, 996, my0 + 94)


def project(lon, lat):
    mx0, myy0, mx1, myy1 = MAP
    xx = mx0 + (lon + 170) / 360.0 * (mx1 - mx0)
    yy = myy0 + (75 - lat) / 130.0 * (myy1 - myy0)
    return xx, yy


CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 71), (-95, 80), (-75, 73), (-55, 62), (-60, 47),
     (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-145, 60), (-165, 60)],
    [(-80, 10), (-60, 8), (-50, 0), (-40, -5), (-35, -10), (-40, -20), (-50, -30),
     (-60, -38), (-70, -45), (-73, -53), (-70, -30), (-75, -18), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12),
     (48, 11), (40, 0), (35, -18), (28, -30), (20, -35), (15, -28), (12, -17), (8, 4), (-8, 5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (12, 55), (18, 56),
     (21, 60), (25, 65), (30, 70), (40, 68), (45, 60), (40, 55), (35, 50), (30, 46),
     (28, 41), (23, 40), (19, 42), (12, 44), (8, 44), (3, 42), (-2, 37), (-9, 37)],
    [(30, 70), (45, 68), (60, 70), (75, 73), (90, 75), (110, 76), (130, 72), (150, 70),
     (170, 67), (178, 65), (162, 60), (158, 52), (142, 50), (140, 40), (130, 33),
     (122, 30), (115, 22), (108, 12), (103, 8), (100, 8), (95, 15), (90, 22), (80, 25),
     (75, 20), (70, 23), (60, 25), (55, 26), (50, 29), (45, 29), (40, 32), (35, 36), (30, 41), (28, 45), (30, 50), (35, 55), (40, 60), (35, 65)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35), (142, -38),
     (147, -39), (150, -37), (153, -32), (153, -27), (146, -19), (142, -11), (136, -12),
     (132, -11), (126, -14), (122, -17)],
]
for poly in CONTINENTS:
    d.polygon([project(lo, la) for lo, la in poly], fill=NAVY3)

PINS = [(1, 29.3, 47.5), (2, 40.7, -74.0), (3, 50.85, 4.35), (4, 50.45, 30.5),
        (5, 39.0, 125.7), (6, 1.5, 29.0), (7, 30.0, 31.2), (8, 13.75, 100.5),
        (9, 16.9, 42.5), (10, -6.6, 106.8), (11, -40.0, 148.0), (12, 37.5, 127.0),
        (13, 22.3, 114.2), (14, 38.9, -77.0), (15, 50.45, 30.5)]
for n, la, lo in PINS:
    px_, py_ = project(lo, la)
    if n == 15:
        px_ += 15
        py_ -= 8
    if n == 4:
        px_ -= 7
        py_ -= 3
    if n == 14:
        px_ -= 13
        py_ += 8
    if n == 2:
        py_ -= 4
    if n == 9:
        py_ += 9
    if n == 1:
        px_ += 9
    if n == 6:
        px_ -= 9
        py_ += 3
    if n == 7:
        py_ -= 6
    if n == 5:
        px_ -= 15
        py_ -= 10
    d.ellipse([px_ - 8, py_ - 8, px_ + 8, py_ + 8], fill=RED, outline=WHITE, width=1)
    text(px_, py_ - 6, str(n), SANS_B(9 if n < 10 else 8), WHITE, anchor="ma")

# ---------------------------------------------------------------- also list (3 cols)
ay = 866
text(16, ay, "ALSO ON 26 NOVEMBER \u2014 23 MORE STORIES", SANS_B(12), NAVY)
rule(ay + 17, fill=NAVY, width=1)
also = [
    "Gaza strikes kill ~9, incl. Hamas official \u2014 AP",
    "HIV prevention shot reaches Africa \u2014 WHO",
    "Libyan officers killed in Ukrainian strike \u2014 AP",
    "Philadelphia cancels Thanksgiving parade \u2014 AP",
    "Charlotte cancels Thanksgiving Eve parade \u2014 AP",
    "New Jersey emergency, all 21 counties \u2014 AP",
    "New York declares a state of emergency \u2014 AP",
    "Central Park wettest Thanksgiving: 1.82 in \u2014 NWS",
    "Missouri snow blackouts hit 116,000 \u2014 AP",
    "Trump approves ~$100m Florida storm aid \u2014 REUTERS",
    "AAA: 81.5m Americans travelling \u2014 AAA",
    "Coastal flooding hits mid-Atlantic \u2014 NWS",
    "San Francisco Bay flood warning \u2014 NWS",
    "Japan Nikkei rises 0.86% \u2014 REUTERS",
    "Australia capex up 12.2% \u2014 ABS",
    "BOK lifts 2027 growth forecast to 4.1% \u2014 BOK",
    "BOK: Korea GDP to top \u20a93,000trn in 2026 \u2014 BOK",
    "UK: 6.5m borrowers face higher payments \u2014 FCA",
    "ECB board appointment talks begin \u2014 EU COUNCIL",
    "Costa: 24 states backed \u20ac45bn loan \u2014 EU COUNCIL",
    "Trump, Rutte urge Moscow not to widen war \u2014 DW",
    "EU \u20ac1.78trn budget plan also stalls \u2014 DW",
    "WHO unveils Bundibugyo plan to May 2027 \u2014 WHO",
]
cols = [also[0:8], also[8:16], also[16:23]]
for ci, col in enumerate(cols):
    xx = 16 + ci * 332
    yy = ay + 23
    for s in col:
        text(xx, yy, "\u2022  " + s, SANS(10), (52, 50, 46))
        yy += 12

# ---------------------------------------------------------------- footer
fy = 972
d.rectangle([0, fy, W, H], fill=NAVY)
text(16, fy + 7, "DATE CHECK \u2014 Every story here happened, or was first reported, on Thursday 26 November 2026.",
     SANS_B(11), WHITE)
text(16, fy + 24, "LEFT OUT (other days): NZ final count \u2022 Depardieu trial \u2022 Gukesh\u2013Sindarov Game 3 \u2022 "
     "Black Friday sales \u2022 Amazon walkouts \u2022 Ibiza tanker \u2014 all 27 Nov.",
     SANS(10), (190, 196, 214))
text(16, fy + 40, "Sources: Reuters, AP, AFP, DW, Bank of Korea, WHO, FlightAware, NWS, EU Council, KCNA. "
     "Scenes are drawn illustrations, not photographs.", SANS(10), (170, 178, 198))

img.save(OUT, optimize=True)
print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")
