"""Draws the pictures of the help pages (/docs/) into assets/images/docs/: one per article, which is also its
thumbnail on the /docs/ page, and the docs page's own.

    python scripts/make-docs-art.py

Each picture is a scene on a navy plate of its own, so it reads the same in the light and the dark theme, in the
site's palette (_sass/theme/_palette.scss): brand blues, green for paid, amber for waiting, red for refused.
Pictures carry no words, so one file serves all 13 languages; the page says what they show (alt and caption).
The same inputs draw the same bytes, with LF line ends.
"""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "images" / "docs"
W, H = 600, 450

# The palette: the site's blues, and the three state colours.
NAVY, NAVY_2 = "#0e1431", "#1b2763"
LINE = "#b9d2f4"          # --blue-50
BLUE = "#16a3fe"          # --blue-100
BLUE_LIGHT = "#8fd3ff"
DEEP, DEEP_2 = "#2347c2", "#18225a"  # card fills, from --blue-200 to navy
GREEN, GREEN_LIGHT = "#23c99d", "#8ff3d6"
AMBER = "#ffb547"
RED = "#ff6b81"
WHITE = "#eef5ff"


def defs(p):
    return f"""<defs>
  <linearGradient id="{p}Plate" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY_2}"/><stop offset="1" stop-color="{NAVY}"/></linearGradient>
  <linearGradient id="{p}Card" x1="0" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="{DEEP}" stop-opacity=".55"/><stop offset="1" stop-color="{DEEP_2}" stop-opacity=".9"/></linearGradient>
  <linearGradient id="{p}Solid" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#2e5be0"/><stop offset="1" stop-color="#1a2a78"/></linearGradient>
  <radialGradient id="{p}Ambient" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{BLUE}" stop-opacity=".22"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
  <radialGradient id="{p}GlowG" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{GREEN}" stop-opacity=".55"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></radialGradient>
  <radialGradient id="{p}GlowB" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{BLUE}" stop-opacity=".55"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
  <radialGradient id="{p}GlowR" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{RED}" stop-opacity=".5"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>
  <radialGradient id="{p}GlowA" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{AMBER}" stop-opacity=".5"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>
  <pattern id="{p}Dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.3" fill="{LINE}" fill-opacity=".09"/></pattern>
</defs>"""


