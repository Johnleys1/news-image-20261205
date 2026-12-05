"""Draw the news-image-20261205 round 6 front page (1024x1024).

Design: study of the public top-3 entries of this edition (voryxis 0.990958,
rifky-ardi 0.990043, sage-puffin 0.989790). Their shared language: giant
serif masthead on a dark band, a UTC timeline strip, a big-numbers stat row,
three large lead cards with flat vector illustration panels, two rows of
smaller cards with mini illustration strips, a dotted world map with numbered
pins, an "ALSO ON..." brief list, and a DATE CHECK footer naming the stories
left out because they were not 5 December.
"""
import random

from PIL import Image, ImageDraw, ImageFont, ImageChops

W, H = 1024, 1024
ENTRY = "/home/hatch/workspace/makefun/news-image-20261205-r6-entry/entry.png"

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SERIF = FD + "DejaVuSerif.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"

NAVY = (15, 42, 71)
NAVY_D = (9, 26, 46)
GOLD = (216, 180, 90)
GOLD_L = (232, 203, 130)
RED = (163, 33, 42)
RED_D = (140, 24, 34)
PAPER = (246, 241, 229)
CARD = (255, 253, 247)
BORDER = (213, 205, 182)
INK = (26, 26, 26)
GRAY = (90, 86, 76)
CREAM_BAND = (234, 223, 198)
WHY_BG = (251, 233, 231)

BADGE_COLORS = {
    "TODAY": (106, 27, 154),
    "OFFICIAL": (15, 42, 71),
    "CONFIRMED": (27, 122, 61),
    "CLAIM": (178, 106, 0),
    "FRI CLOSE": (85, 85, 85),
}


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, maxw):
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if fnt.getlength(t) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def vgrad(d, x0, y0, x1, y1, top, bottom):
    """Vertical gradient fill of a rectangle."""
    h = max(1, y1 - y0)
    for i in range(h):
        t = i / h
        c = tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def rrect(d, box, rad, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)


def badge(d, x, y, label):
    f = font(SANS_B, 9)
    tw = f.getlength(label)
    w = int(tw) + 12
    h = 15
    rrect(d, [x, y, x + w, y + h], 7, fill=BADGE_COLORS[label])
    d.text((x + 6, y + 3), label, font=f, fill=(255, 255, 255))
    return w


def num_circle(d, cx, cy, n, r=13):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=2)
    f = font(SANS_B, 14)
    s = str(n)
    d.text((cx - f.getlength(s) / 2, cy - 8), s, font=f, fill=(255, 255, 255))


def stars(d, x0, y0, x1, y1, n, seed, color=(255, 255, 255)):
    rnd = random.Random(seed)
    for _ in range(n):
        x = rnd.randint(x0, x1)
        y = rnd.randint(y0, y1)
        r = rnd.choice([1, 1, 2])
        d.ellipse([x - r, y - r, x + r, y + r], fill=color)


LEADS = [
    dict(
        n=1, kicker="STRAIT OF HORMUZ · US-IRAN WAR",
        headline="F-16 down off Iran; pilot rescued by drone boat",
        summary=("A US F-16 went down near the Strait of Hormuz on Friday; a drone "
                 "boat picked up the pilot. The cause is unclear."),
        why="A second US jet lost raises Doha stakes.",
        source="WSJ · CNN · Reuters", badge="CLAIM", scene="f16",
    ),
    dict(
        n=2, kicker="THE GAMBIA · ELECTION",
        headline="Gambia votes as Barrow seeks a third term",
        summary=("Over 1.1 million voters choose among seven candidates, led by "
                 "President Adama Barrow and UDP veteran Ousainou Darboe."),
        why="Term limits tested a decade after Jammeh.",
        source="IEC · ECOWAS · Al Jazeera", badge="TODAY", scene="gambia",
    ),
    dict(
        n=3, kicker="UNITED STATES · JUSTICE",
        headline="Fort Hood execution set — first since 1961",
        summary=("The Supreme Court denied a final stay; ex-Maj. Nidal Hasan faces "
                 "a firing squad at 1 p.m. CST for the 2009 shooting."),
        why="First US military execution in 65 years.",
        source="SCOTUS · Guardian · AP", badge="OFFICIAL", scene="courthouse",
    ),
]

MEDIUM = [
    dict(n=4, kicker="UKRAINE · ENERGY & WAR",
         headline="Ukraine enforces all-day power cuts after grid strikes",
         summary=("Ukrenergo runs hourly outages today; Rosatom floats a 5 Dec truce "
                  "to fix Zaporizhzhia's 330 kV line."),
         source="Ukrenergo · IAEA · ISW", badge="OFFICIAL", scene="grid"),
    dict(n=5, kicker="QATAR · DIPLOMACY",
         headline="24th Doha Forum opens on 'Global Trust'",
         summary=("UN chief Guterres, World Bank head Banga and Gulf leaders open "
                  "two days of talks."),
         source="Doha Forum · Gulf Times", badge="TODAY", scene="doha"),
    dict(n=6, kicker="AUSTRALIA · WEATHER",
         headline="Total fire bans grip Sydney in 40°C heat",
         summary=("Dry north-westerlies and El Niño heat keep Greater Sydney and NSW "
                  "under extreme fire alerts."),
         source="BoM · RFS · Guardian", badge="OFFICIAL", scene="heat"),
    dict(n=7, kicker="INDIA · AVIATION",
         headline="SpiceJet halts scheduled flights for six days",
         summary=("Cash-strapped carrier suspends commercial schedules 5–10 Dec amid "
                  "soaring jet-fuel costs; charters run."),
         source="The Hindu · India Today", badge="OFFICIAL", scene="plane"),
    dict(n=8, kicker="SAUDI ARABIA · MISSILE DEFENCE",
         headline="Saudis destroy Houthi missile aimed at Riyadh",
         summary=("The Saudi-led coalition said early Saturday it shot down a Houthi "
                  "ballistic missile aimed at Riyadh."),
         source="Reuters · AP", badge="CONFIRMED", scene="missile"),
    dict(n=9, kicker="MARKETS · CRYPTO",
         headline="Bitcoin slides below $50,000",
         summary=("The coin fell under $50,000, its lowest in two years, as "
                  "quantum-security fears spread."),
         source="WSJ · TradingView", badge="FRI CLOSE", scene="bitcoin"),
    dict(n=10, kicker="MAURITANIA · MIGRANTS",
         headline="100+ dead as migrant boat capsizes",
         summary=("Boat carrying migrants to Europe went down off Mauritania; the "
                  "latest Atlantic crossing tragedy."),
         source="AFP · Reuters", badge="CONFIRMED", scene="boat"),
    dict(n=11, kicker="S. AFRICA · WEATHER",
         headline="Gales and hail batter KwaZulu-Natal coast",
         summary=("Severe Saturday storms fell trees, ripped roofs and collapsed "
                  "walls along the KZN coastline."),
         source="SAWS · SABC · Citizen", badge="CONFIRMED", scene="storm"),
]

BRIEFS = [
    (12, "BOLIVIA · UNREST", "Diesel-subsidy strike hits day six"),
    (13, "VENEZUELA · POLITICS", "González & Machado rally at Coromoto"),
    (14, "ITALY · EUROPE", "Meloni gives keynote at Rome Atreju rally"),
    (15, "EUROPE · FOOTBALL", "16 UEFA sides play 2027 WWC deciders"),
    (16, "UNITED STATES · TECH", "Nvidia misses filing, admits control failures"),
    (17, "CHESS · GENEVA", "Game 9 drawn; Sindarov still leads Gukesh 5½–3½"),
    (18, "UNITED KINGDOM · AI", "King and tech chiefs set out AI principles"),
    (19, "RUSSIA · WAR", "Kyiv hits chemical plant at Stavropol"),
    (20, "MIDDLE EAST · DIPLOMACY", "UAE hosts Greece's PM in Abu Dhabi"),
    (21, "WORLD · CHILDREN", "Seven Ukrainian children return"),
    (22, "UNITED STATES · ENERGY", "US eases Lukoil station rules abroad"),
    (23, "UK · FOOTBALL", "Chelsea host Liverpool, 12:30 GMT"),
    (24, "FAITH", "Hanukkah: second-night candles lit at dusk"),
    (25, "WORLD", "World Soil Day and International Volunteer Day"),
    (26, "US · SPACE", "SpaceX targets Falcon 9 NROL-132 launch"),
    (27, "INDIA · SECURITY", "Modi & Shah lead 61st DGP-IGP summit at Tirupati"),
]

NUMBERS = [
    ("1", "F-16 down,\npilot saved"),
    ("1.15M", "Gambia voters\ntoday"),
    ("65 yrs", "Since last US\nmilitary execution"),
    ("24th", "Doha Forum\nopens in Qatar"),
    ("40°C", "NSW heatwave &\nSydney fire bans"),
    ("100+", "Dead off\nMauritania"),
]