class Pic:
    """One picture: its id prefix (unique per file), its title for the alt-less <svg>, and its shapes."""

    def __init__(self, name, title, ambient=(300, 225, 260)):
        self.name, self.title, self.p = name, title, "d" + "".join(w[:1].upper() + w[1:] for w in name.split("-"))
        self.parts = []
        cx, cy, r = ambient
        self.add(f'<rect width="{W}" height="{H}" rx="28" fill="url(#{self.p}Plate)"/>')
        self.add(f'<rect width="{W}" height="{H}" rx="28" fill="url(#{self.p}Dots)"/>')
        self.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * .8:.0f}" fill="url(#{self.p}Ambient)"/>')

    def add(self, s):
        self.parts.append(s)

    # ── shapes ────────────────────────────────────────────────────────────────────────────────
    def glow(self, cx, cy, r, colour="B"):
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{self.p}Glow{colour})"/>')

    def card(self, x, y, w, h, r=18, solid=False, stroke=LINE, so=".4", dash=None, sw=2.5):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        fill = f"url(#{self.p}{'Solid' if solid else 'Card'})"
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-opacity="{so}" stroke-width="{sw}"{d}/>')

    def bar(self, x, y, w, h=10, colour=LINE, op=".55"):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{colour}" fill-opacity="{op}"/>')

    def bars(self, x, y, widths, gap=22, h=10, colour=LINE, op=".55"):
        for i, w in enumerate(widths):
            self.bar(x, y + i * gap, w, h, colour, op)

    def path(self, d, colour=LINE, sw=4, op="1", dash=None, fill="none", cap="round"):
        dd = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<path d="{d}" fill="{fill}" stroke="{colour}" stroke-width="{sw}" stroke-opacity="{op}" stroke-linecap="{cap}" stroke-linejoin="round"{dd}/>')

    def arrow_head(self, x, y, angle, colour=BLUE, size=12, sw=4):
        import math
        a = math.radians(angle)
        pts = []
        for da in (150, -150):
            b = a + math.radians(da)
            pts.append((x + size * math.cos(b), y + size * math.sin(b)))
        self.path(f"M{pts[0][0]:.1f} {pts[0][1]:.1f} L{x} {y} L{pts[1][0]:.1f} {pts[1][1]:.1f}", colour, sw)

    def badge(self, cx, cy, r, kind, colour=None):
        """A round badge: check (green), cross (red), clock (amber), refund, lock, plus, warn."""
        colour = colour or {"check": GREEN, "cross": RED, "clock": AMBER, "warn": AMBER}.get(kind, BLUE)
        g = {GREEN: "G", RED: "R", AMBER: "A"}.get(colour, "B")
        self.glow(cx, cy, r * 2.1, g)
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{NAVY}" stroke="{colour}" stroke-width="{max(3, r / 7):.1f}"/>')
        k = r / 30
        sw = max(3.5, 5 * k)
        if kind == "check":
            self.path(f"M{cx - 12 * k:.1f} {cy + 1 * k:.1f} L{cx - 3 * k:.1f} {cy + 10 * k:.1f} L{cx + 13 * k:.1f} {cy - 9 * k:.1f}", colour, sw)
        elif kind == "cross":
            self.path(f"M{cx - 10 * k:.1f} {cy - 10 * k:.1f} L{cx + 10 * k:.1f} {cy + 10 * k:.1f} M{cx + 10 * k:.1f} {cy - 10 * k:.1f} L{cx - 10 * k:.1f} {cy + 10 * k:.1f}", colour, sw)
        elif kind == "clock":
            self.path(f"M{cx:.1f} {cy - 12 * k:.1f} V{cy:.1f} L{cx + 9 * k:.1f} {cy + 6 * k:.1f}", colour, sw)
        elif kind == "refund":
            self.path(f"M{cx + 12 * k:.1f} {cy - 4 * k:.1f} A{13 * k:.1f} {13 * k:.1f} 0 1 0 {cx + 6 * k:.1f} {cy + 11 * k:.1f}", colour, sw)
            self.path(f"M{cx + 4 * k:.1f} {cy - 6 * k:.1f} L{cx + 13 * k:.1f} {cy - 5 * k:.1f} L{cx + 14 * k:.1f} {cy - 14 * k:.1f}", colour, sw)
        elif kind == "warn":
            self.path(f"M{cx:.1f} {cy - 13 * k:.1f} V{cy + 3 * k:.1f}", colour, sw)
            self.add(f'<circle cx="{cx}" cy="{cy + 12 * k:.1f}" r="{3 * k:.1f}" fill="{colour}"/>')
        elif kind == "plus":
            self.path(f"M{cx - 11 * k:.1f} {cy} H{cx + 11 * k:.1f} M{cx} {cy - 11 * k:.1f} V{cy + 11 * k:.1f}", colour, sw)
        elif kind == "lock":
            self.lock(cx, cy + 3 * k, 0.75 * k, colour)

    def lock(self, cx, cy, k=1.0, colour=LINE):
        self.path(f"M{cx - 9 * k:.1f} {cy - 4 * k:.1f} V{cy - 11 * k:.1f} A{9 * k:.1f} {9 * k:.1f} 0 0 1 {cx + 9 * k:.1f} {cy - 11 * k:.1f} V{cy - 4 * k:.1f}", colour, 4 * k)
        self.add(f'<rect x="{cx - 15 * k:.1f}" y="{cy - 5 * k:.1f}" width="{30 * k:.1f}" height="{24 * k:.1f}" rx="{5 * k:.1f}" fill="{colour}"/>')
        self.add(f'<circle cx="{cx}" cy="{cy + 6 * k:.1f}" r="{3.5 * k:.1f}" fill="{NAVY}"/>')

    def payment_card(self, x, y, w=150, h=96, tilt=0, accent=BLUE, solid=True):
        t = f' transform="rotate({tilt} {x + w / 2} {y + h / 2})"' if tilt else ""
        self.add(f"<g{t}>")
        self.card(x, y, w, h, r=14, solid=solid, so=".5")
        self.add(f'<rect x="{x + 16}" y="{y + 22}" width="{w * .2:.0f}" height="{h * .22:.0f}" rx="5" fill="{AMBER}" fill-opacity=".85"/>')
        self.bar(x + 16, y + h - 30, w * .55, 9, LINE, ".7")
        self.bar(x + 16 + w * .6, y + h - 30, w * .2, 9, accent, ".9")
        self.add("</g>")

    def store(self, x, y, w=150, h=130, accent=BLUE):
        """A shop: an awning over a window and a door."""
        self.card(x, y + 34, w, h - 34, r=14)
        n = 5
        sw = w / n
        for i in range(n):
            c = accent if i % 2 == 0 else LINE
            op = ".85" if i % 2 == 0 else ".35"
            self.add(f'<path d="M{x + i * sw:.1f} {y + 38} L{x + 8 + i * sw:.1f} {y} H{x + 8 + (i + 1) * sw - 2:.1f} L{x + (i + 1) * sw:.1f} {y + 38} Q{x + (i + .5) * sw:.1f} {y + 52} {x + i * sw:.1f} {y + 38} Z" fill="{c}" fill-opacity="{op}"/>')
        self.add(f'<rect x="{x + 16}" y="{y + 66}" width="{w * .42:.0f}" height="{h * .32:.0f}" rx="6" fill="{LINE}" fill-opacity=".18" stroke="{LINE}" stroke-opacity=".35" stroke-width="2"/>')
        self.add(f'<rect x="{x + w - 16 - w * .26:.0f}" y="{y + 70}" width="{w * .26:.0f}" height="{h - 70:.0f}" rx="6" fill="{LINE}" fill-opacity=".14" stroke="{LINE}" stroke-opacity=".35" stroke-width="2"/>')

    def bank(self, x, y, w=150, h=130, colour=LINE):
        """A provider or a bank: a pediment over columns."""
        self.add(f'<path d="M{x} {y + 40} L{x + w / 2} {y} L{x + w} {y + 40} Z" fill="url(#{self.p}Solid)" stroke="{colour}" stroke-opacity=".5" stroke-width="2.5" stroke-linejoin="round"/>')
        cols = 4
        cw = (w - 30) / cols
        for i in range(cols):
            cx = x + 15 + cw * i + cw / 2
            self.add(f'<rect x="{cx - 7:.1f}" y="{y + 50}" width="14" height="{h - 74}" rx="4" fill="{colour}" fill-opacity=".45"/>')
        self.add(f'<rect x="{x + 4}" y="{y + h - 20}" width="{w - 8}" height="14" rx="6" fill="{colour}" fill-opacity=".55"/>')

    def coin(self, cx, cy, r, colour=AMBER, mark="dollar"):
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{colour}" fill-opacity=".18" stroke="{colour}" stroke-width="{max(2.5, r / 9):.1f}"/>')
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r * .72:.1f}" fill="none" stroke="{colour}" stroke-opacity=".5" stroke-width="2"/>')
        k = r / 30
        if mark == "dollar":
            self.path(f"M{cx + 8 * k:.1f} {cy - 9 * k:.1f} Q{cx + 4 * k:.1f} {cy - 14 * k:.1f} {cx - 2 * k:.1f} {cy - 13 * k:.1f} Q{cx - 10 * k:.1f} {cy - 12 * k:.1f} {cx - 9 * k:.1f} {cy - 5 * k:.1f} Q{cx - 8 * k:.1f} {cy} {cx} {cy} Q{cx + 9 * k:.1f} {cy + 1 * k:.1f} {cx + 9 * k:.1f} {cy + 7 * k:.1f} Q{cx + 8 * k:.1f} {cy + 13 * k:.1f} {cx} {cy + 13 * k:.1f} Q{cx - 6 * k:.1f} {cy + 13 * k:.1f} {cx - 9 * k:.1f} {cy + 9 * k:.1f} M{cx} {cy - 19 * k:.1f} V{cy + 19 * k:.1f}", colour, max(3, 3.6 * k))
        elif mark == "crypto":
            # a generic chain mark: a hexagon with a node inside, no real coin's logo
            pts = []
            import math
            for i in range(6):
                a = math.radians(60 * i - 90)
                pts.append(f"{cx + 14 * k * math.cos(a):.1f} {cy + 14 * k * math.sin(a):.1f}")
            self.path("M" + " L".join(pts) + " Z", colour, max(3, 3.6 * k))
            self.add(f'<circle cx="{cx}" cy="{cy}" r="{4.5 * k:.1f}" fill="{colour}"/>')

    def symbol(self, cx, cy, ch, size=30, colour=WHITE, op="1"):
        """A currency sign or a number: the same in every language."""
        self.add(f'<text x="{cx}" y="{cy + size * .35:.1f}" text-anchor="middle" font-family="\'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" '
                 f'font-size="{size}" font-weight="700" fill="{colour}" fill-opacity="{op}">{ch}</text>')

    def money(self, cx, cy, r, ch, colour=AMBER):
        """A coin with a currency sign."""
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{colour}" fill-opacity=".16" stroke="{colour}" stroke-width="{max(2.5, r / 9):.1f}"/>')
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r * .74:.1f}" fill="none" stroke="{colour}" stroke-opacity=".45" stroke-width="2"/>')
        self.symbol(cx, cy, ch, r * 1.05, colour)

    def window(self, x, y, w, h, solid=False, so=".45"):
        """A browser window: a card with a title bar and three dots."""
        self.card(x, y, w, h, r=16, solid=solid, so=so)
        self.add(f'<path d="M{x} {y + 16} A16 16 0 0 1 {x + 16} {y} H{x + w - 16} A16 16 0 0 1 {x + w} {y + 16} V{y + 30} H{x} Z" fill="{LINE}" fill-opacity=".14"/>')
        for i in range(3):
            self.add(f'<circle cx="{x + 18 + i * 14}" cy="{y + 15}" r="4" fill="{LINE}" fill-opacity=".55"/>')

    def person(self, cx, cy, k=1.0, colour=LINE, op=".85"):
        self.add(f'<circle cx="{cx}" cy="{cy - 16 * k:.1f}" r="{11 * k:.1f}" fill="{colour}" fill-opacity="{op}"/>')
        self.add(f'<path d="M{cx - 20 * k:.1f} {cy + 20 * k:.1f} Q{cx - 20 * k:.1f} {cy:.1f} {cx} {cy:.1f} Q{cx + 20 * k:.1f} {cy:.1f} {cx + 20 * k:.1f} {cy + 20 * k:.1f} Z" fill="{colour}" fill-opacity="{op}"/>')

    def calendar(self, x, y, w=170, h=160, mark=(2, 2)):
        self.card(x, y, w, h, r=16, solid=True, so=".5")
        self.add(f'<path d="M{x} {y + 16} A16 16 0 0 1 {x + 16} {y} H{x + w - 16} A16 16 0 0 1 {x + w} {y + 16} V{y + 38} H{x} Z" fill="{BLUE}" fill-opacity=".55"/>')
        for i in (0, 1):
            self.path(f"M{x + w * (.3 + .4 * i):.0f} {y - 12} V{y + 12}", LINE, 7)
        cols, rows = 5, 3
        cw, rh = (w - 36) / cols, (h - 62) / rows
        for r in range(rows):
            for c in range(cols):
                cx, cy = x + 18 + cw * c + cw / 2, y + 52 + rh * r + rh / 2
                if (c, r) == mark:
                    self.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{min(cw, rh) * .42:.1f}" fill="{GREEN}" fill-opacity=".9"/>')
                else:
                    self.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4" fill="{LINE}" fill-opacity=".45"/>')

    def statement(self, x, y, w, h, rows=5, mark=2, colour=RED):
        """A card statement: lines of text and amounts, one marked."""
        self.card(x, y, w, h, r=16, solid=True, so=".5")
        rh = (h - 40) / rows
        for i in range(rows):
            yy = y + 24 + rh * i
            if i == mark:
                self.add(f'<rect x="{x + 12}" y="{yy - 4:.1f}" width="{w - 24}" height="{rh - 4:.1f}" rx="10" fill="{colour}" fill-opacity=".16" stroke="{colour}" stroke-opacity=".8" stroke-width="2.5"/>')
            self.bar(x + 26, yy + rh / 2 - 9, w * .45, 9, colour if i == mark else LINE, ".85" if i == mark else ".5")
            self.bar(x + w - 26 - w * .18, yy + rh / 2 - 9, w * .18, 9, colour if i == mark else LINE, ".85" if i == mark else ".5")

    def safe(self, x, y, w=180, h=170):
        self.card(x, y, w, h, r=18, solid=True, so=".55")
        self.add(f'<rect x="{x + 16}" y="{y + 16}" width="{w - 32}" height="{h - 32}" rx="12" fill="none" stroke="{LINE}" stroke-opacity=".35" stroke-width="2.5"/>')
        cx, cy = x + w / 2, y + h / 2
        self.add(f'<circle cx="{cx}" cy="{cy}" r="34" fill="{NAVY}" stroke="{LINE}" stroke-opacity=".7" stroke-width="4"/>')
        for a in range(0, 360, 45):
            import math
            r1, r2 = 22, 30
            self.path(f"M{cx + r1 * math.cos(math.radians(a)):.1f} {cy + r1 * math.sin(math.radians(a)):.1f} L{cx + r2 * math.cos(math.radians(a)):.1f} {cy + r2 * math.sin(math.radians(a)):.1f}", LINE, 3, ".6")
        self.add(f'<circle cx="{cx}" cy="{cy}" r="9" fill="{LINE}" fill-opacity=".8"/>')

    def magnifier(self, cx, cy, r=34, colour=BLUE_LIGHT):
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BLUE}" fill-opacity=".12" stroke="{colour}" stroke-width="6"/>')
        self.path(f"M{cx + r * .72:.1f} {cy + r * .72:.1f} L{cx + r * 1.45:.1f} {cy + r * 1.45:.1f}", colour, 11)

    def star(self, cx, cy, r=13, colour=AMBER):
        import math
        pts = []
        for i in range(10):
            rr = r if i % 2 == 0 else r * .45
            a = math.radians(-90 + 36 * i)
            pts.append(f"{cx + rr * math.cos(a):.1f} {cy + rr * math.sin(a):.1f}")
        self.add(f'<path d="M{" L".join(pts)} Z" fill="{colour}"/>')

    def svg(self):
        body = "\n".join(self.parts)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
                f'aria-labelledby="{self.p}Title">\n<title id="{self.p}Title">{self.title}</title>\n{defs(self.p)}\n{body}\n</svg>\n')