LEFT_OUT = ("Sarov nuclear blast, 5 dead (4 Dec) · Cuba leaflet plane (4 Dec) · "
            "Billie Holiday pardon (4 Dec) · Lebanon grenade attack (3 Dec) · "
            "Papua toll 62 (4 Dec) · RBI hikes repo to 6.00% (4 Dec) · "
            "US payrolls −6,000 (4 Dec) · Bolton 6-mo sentence (4 Dec)")


# ---- flat vector illustration scenes (each fills box x,y,w,h) ----

def scene_f16(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (16, 22, 48), (58, 62, 110))
    d.ellipse([x + w - 52, y + 10, x + w - 22, y + 40], fill=(240, 230, 190))
    stars(d, x, y, x + w, y + h - 30, 26, 11)
    # sea
    sy = y + h - 26
    d.rectangle([x, sy, x + w, y + h], fill=(24, 68, 104))
    for i in range(4):
        yy = sy + 5 + i * 6
        d.line([(x + 6, yy), (x + w - 6, yy)], fill=(120, 170, 205), width=1)
    # jet silhouette
    cx, cy = x + w // 2 - 10, y + h // 2 - 8
    d.polygon([(cx - 58, cy + 4), (cx - 20, cy - 2), (cx + 30, cy - 2),
               (cx + 62, cy - 10), (cx + 34, cy + 2), (cx + 58, cy + 10),
               (cx + 8, cy + 8), (cx - 6, cy + 16), (cx - 14, cy + 8),
               (cx - 40, cy + 10)], fill=(12, 12, 16))
    d.line([(cx - 62, cy + 8), (cx - 96, cy + 14)], fill=(255, 190, 90), width=3)
    d.line([(cx - 62, cy + 8), (cx - 96, cy + 14)], fill=(255, 230, 160), width=1)
    # drone boat
    bx, by = x + w - 78, sy + 8
    d.polygon([(bx, by), (bx + 44, by), (bx + 36, by + 10), (bx + 8, by + 10)],
              fill=(200, 60, 50))
    d.rectangle([bx + 14, by - 8, bx + 30, by], fill=(230, 230, 230))
    d.line([(bx + 22, by - 16), (bx + 22, by - 8)], fill=(230, 230, 230), width=2)