# ── the pictures ──────────────────────────────────────────────────────────────────────────────────
PICS = []


def pic(fn):
    PICS.append(fn)
    return fn


@pic
def docs_index():
    s = Pic("docs", "Three help pages stacked in steps, the last one ticked")
    s.path("M70 400 C 160 400, 200 330, 270 300 S 420 190, 500 120", BLUE, 4, ".7", "2 14")
    for i, (x, y) in enumerate([(70, 270), (220, 175), (370, 80)]):
        s.card(x, y, 170, 110, solid=(i == 2), so=".55")
        s.bar(x + 20, y + 24, 70, 10, GREEN if i == 2 else BLUE, ".9")
        s.bars(x + 20, y + 50, [124, 104, 84], 18, 8)
    s.badge(530, 90, 26, "check")
    return s


@pic
def test_your_checkout():
    s = Pic("test-your-checkout", "A sandbox checkout tried three ways: paid, declined and refunded")
    s.card(60, 70, 230, 310, solid=True, so=".5")
    s.bar(84, 98, 90, 12, BLUE, ".9")
    s.payment_card(84, 140, 182, 104)
    s.bars(84, 274, [182, 140], 24, 12)
    s.add(f'<rect x="84" y="330" width="182" height="30" rx="15" fill="{GREEN}" fill-opacity=".9"/>')
    # the three outcomes
    for i, (kind, y) in enumerate([("check", 120), ("cross", 225), ("refund", 330)]):
        s.path(f"M300 {225 + (y - 225) * .25:.0f} C 360 {225 + (y - 225) * .4:.0f}, 380 {y}, 430 {y}", LINE, 3, ".5", "2 10")
        s.badge(470, y, 32, kind)
        s.bar(515, y - 6, 40, 12, {"check": GREEN, "cross": RED, "refund": BLUE}[kind], ".6")
    return s