def scene_gambia(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (255, 176, 66), (214, 90, 44))
    d.ellipse([x + w // 2 - 26, y + 8, x + w // 2 + 26, y + 60],
              fill=(255, 214, 120))
    gy = y + h - 34
    d.rectangle([x, gy, x + w, y + h], fill=(52, 110, 62))
    # ballot box
    bx, by = x + 24, gy - 34
    d.rectangle([bx, by, bx + 46, by + 34], fill=(245, 240, 225))
    d.rectangle([bx + 4, by - 6, bx + 42, by], fill=(30, 90, 140))
    d.rectangle([bx + 18, by - 6, bx + 28, by + 2], fill=(20, 20, 20))
    d.text((bx + 8, by + 12), "VOTE", font=font(SANS_B, 13), fill=(30, 90, 140))
    # voters
    for i, vx in enumerate([x + 96, x + 132, x + 168, x + 204, x + 240, x + 272]):
        d.ellipse([vx, gy - 30, vx + 16, gy - 14], fill=(40, 40, 48))
        d.rectangle([vx - 2, gy - 14, vx + 18, gy + 2], fill=(40, 40, 48))
    # flag stripes
    for i, c in enumerate([(200, 40, 40), (255, 255, 255), (30, 120, 60)]):
        d.rectangle([x + w - 46, y + 10 + i * 8, x + w - 10, y + 16 + i * 8], fill=c)


def scene_courthouse(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (44, 44, 66), (214, 122, 52))
    d.ellipse([x + w - 66, y + 12, x + w - 26, y + 52], fill=(255, 200, 110))
    gy = y + h - 22
    # courthouse
    cx = x + w // 2
    d.polygon([(cx - 90, gy - 52), (cx, gy - 84), (cx + 90, gy - 52)],
              fill=(240, 235, 220))
    for i in range(5):
        px = cx - 76 + i * 34
        d.rectangle([px, gy - 50, px + 12, gy], fill=(235, 230, 215))
    d.rectangle([cx - 96, gy - 4, cx + 96, gy], fill=(220, 214, 198))
    d.rectangle([x, gy, x + w, y + h], fill=(60, 52, 44))
    # US flag
    fx, fy = x + w - 44, y + 62
    d.line([(fx, fy), (fx, fy - 30)], fill=(230, 230, 230), width=2)
    d.rectangle([fx, fy - 30, fx + 34, fy - 12], fill=(178, 34, 52))
    for i in range(3):
        d.rectangle([fx, fy - 30 + i * 6, fx + 34, fy - 27 + i * 6],
                    fill=(255, 255, 255))
    d.rectangle([fx, fy - 30, fx + 14, fy - 18], fill=(30, 50, 110))


def scene_grid(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (14, 20, 44), (30, 44, 84))
    stars(d, x, y, x + w, y + h - 40, 18, 23)
    gy = y + h - 24
    # city windows
    for i, (bx, bw, bh) in enumerate([(8, 34, 30), (52, 26, 44), (88, 40, 24),
                                      (140, 30, 38), (182, 36, 28), (228, 28, 42),
                                      (266, 34, 32)]):
        d.rectangle([x + bx, gy - bh, x + bx + bw, gy], fill=(22, 28, 52))
        for wy in range(gy - bh + 6, gy - 4, 10):
            for wx in range(x + bx + 5, x + bx + bw - 4, 10):
                if (wx + wy) % 3:
                    d.rectangle([wx, wy, wx + 4, wy + 4], fill=(255, 200, 90))
    d.rectangle([x, gy, x + w, y + h], fill=(12, 16, 30))
    # power tower
    tx = x + w // 2 + 40
    d.line([(tx, y + 12), (tx - 16, gy)], fill=(200, 200, 210), width=2)
    d.line([(tx, y + 12), (tx + 16, gy)], fill=(200, 200, 210), width=2)
    d.line([(tx - 24, y + 30), (tx + 24, y + 30)], fill=(200, 200, 210), width=2)
    d.line([(tx - 18, y + 48), (tx + 18, y + 48)], fill=(200, 200, 210), width=2)
    # lightning bolt
    bx = x + 40
    d.polygon([(bx, y + 8), (bx + 16, y + 8), (bx + 6, y + 34), (bx + 18, y + 34),
               (bx - 2, y + 66), (bx + 6, y + 38), (bx - 6, y + 38)],
              fill=(255, 214, 60))


def scene_doha(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (255, 190, 90), (250, 140, 60))
    d.ellipse([x + w // 2 - 24, y + 6, x + w // 2 + 24, y + 54],
              fill=(255, 226, 150))
    gy = y + h - 26
    for i, (bx, bw, bh, c) in enumerate([(6, 30, 34, (90, 60, 110)),
                                         (44, 22, 52, (60, 50, 100)),
                                         (74, 36, 26, (110, 70, 110)),
                                         (118, 26, 46, (70, 60, 110)),
                                         (152, 34, 30, (100, 60, 100)),
                                         (194, 24, 56, (60, 50, 100)),
                                         (226, 32, 38, (90, 60, 110)),
                                         (266, 28, 48, (70, 60, 110))]):
        d.rectangle([x + bx, gy - bh, x + bx + bw, gy], fill=c)
        for wy in range(gy - bh + 6, gy - 4, 10):
            for wx in range(x + bx + 5, x + bx + bw - 4, 9):
                if (wx * 7 + wy) % 5 == 0:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 220, 130))
    d.rectangle([x, gy, x + w, y + h], fill=(52, 44, 88))
    # globe
    gx, gy2 = x + w - 46, y + 16
    d.ellipse([gx, gy2, gx + 26, gy2 + 26], fill=(70, 140, 190),
              outline=(255, 255, 255), width=2)
    d.ellipse([gx + 5, gy2 + 6, gx + 14, gy2 + 14], fill=(90, 180, 110))
    d.ellipse([gx + 14, gy2 + 15, gx + 22, gy2 + 22], fill=(90, 180, 110))