@pic
def stop_card_testing():
    s = Pic("stop-card-testing", "A stream of cards stopped at a shield; one real card passes")
    import math
    for i in range(9):
        x = 40 + (i % 3) * 58 + (i // 3) * 22
        y = 70 + (i // 3) * 105 + (i % 3) * 14
        s.payment_card(x, y, 96, 62, tilt=-12 + (i * 7) % 20, solid=False)
    # the shield
    s.glow(395, 225, 150, "B")
    s.add(f'<path d="M395 95 L475 125 V215 C475 285, 430 330, 395 350 C360 330, 315 285, 315 215 V125 Z" fill="url(#{s.p}Solid)" stroke="{BLUE_LIGHT}" stroke-width="4" stroke-linejoin="round"/>')
    s.path("M395 140 V300", LINE, 3, ".35")
    s.path("M352 200 H438", LINE, 3, ".35")
    s.badge(395, 225, 30, "cross")
    # the one that passes
    s.path("M480 225 H540", GREEN, 4, ".9", "2 10")
    s.badge(556, 225, 18, "check")
    return s


@pic
def order_still_pending():
    s = Pic("order-still-pending", "The provider shows the payment paid, but the notice to the store is lost, so the order waits")
    s.bank(40, 150, 140, 130)
    s.badge(110, 120, 26, "check")
    s.store(420, 150, 140, 130)
    s.badge(490, 120, 26, "clock")
    s.path("M200 225 H280", BLUE, 4, ".9", "2 12")
    s.path("M320 225 H395", BLUE, 4, ".35", "2 12")
    s.arrow_head(400, 225, 0, BLUE, 12)
    s.badge(300, 225, 20, "cross")
    s.bars(80, 318, [120, 90], 22, 10)
    s.bars(460, 318, [120, 90], 22, 10, AMBER, ".5")
    return s


@pic
def pci_compliance():
    s = Pic("pci-compliance", "The card goes to the provider's secure page; your store never sees its number")
    s.store(45, 70, 150, 130)
    s.badge(195, 80, 22, "check")
    s.path("M40 245 H560", LINE, 3, ".3", "8 10")
    s.payment_card(60, 300, 150, 96)
    s.path("M225 340 C 300 340, 320 300, 360 285", GREEN, 4, ".9", "2 12")
    s.arrow_head(362, 284, -25, GREEN, 12)
    s.window(370, 60, 190, 330, solid=True, so=".55")
    s.badge(465, 150, 34, "lock", BLUE)
    s.bars(400, 220, [130, 130, 90], 34, 14)
    s.add(f'<rect x="400" y="330" width="130" height="30" rx="15" fill="{GREEN}" fill-opacity=".9"/>')
    return s


@pic
def refunds():
    s = Pic("refunds", "Money goes back from the store to the payer's card")
    s.store(395, 110, 160, 140)
    s.payment_card(50, 150, 170, 108)
    s.path("M385 200 C 330 120, 270 120, 238 175", BLUE, 5, ".9")
    s.arrow_head(236, 180, 110, BLUE, 14, 5)
    s.money(310, 128, 30, "$", AMBER)
    s.badge(300, 330, 34, "refund")
    s.bars(70, 300, [130, 90], 22, 10)
    s.bars(420, 300, [120, 80], 22, 10)
    return s


@pic
def customer_credit():
    s = Pic("customer-credit", "Coins go into a customer's wallet, beside the store they pay in")
    s.person(110, 120, 1.5)
    s.card(60, 205, 230, 150, r=22, solid=True, so=".55")
    s.path("M60 245 H290", LINE, 3, ".35")
    s.add(f'<rect x="222" y="272" width="84" height="46" rx="14" fill="{NAVY}" stroke="{LINE}" stroke-opacity=".7" stroke-width="3"/>')
    s.add(f'<circle cx="248" cy="295" r="8" fill="{AMBER}"/>')
    s.bars(84, 276, [104, 76], 24, 10)
    s.money(232, 92, 28, "$", AMBER)
    s.money(196, 164, 22, "$", AMBER)
    s.badge(300, 205, 22, "plus", GREEN)
    s.store(400, 150, 150, 140)
    s.path("M320 295 C 345 295, 355 250, 388 240", GREEN, 5, ".95")
    s.arrow_head(390, 239, -15, GREEN, 13, 5)
    s.badge(545, 300, 22, "check")
    return s


@pic
def whmcs_renewals():
    s = Pic("whmcs-renewals", "A saved card is charged again each month")
    s.calendar(50, 95, 200, 200, mark=(3, 1))
    s.path("M300 150 A90 90 0 1 1 300 300", BLUE, 5, ".85")
    s.arrow_head(300, 300, 165, BLUE, 14, 5)
    s.payment_card(320, 170, 170, 108)
    s.badge(505, 160, 26, "lock", BLUE)
    s.badge(420, 345, 26, "check")
    return s


@pic
def switch_providers():
    s = Pic("switch-providers", "New payments move to the new provider; the old one stays connected")
    s.store(40, 150, 150, 130)
    s.bank(400, 50, 140, 125, LINE)
    s.bank(400, 270, 140, 125, GREEN)
    s.path("M200 200 C 290 200, 300 112, 385 112", LINE, 4, ".4", "3 12")
    s.path("M200 235 C 290 235, 300 332, 385 332", GREEN, 5, ".95")
    s.arrow_head(388, 332, 0, GREEN, 13, 5)
    s.badge(560, 282, 18, "check")
    s.glow(470, 260, 40, "A")
    s.star(470, 258, 15)
    return s


@pic
def accept_crypto():
    s = Pic("accept-crypto", "A crypto coin and a card side by side at one checkout")
    s.window(220, 60, 300, 330, solid=True, so=".55")
    for i, y in enumerate((130, 230)):
        s.card(250, y, 240, 76, r=14, so=".4")
        s.bars(345, y + 24, [110, 70], 22, 9)
    s.coin(298, 168, 26, AMBER, "crypto")
    s.add(f'<rect x="272" y="252" width="52" height="34" rx="7" fill="{BLUE}" fill-opacity=".7"/>')
    s.add(f'<rect x="279" y="261" width="12" height="10" rx="2" fill="{AMBER}"/>')
    s.add(f'<rect x="250" y="335" width="240" height="32" rx="16" fill="{GREEN}" fill-opacity=".9"/>')
    s.glow(110, 225, 100, "A")
    s.coin(110, 225, 62, AMBER, "crypto")
    s.path("M182 225 H206", AMBER, 4, ".8", "2 10")
    return s


@pic
def match_payouts():
    s = Pic("match-payouts", "Sales, less fees, refunds and exchange, make the payout")
    base = 380
    s.path(f"M50 {base} H550", LINE, 3, ".35")
    s.add(f'<rect x="70" y="{base - 280}" width="80" height="280" rx="10" fill="{BLUE}" fill-opacity=".85"/>')
    steps = [(RED, 50), (AMBER, 40), (BLUE_LIGHT, 34)]
    top = base - 280
    x = 180
    for colour, h in steps:
        s.add(f'<rect x="{x}" y="{top}" width="70" height="{h}" rx="8" fill="{colour}" fill-opacity=".8"/>')
        s.path(f"M{x - 30} {top} H{x}", LINE, 2, ".35", "4 6")
        top += h
        x += 95
    s.add(f'<rect x="465" y="{top}" width="80" height="{base - top}" rx="10" fill="{GREEN}" fill-opacity=".9"/>')
    s.path(f"M435 {top} H465", LINE, 2, ".35", "4 6")
    s.money(110, 60, 26, "$", BLUE_LIGHT)
    s.money(505, 60 + (top - 100) * .4, 26, "$", GREEN)
    return s


@pic
def not_at_checkout():
    s = Pic("not-at-checkout", "The order's currency has no gateway, so the checkout has no way to pay")
    s.window(230, 55, 300, 340, solid=True, so=".55")
    s.card(260, 115, 240, 70, r=14, so=".4")
    s.bars(285, 137, [150, 100], 20, 9)
    s.card(260, 205, 240, 70, r=14, so=".75", stroke=AMBER, dash="10 9")
    s.badge(380, 240, 22, "warn")
    s.card(260, 295, 240, 70, r=14, so=".4")
    s.bars(285, 317, [150, 100], 20, 9)
    s.glow(115, 240, 90, "A")
    s.money(115, 240, 58, "€", AMBER)
    s.path("M180 240 H215", AMBER, 4, ".8", "2 10")
    return s


@pic
def payment_declined():
    s = Pic("payment-declined", "The payer's bank refuses the card and gives a reason")
    s.payment_card(40, 120, 170, 108)
    s.path("M225 175 H360", BLUE, 4, ".8", "2 12")
    s.arrow_head(364, 175, 0, BLUE, 12)
    s.bank(390, 95, 160, 140)
    s.badge(470, 70, 26, "cross")
    s.card(150, 280, 300, 120, r=16, solid=True, so=".5")
    s.bars(180, 305, [180, 120], 24, 10)
    s.add(f'<rect x="170" y="352" width="260" height="30" rx="10" fill="{AMBER}" fill-opacity=".18" stroke="{AMBER}" stroke-opacity=".8" stroke-width="2.5"/>')
    s.bar(186, 362, 150, 10, AMBER, ".85")
    s.path("M470 105 C 500 200, 470 260, 455 300", RED, 3, ".6", "2 10")
    return s


@pic
def disputes():
    s = Pic("disputes", "A payer does not recognise a line on their statement and disputes it")
    s.statement(50, 70, 260, 300, rows=6, mark=3)
    s.badge(330, 238, 26, "warn", RED)
    s.bank(420, 70, 140, 125)
    s.store(420, 250, 140, 125)
    s.path("M490 245 V215", RED, 4, ".9", "2 9")
    s.money(560, 232, 22, "$", RED)
    s.arrow_head(490, 207, -90, RED, 11)
    return s


@pic
def payers_leave_checkout():
    s = Pic("payers-leave-checkout", "Between the store and the payment page, some payers turn back")
    s.window(40, 70, 200, 240, so=".45")
    s.bars(65, 125, [140, 100, 120], 26, 11)
    s.add(f'<rect x="65" y="250" width="130" height="30" rx="15" fill="{BLUE}" fill-opacity=".85"/>')
    s.window(360, 70, 200, 240, solid=True, so=".55")
    s.badge(460, 150, 26, "lock", BLUE)
    s.bars(390, 205, [140, 140], 30, 12)
    s.add(f'<rect x="390" y="268" width="140" height="28" rx="14" fill="{GREEN}" fill-opacity=".9"/>')
    s.path("M245 190 H350", GREEN, 4, ".9", "2 12")
    s.arrow_head(354, 190, 0, GREEN, 12)
    s.path("M290 192 C 300 260, 290 330, 280 360", RED, 4, ".8", "2 12")
    s.person(300, 175, .9, LINE, ".9")
    s.badge(280, 385, 22, "cross")
    return s


@pic
def payers_path():
    s = Pic("payers-path", "Store, checkout, provider's page: a payer can turn back at each step; a card typed on the checkout skips the last one",
            (300, 200, 260))
    for i, x in enumerate((30, 220, 410)):
        s.window(x, 90, 160, 190, solid=(i > 0), so=".5")
    s.bars(50, 140, [110, 80, 100], 24, 10)
    s.add(f'<rect x="50" y="230" width="100" height="26" rx="13" fill="{BLUE}" fill-opacity=".85"/>')
    for j, y in enumerate((135, 175, 215)):
        s.card(240, y - 14, 120, 30, r=10, so=".35", sw=2)
        s.bar(252, y - 4, 70 - j * 10, 9, LINE, ".55")
    s.badge(490, 160, 24, "lock", BLUE)
    s.bars(440, 205, [100, 100], 26, 10)
    for x in (190, 380):
        s.path(f"M{x} 185 H{x + 26}", GREEN, 4, ".9", "2 10")
        s.arrow_head(x + 28, 185, 0, GREEN, 10)
        s.path(f"M{x + 14} 190 C {x + 18} 250, {x + 10} 320, {x + 6} 352", RED, 3.5, ".75", "2 10")
        s.badge(x + 6, 372, 18, "cross")
    # a card typed on the checkout: no third page
    s.path("M300 282 C 320 352, 420 372, 515 352", GREEN, 4, ".9")
    s.badge(540, 345, 22, "check")
    return s


@pic
def renewal_cycle():
    s = Pic("renewal-cycle", "The first payment saves the method; each month's charge either pays the invoice or leaves it unpaid",
            (300, 220, 260))
    s.payment_card(30, 160, 140, 90)
    s.badge(160, 160, 20, "lock", BLUE)
    for i, x in enumerate((215, 305, 395)):
        s.card(x, 150, 70, 76, r=12, solid=True, so=".5")
        s.add(f'<path d="M{x} {162} A12 12 0 0 1 {x + 12} 150 H{x + 58} A12 12 0 0 1 {x + 70} 162 V{170} H{x} Z" fill="{BLUE}" fill-opacity=".55"/>')
        s.add(f'<circle cx="{x + 35}" cy="200" r="9" fill="{GREEN if i < 2 else AMBER}" fill-opacity=".9"/>')
        s.path(f"M{x - 28} 188 H{x - 8}", LINE, 3.5, ".6", "2 8")
    s.path("M475 188 C 500 188, 505 120, 530 110", GREEN, 4, ".9")
    s.badge(548, 102, 22, "check")
    s.path("M475 192 C 500 192, 505 270, 530 285", RED, 4, ".85", "2 10")
    s.badge(548, 292, 22, "cross")
    s.statement(395, 330, 180, 90, rows=2, mark=1, colour=AMBER)
    return s


@pic
def payouts_on_hold():
    s = Pic("payouts-on-hold", "A provider keeps your money locked for a while and releases it over time")
    s.safe(200, 60, 200, 190)
    s.badge(395, 70, 28, "clock")
    s.badge(205, 70, 24, "lock", AMBER)
    for i, x in enumerate((80, 135, 465, 520)):
        s.money(x, 165 + (i % 2) * 22, 24, "$", AMBER if i < 2 else LINE)
    # the reserve, released day by day
    s.add(f'<rect x="90" y="320" width="420" height="34" rx="17" fill="{LINE}" fill-opacity=".14" stroke="{LINE}" stroke-opacity=".35" stroke-width="2"/>')
    s.add(f'<rect x="90" y="320" width="150" height="34" rx="17" fill="{GREEN}" fill-opacity=".85"/>')
    for i in range(1, 7):
        s.path(f"M{90 + 60 * i} 366 V378", LINE, 3, ".4")
    s.add(f'<rect x="240" y="320" width="270" height="34" rx="17" fill="{AMBER}" fill-opacity=".22"/>')
    return s


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for fn in PICS:
        s = fn()
        (OUT / f"{s.name}.svg").write_bytes(s.svg().encode("utf-8"))
        print(f"{s.name}.svg")


if __name__ == "__main__":
    main()