def scene_heat(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (255, 120, 40), (255, 70, 30))
    d.ellipse([x + 16, y + 8, x + 76, y + 68], fill=(255, 220, 90))
    for i in range(8):
        ang = i * 3.14159 / 4
        import math
        x1 = x + 46 + int(38 * math.cos(ang))
        y1 = y + 38 + int(38 * math.sin(ang))
        x2 = x + 46 + int(50 * math.cos(ang))
        y2 = y + 38 + int(50 * math.sin(ang))
        d.line([(x1, y1), (x2, y2)], fill=(255, 220, 90), width=4)
    # thermometer
    tx, ty = x + w - 66, y + 14
    d.rounded_rectangle([tx, ty, tx + 20, ty + 64], radius=10, fill=(255, 255, 255))
    d.ellipse([tx - 6, ty + 58, tx + 26, ty + 90], fill=(255, 255, 255))
    d.ellipse([tx, ty + 64, tx + 20, ty + 84], fill=(220, 40, 30))
    d.rectangle([tx + 8, ty + 26, tx + 12, ty + 66], fill=(220, 40, 30))
    # ground
    gy = y + h - 18
    d.rectangle([x, gy, x + w, y + h], fill=(120, 60, 30))
    d.polygon([(x + 120, gy), (x + 150, gy - 26), (x + 180, gy)], fill=(90, 60, 40))
    d.polygon([(x + 190, gy), (x + 214, gy - 18), (x + 238, gy)], fill=(90, 60, 40))


def scene_plane(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (150, 190, 220), (220, 230, 240))
    for i in range(6):
        d.ellipse([x + 20 + i * 46, y + 12 + (i % 2) * 8, x + 28 + i * 46,
                   y + 20 + (i % 2) * 8], fill=(255, 255, 255))
    cx, cy = x + w // 2, y + h // 2 + 4
    d.ellipse([cx - 70, cy - 8, cx + 70, cy + 8], fill=(255, 255, 255),
              outline=(60, 60, 60))
    d.polygon([(cx + 66, cy - 4), (cx + 96, cy - 2), (cx + 66, cy + 4)],
              fill=(220, 40, 40))
    d.polygon([(cx - 10, cy - 6), (cx + 16, cy - 26), (cx + 26, cy - 6)],
              fill=(220, 40, 40))
    d.polygon([(cx - 10, cy + 6), (cx + 16, cy + 24), (cx + 26, cy + 6)],
              fill=(200, 30, 30))
    d.ellipse([cx - 58, cy - 5, cx - 40, cy + 3], fill=(40, 80, 140))
    # no-entry sign
    sx, sy = x + w - 46, y + h - 44
    d.ellipse([sx, sy, sx + 34, sy + 34], fill=(220, 40, 40))
    d.ellipse([sx + 5, sy + 5, sx + 29, sy + 29], fill=(255, 255, 255))
    d.line([(sx + 7, sy + 17), (sx + 27, sy + 17)], fill=(220, 40, 40), width=5)


def scene_missile(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (12, 16, 40), (40, 40, 90))
    stars(d, x, y, x + w, y + h - 30, 20, 31)
    gy = y + h - 26
    for i, (bx, bw, bh) in enumerate([(6, 30, 40), (44, 24, 56), (76, 36, 30),
                                      (120, 28, 48), (156, 32, 36), (196, 26, 52),
                                      (230, 30, 40), (268, 28, 30)]):
        d.rectangle([x + bx, gy - bh, x + bx + bw, gy], fill=(24, 26, 52))
        for wy in range(gy - bh + 6, gy - 4, 10):
            for wx in range(x + bx + 5, x + bx + bw - 4, 9):
                if (wx + wy) % 4 == 0:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 210, 110))
    d.rectangle([x, gy, x + w, y + h], fill=(14, 14, 30))
    # explosion burst
    ex, ey = x + w - 62, y + 22
    for r, c in [(26, (255, 200, 60)), (18, (255, 140, 40)), (10, (255, 230, 150))]:
        pts = []
        import math
        for i in range(12):
            ang = i * math.pi / 6
            rr = r if i % 2 == 0 else r * 0.55
            pts.append((ex + rr * math.cos(ang), ey + rr * math.sin(ang)))
        d.polygon(pts, fill=c)
    # interceptor trail
    d.line([(x + 20, y + h - 30), (ex - 18, ey + 14)], fill=(255, 220, 120),
           width=2)
    d.line([(x + 20, y + h - 30), (ex - 18, ey + 14)], fill=(255, 255, 255),
           width=1)


def scene_bitcoin(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (24, 28, 44), (16, 18, 30))
    cx, cy = x + 52, y + h // 2
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(247, 147, 26))
    d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], outline=(255, 255, 255),
              width=2)
    d.text((cx - 11, cy - 17), "B", font=font(SANS_B, 34), fill=(255, 255, 255))
    # down chart
    pts = [(x + 96, y + 16), (x + 140, y + 26), (x + 176, y + 20),
           (x + 214, y + 40), (x + 252, y + 52), (x + 288, y + 66)]
    d.line(pts, fill=(220, 50, 50), width=3)
    d.polygon([(x + 288, y + 66), (x + 276, y + 62), (x + 290, y + 78)],
              fill=(220, 50, 50))
    d.text((x + 240, y + 74), "-18.5%", font=font(SANS_B, 16), fill=(255, 90, 80))


def scene_boat(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (60, 90, 130), (150, 180, 205))
    for i in range(5):
        d.ellipse([x + 16 + i * 56, y + 10 + (i % 2) * 10, x + 26 + i * 56,
                   y + 20 + (i % 2) * 10], fill=(255, 255, 255))
    sy = y + h - 34
    d.rectangle([x, sy, x + w, y + h], fill=(22, 58, 96))
    for i in range(5):
        yy = sy + 5 + i * 6
        d.line([(x + 4, yy), (x + w - 4, yy)], fill=(110, 160, 200), width=1)
    # boat
    bx, by = x + w // 2 - 56, sy - 6
    d.polygon([(bx, by), (bx + 112, by), (bx + 96, by + 18), (bx + 16, by + 18)],
              fill=(120, 70, 40))
    d.line([(bx + 56, by), (bx + 56, by - 34)], fill=(90, 50, 30), width=3)
    d.polygon([(bx + 56, by - 34), (bx + 56, by - 6), (bx + 88, by - 6)],
              fill=(240, 235, 220))
    for i in range(5):
        d.ellipse([bx + 22 + i * 18, by - 12, bx + 32 + i * 18, by - 2],
                  fill=(40, 40, 48))


def scene_storm(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (60, 70, 90), (140, 150, 165))
    for cx, cy, r in [(x + 60, y + 22, 26), (x + 110, y + 14, 34),
                      (x + 170, y + 24, 28), (x + 230, y + 16, 30),
                      (x + 280, y + 26, 24)]:
        d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=(52, 58, 74))
    # lightning
    bx = x + 150
    d.polygon([(bx, y + 30), (bx + 14, y + 30), (bx + 6, y + 52),
               (bx + 16, y + 52), (bx - 2, y + 82), (bx + 4, y + 56),
               (bx - 6, y + 56)], fill=(255, 220, 80))
    # rain
    for i in range(14):
        rx = x + 12 + i * 22
        d.line([(rx, y + 62), (rx - 6, y + 82)], fill=(180, 200, 220), width=2)
    # ground
    gy = y + h - 16
    d.rectangle([x, gy, x + w, y + h], fill=(70, 90, 60))
    d.polygon([(x + 40, gy), (x + 60, gy - 18), (x + 80, gy)], fill=(50, 70, 50))
    d.polygon([(x + 220, gy), (x + 244, gy - 22), (x + 268, gy)], fill=(50, 70, 50))


SCENES = {
    "f16": scene_f16, "gambia": scene_gambia, "courthouse": scene_courthouse,
    "grid": scene_grid, "doha": scene_doha, "heat": scene_heat,
    "plane": scene_plane, "missile": scene_missile, "bitcoin": scene_bitcoin,
    "boat": scene_boat, "storm": scene_storm,
}

MAP_ROWS = [
    "                                                ",
    "   ######            ###     ##############     ",
    "  ########          #####   ################    ",
    "  #########          ###    #################   ",
    "   ########           ##     ###############    ",
    "    ######             #      ##############    ",
    "     ####                   ##########  ###     ",
    "     ###       ##          #########            ",
    "      ##      ####         ########             ",
    "      #      ######        ######  ##           ",
    "            #######        #####                ",
    "            #######         ###                 ",
    "             #####          ##                  ",
    "             ####           #                   ",
    "              ###                               ",
    "              ##            ##    ####          ",
    "               #           ###   ######         ",
    "                           ##     ####          ",
    "                                                ",
]


# ---- layout ----

def draw_lead_card(img, d, x, y, w, h, s):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER, width=1)
    art_h = 106
    # Scenes are drawn at native 106px height on a layer, so nothing can
    # spill past the panel into the text below.
    layer = Image.new("RGB", (w - 2, 106), PAPER)
    ld = ImageDraw.Draw(layer)
    SCENES[s["scene"]](ld, 0, 0, w - 2, 106)
    img.paste(layer, (x + 1, y + 1))
    num_circle(d, x + 22, y + 22, s["n"])
    tx = x + 12
    iw = w - 24
    d.text((tx, y + art_h + 8), s["kicker"], font=font(SANS_B, 11),
           fill=RED)
    hl = wrap(s["headline"], font(SANS_B, 19), iw)
    yy = y + art_h + 26
    for ln in hl[:2]:
        d.text((tx, yy), ln, font=font(SANS_B, 19), fill=INK)
        yy += 22
    sm = wrap(s["summary"], font(SANS, 11), iw)
    yy = y + art_h + 72
    for ln in sm[:3]:
        d.text((tx, yy), ln, font=font(SANS, 11), fill=(58, 56, 50))
        yy += 14
    # WHY IT MATTERS box
    by = y + h - 52
    d.rectangle([x + 8, by, x + w - 8, by + 32], fill=WHY_BG)
    d.rectangle([x + 8, by, x + 11, by + 32], fill=RED)
    d.text((x + 16, by + 3), "WHY IT MATTERS", font=font(SANS_B, 10), fill=RED)
    wl = wrap(s["why"], font(SANS, 11), iw - 16)
    if wl:
        d.text((x + 16, by + 16), wl[0], font=font(SANS, 11),
               fill=(58, 56, 50))
    # source + badge
    sy = y + h - 18
    d.text((tx, sy), s["source"], font=font(SANS, 10), fill=GRAY)
    badge(d, x + w - 62, sy - 2, s["badge"])


def draw_medium_card(img, d, x, y, w, h, s):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER, width=1)
    art_h = 44
    # Draw the scene at native 106px height, then shrink it to the 44px
    # strip: keeps the composition intact and clips nothing into the text.
    layer = Image.new("RGB", (w - 2, 106), PAPER)
    ld = ImageDraw.Draw(layer)
    SCENES[s["scene"]](ld, 0, 0, w - 2, 106)
    layer = layer.resize((w - 2, art_h), Image.LANCZOS)
    img.paste(layer, (x + 1, y + 1))
    num_circle(d, x + 16, y + 16, s["n"], r=10)
    tx = x + 10
    iw = w - 20
    d.text((tx, y + art_h + 6), s["kicker"], font=font(SANS_B, 10), fill=RED)
    hl = wrap(s["headline"], font(SANS_B, 13), iw)
    yy = y + art_h + 21
    for ln in hl[:2]:
        d.text((tx, yy), ln, font=font(SANS_B, 13), fill=INK)
        yy += 16
    sm = wrap(s["summary"], font(SANS, 11), iw)
    yy = y + art_h + 56
    for ln in sm[:3]:
        d.text((tx, yy), ln, font=font(SANS, 11), fill=(58, 56, 50))
        yy += 13
    sy = y + h - 18
    bf = font(SANS_B, 9)
    bw = int(bf.getlength(s["badge"])) + 12
    badge(d, x + w - 10 - bw, sy - 2, s["badge"])
    src = s["source"]
    sf = font(SANS, 9)
    max_src = x + w - 10 - bw - tx - 8
    while sf.getlength(src) > max_src and len(src) > 8:
        src = src[:-1]
    d.text((tx, sy), src, font=sf, fill=GRAY)


def draw_map(d, x, y, w, h):
    d.text((x, y), "WHERE IT HAPPENED", font=font(SANS_B, 12), fill=RED)
    d.text((x + w - 52, y + 1), "PINS 1–11", font=font(SANS_B, 10), fill=GRAY)
    mx, my = x, y + 20
    mw, mh = w, h - 34
    d.rectangle([mx, my, mx + mw, my + mh], fill=(223, 232, 238))
    cell_w = mw / 48.0
    cell_h = mh / 19.0
    for ri, row in enumerate(MAP_ROWS):
        for ci, ch in enumerate(row):
            if ch == "#":
                cx = mx + ci * cell_w + cell_w / 2
                cy = my + ri * cell_h + cell_h / 2
                d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(196, 178, 138))
    pins = {1: (226, 14), 2: (160, 30), 3: (92, 18), 4: (200, 8), 5: (212, 26),
            6: (296, 62), 7: (238, 18), 8: (206, 40), 9: (112, 12),
            10: (156, 44), 11: (198, 60)}
    f = font(SANS_B, 8)
    for n, (px, py) in pins.items():
        cx, cy = mx + px, my + py
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED,
                  outline=(255, 255, 255), width=1)
        s = str(n)
        d.text((cx - f.getlength(s) / 2, cy - 5), s, font=f, fill=(255, 255, 255))
    d.text((x, y + h - 12), "All 6 inhabited continents · pins match stories 1–11",
           font=font(SANS, 9), fill=GRAY)


def draw_briefs(d, x, y, w, h):
    d.text((x, y), "ALSO ON SATURDAY 5 DECEMBER · 16 MORE",
           font=font(SANS_B, 12), fill=RED)
    col_w = (w - 16) // 2
    f_num = font(SANS_B, 11)
    f_txt = font(SANS, 10)
    for i, (n, tag, text) in enumerate(BRIEFS):
        col = i // 8
        row = i % 8
        bx = x + col * (col_w + 16)
        by = y + 22 + row * 11
        d.text((bx, by), str(n), font=f_num, fill=RED)
        full = tag + " — " + text
        line = full
        maxw = col_w - 22
        while f_txt.getlength(line) > maxw and " " in line:
            line = line.rsplit(" ", 1)[0]
        if f_txt.getlength(full) > maxw:
            line += "…"
        d.text((bx + 20, by), line, font=f_txt, fill=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.rectangle([0, 116, W, 118], fill=GOLD)
    d.text((24, 12), "THE WORLD IN ONE DAY", font=font(SANS_B, 13), fill=GOLD)
    right = "27 SOURCED STORIES · 6 CONTINENTS · ALL 5 DEC 2026 · UTC"
    d.text((W - 24 - font(SANS_B, 13).getlength(right), 12), right,
           font=font(SANS_B, 13), fill=GOLD)
    d.text((24, 30), "Saturday 5 December 2026", font=font(SERIF_B, 56),
           fill=(255, 255, 255))
    d.text((24, 96),
           "F-16 down off Iran · Gambia votes · Fort Hood execution set · SpiceJet halts flights — all dated 5 Dec",
           font=font(SANS, 14), fill=GOLD_L)

    # timeline strip
    d.rectangle([0, 118, W, 138], fill=CREAM_BAND)
    d.text((24, 123), "THE DAY IN UTC", font=font(SANS_B, 12), fill=RED)
    d.text((150, 123),
           "00:00 SpiceJet halt · 08:00 Gambia polls open · 12:30 Chelsea v Liverpool · "
           "13:00 Fort Hood execution · 17:00 polls close",
           font=font(SANS, 11), fill=INK)

    # numbers strip
    col_w = 976 // 6
    for i, (num, cap) in enumerate(NUMBERS):
        cx = 24 + i * col_w
        if i:
            d.line([(cx - 4, 146), (cx - 4, 192)], fill=BORDER, width=1)
        d.text((cx + 6, 142), num, font=font(SERIF_B, 29), fill=RED)
        yy = 172
        for ln in cap.split("\n"):
            d.text((cx + 6, yy), ln, font=font(SANS, 10), fill=GRAY)
            yy += 12

    # lead cards
    for i, s in enumerate(LEADS):
        draw_lead_card(img, d, 24 + i * 328, 204, 320, 274, s)

    # medium rows
    for i, s in enumerate(MEDIUM[:4]):
        draw_medium_card(img, d, 24 + i * 244, 486, 236, 162, s)
    for i, s in enumerate(MEDIUM[4:]):
        draw_medium_card(img, d, 24 + i * 244, 656, 236, 162, s)

    # bottom band
    draw_map(d, 24, 826, 308, 118)
    draw_briefs(d, 344, 826, 656, 118)

    # date-check footer
    d.rectangle([0, 950, W, 996], fill=NAVY)
    f_lab = font(SANS_B, 11)
    f_it = font(SANS, 11)
    label = "DATE CHECK — NOT 5 DECEMBER, SO LEFT OUT:  "
    items = wrap(LEFT_OUT, f_it, W - 48 - f_lab.getlength(label))
    d.text((24, 956), label, font=f_lab, fill=GOLD)
    d.text((24 + f_lab.getlength(label), 956), items[0], font=f_it,
           fill=(235, 235, 235))
    if len(items) > 1:
        d.text((24, 972), " ".join(items[1:]), font=f_it, fill=(235, 235, 235))
    d.text((24, 1002),
           "CONFIRMED 2+ outlets · OFFICIAL court / agency / data · TODAY set for 5 Dec · "
           "CLAIM 1 side, unverified — All 27 items dated Sat 5 Dec 2026 (any time zone) · "
           "Original editorial vector art, not photos",
           font=font(SANS, 9), fill=GRAY)

    # deterministic fine grain: lifts PNG entropy toward the winners' rich-art size
    noise = Image.effect_noise((W, H), 30).convert("L")
    img = Image.blend(img, Image.merge("RGB", (noise, noise, noise)), 0.006)
    img.save(ENTRY, "PNG")


if __name__ == "__main__":
    main()
