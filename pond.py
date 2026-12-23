#!/usr/bin/env python3
"""Rebuild README.md and its images in assets/: ./pond.py (needs numpy, pillow, fonttools and JetBrains Mono)."""
import json
import math
from pathlib import Path
from xml.dom import minidom

import numpy as np
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image, ImageSequence

ROOT = Path(__file__).parent
FONTS = Path.home() / ".local/share/fonts/JetBrainsMonoNerd"
WATER = "#181914"
W = 846
# One pond, seen through four boxes. The lower part of the second holds the links.
INTRO, REST, SHOP, CALENDAR = (400, 824), (816, 1170), (1186, 1618), (1634, 1870)
LINKS_TOP = 1092
CW, CH = 7, 8  # one pixel of the pond
FRAMES, LOOP = 160, 16  # 10 fps
REEL = 130  # cells from one frame to the next on the film strip, wider than the box

LINKS = [
    ("portfolio", "Portfolio", "https://portfolio-plum-nine-t83py48y94.vercel.app/"),
    ("x / twitter", "X / Twitter", "https://x.com/anubhavbayard"),
    ("instagram", "Instagram", "https://instagram.com/anubhavbayard"),
    ("email", "Email", "mailto:letsmailanu.10@gmail.com"),
]
# The skills on the resume, one row each for its categories; AI takes two. Keep a row under 44 characters.
STACK = [
    ["Java", "Python", "JavaScript", "TypeScript", "C"],
    ["React", "Ionic", "HTML", "CSS", "Vite"],
    ["Node.js", "Express", "REST APIs", "EJS"],
    ["PostgreSQL", "Supabase"],
    ["scikit-learn", "Pandas", "NumPy"],
    ["Generative AI", "Hugging Face"],
    ["Git", "GitHub", "Vercel", "Render", "Capacitor"],
]
# Each project hangs as a curtain: name, repository, what it is in two lines, ongoing, colours of cloth and folds, crest.
PROJECTS = [
    ("SecureVault", "securevault", ("encrypted password", "manager"), True, "#234a7a", "#1c3c64", """
...####...
..##..##..
..#....#..
..#....#..
##########
##########
####..####
####..####
####..####
##########
##########"""),
    ("Off We Go", "off-we-go", ("what to eat, country", "by country"), True, "#a83a1b", "#8b2e14", """
..#...#...#..
...#...#...#.
..#...#...#..
.............
#############
#.#.#.#.#.#.#
#############
.###########.
.###########.
..#########..
....#####...."""),
    ("Family Travel Tracker", "Family_Travel_Tracker", ("every country a family", "has visited"), False, "#b9772a", "#9a6120", """
..#####..
.#######.
###...###
##.....##
##.....##
###...###
.#######.
..#####..
...###...
...###...
....#...."""),
]
SWAY = 64  # tenths of a second for a curtain to swing there and back; 10 fps like the koi, so both repaint together
# Typed out one after another in the intro. Keep each under 38 characters, or it runs into the bright koi.
SAYINGS = ["never stop growing", "build, break, learn, repeat", "ship small, ship often", "read the docs, then the source"]
SAY = 5  # seconds for each: typing, holding and erasing
INTRO_ALT = ("Droplets splashing into a dark pond of pixel koi. "
             "Anubhav Bayard. Full stack, AI, open source. Scalable web, clean architecture, RAG. "
             "About: Do the work. Do it well. " + " ".join(f"{words.capitalize()}." for words in SAYINGS)
             + " Learning system design. Open to collabs.")
STACK_ALT = "Stack: " + ", ".join(sum(STACK, [])) + ". Beside it, a four-point star made of ones and zeros spins."
BANNER = ('<img src="./assets/autumn-street-water.webp" width="100%" alt="Pixel art of a figure in a red kimono with an '
          'umbrella outside a Japanese tea shop, autumn leaves falling, all mirrored in rippling water">')

CHART = ('<img src="./assets/pond-contributions.svg" width="100%" alt="Calendar of GitHub contributions over the last year, '
         'shaded from brown through orange to white">')

# Palette index -> colour. 0 is empty water.
COLOURS = [None, "#d2cdc6", "#e58a34", "#dba052", "#cf4d20", "#8d8b85", "#4b4b46", "#33332e", "#0a0a08", "#46465f"]
WHITE, ORANGE, AMBER, RED, EDGE, FIN, FIN_TIP, EYE, NAVY = range(1, 10)
LEVELS = [0.55, 0.3, 0.13]  # koi sink deeper (dimmer) under text

# Centre, radii, second harmonic, start angle, direction, length, base depth, patch colours.
KOI = [
    ((640, 650), (165, 120), (30, 24), 0.3, 1, 195, 0, (ORANGE, RED)),
    ((680, 690), (140, 150), (24, 30), 3.6, -1, 180, 0, (RED, ORANGE)),
    ((430, 590), (330, 70), (40, 30), 1.2, 1, 185, 0, (AMBER, ORANGE)),
    ((430, 710), (380, 200), (12, 10), 4.0, 1, 190, 0, (ORANGE, AMBER)),
    ((420, 710), (370, 190), (14, 10), 0.9, 1, 170, 0, (RED, ORANGE)),
    ((250, 710), (210, 130), (40, 20), 2.2, -1, 190, 1, (ORANGE, RED)),
    ((560, 810), (230, 90), (40, 26), 5.2, 1, 175, 0, (AMBER, ORANGE)),
    ((330, 950), (260, 80), (50, 16), 0.4, -1, 190, 1, (RED, ORANGE)),
    ((690, 600), (110, 90), (20, 40), 5.0, 1, 155, 1, (ORANGE, AMBER)),
    ((570, 1115), (240, 75), (40, 14), 1.0, 1, 185, 0, (ORANGE, RED)),
    ((280, 1150), (230, 80), (30, 14), 3.0, -1, 190, 0, (AMBER, ORANGE)),
    ((610, 1738), (240, 90), (40, 16), 5.5, 1, 180, 0, (RED, ORANGE)),
    ((270, 1768), (230, 75), (40, 14), 2.0, -1, 175, 0, (ORANGE, AMBER)),
    ((610, 1400), (230, 140), (40, 16), 0.3, 1, 190, 0, (AMBER, ORANGE)),
    ((250, 1410), (200, 130), (30, 14), 2.2, -1, 185, 0, (RED, ORANGE)),
    ((430, 1554), (350, 60), (30, 10), 4.4, 1, 180, 0, (ORANGE, RED)),
]
# Where each droplet lands, and the second it hits the water.
DROPS = [((610, 540), 0.6), ((170, 462), 2.9), ((750, 700), 5.0), ((440, 455), 7.3), ((560, 750), 9.4),
         ((770, 490), 11.6), ((650, 620), 13.9), ((575, 1040), 3.9), ((570, 910), 10.4), ((400, 1846), 7.0),
         ((282, 1554), 1.8), ((640, 1574), 9.0)]
FALL = 0.5  # seconds in the air
SPLASH, FADE = "#a9c4cc", [0.9, 0.55, 0.3, 0.14]

STAR, CELL = (676, 962), 5.5  # centre of the star, and the size of one character in it
SPINS, SPIN = 18, 1.8  # frames and seconds per half turn; 10 fps like the koi, so both repaint together
SHADES = ".=/10"  # darkest face to brightest


POOL, CURVE = 80, 24  # rows of 2 px art in the street's reflection, and pixels its rounded corners take up


def koi_cells(n, koi, frame):
    """Yield (column, row, colour) for one koi in one frame."""
    (cx, cy), (rx, ry), (hx, hy), start, way, length, _, patches = koi
    a = start + way * np.linspace(0, 2 * math.pi, 1441)
    px = cx + rx * np.cos(a) + hx * np.cos(2 * a + n)
    py = cy + ry * np.sin(a) + hy * np.sin(2 * a + 2 * n)
    arc = np.concatenate([[0], np.cumsum(np.hypot(np.diff(px), np.diff(py)))])

    # The body trails the head along the path; u runs from 0 at the nose to 1 at the tail root, then into the tail fin.
    u = np.linspace(0, 1.45, 80)
    s = (arc[-1] * frame / FRAMES - u * length * 0.72) % arc[-1]
    x, y = np.interp(s, arc, px), np.interp(s, arc, py)
    nx, ny = -np.gradient(y), np.gradient(x)
    norm = np.hypot(nx, ny)
    nx, ny = nx / norm, ny / norm
    beats = round(arc[-1] / 75)
    wag = length * 0.055 * u ** 2 * np.sin(2 * math.pi * beats * frame / FRAMES - 4 * u + n)
    x, y = x + nx * wag, y + ny * wag

    c = np.arange(int((x.min() - 40) // CW), int((x.max() + 40) // CW) + 1)
    r = np.arange(int((y.min() - 40) // CH), int((y.max() + 40) // CH) + 1)
    c, r = (g.ravel() for g in np.meshgrid(c, r))
    dx, dy = (c[:, None] + 0.5) * CW - x, (r[:, None] + 0.5) * CH - y
    near = np.argmin(dx ** 2 + dy ** 2, axis=1)
    pick = np.arange(len(c))
    dist = np.hypot(dx, dy)[pick, near]
    side = dx[pick, near] * nx[near] + dy[pick, near] * ny[near]
    at = u[near]

    fat = length * 0.15
    rng = np.random.default_rng(n + 11)
    spots = [(0.2 + 0.3 * k + rng.uniform(-0.07, 0.07), rng.uniform(-0.6, 0.6), rng.uniform(0.1, 0.15))
             for k in range(3)]
    for col, row, d, v, t in zip(c, r, dist, side, at):
        w = fat * (math.sqrt(t / 0.25) if t < 0.25 else 1 - 0.8 * min(1, (t - 0.25) / 0.75) ** 1.5)
        w = max(w, 5)
        colour = 0
        if t <= 1 and d < w + 1:
            q = v / fat
            colour = WHITE
            for su, sv, sr in spots:
                e = ((t - su) / sr) ** 2 + ((q - sv) / 0.95) ** 2
                if e < 1:
                    colour = patches[0] if e < 0.7 else patches[1]
            if colour == WHITE and math.sin(t * 23 + n) * math.sin(q * 5 + n) > 0.93:
                colour = NAVY
            if d > w - 2.5:
                colour = EDGE if colour == WHITE else FIN
            if 0.1 < t < 0.17 and w - 7.5 < d < w - 0.5:
                colour = EYE
        elif 0.28 < t < 0.52 and d < w + 17 * (1 - abs(t - 0.36) / 0.16):  # pectoral fins
            colour = FIN if d < w + 7 else FIN_TIP
        elif t > 1:  # forked tail
            spread = (t - 1) / 0.45
            if 15 * spread ** 1.5 - 4 < abs(v) < 5 + 17 * spread and d < 26 and t < 1.44:
                colour = FIN if spread < 0.6 else FIN_TIP
        if colour:
            yield int(col), int(row), colour


def depth(col, row):
    """How far text pushes a koi down at this cell: 0 none, 1 some, 2 most."""
    x, y = col * CW, row * CH
    if y >= CALENDAR[0]:
        return 1 if 200 < x < 600 and not 60 < y - CALENDAR[0] < 190 else 2  # brighter only where the box is empty
    if y >= SHOP[0]:
        return 2 if 294 < y - SHOP[0] < 404 else 1  # the names under the curtains
    if y >= REST[0]:
        return 2 if x < 520 else 1
    if 484 < y <= 796:
        edge = 520 if y < 626 else 470
        return 2 if x < edge else 1 if x < edge + 28 else 0
    return 0


def runs(cells):
    """Horizontal runs of cells as a compact stroke path."""
    d, px, py = [], 0, 0
    cells = sorted(cells, key=lambda p: (p[1], p[0]))
    i = 0
    while i < len(cells):
        x, y = cells[i]
        n = 1
        while i + n < len(cells) and cells[i + n] == (x + n, y):
            n += 1
        d.append(f"m{x - px} {y - py}h{n}")
        px, py, i = x + n, y, i + n
    return "".join(d)


def splashes(now):
    """Every falling droplet, splash and ring at this second, as {cell: index into FADE}."""
    cells = {}

    def dot(x, y, level):
        cell = int(x // CW), int(y // CH)
        cells[cell] = min(level, len(FADE) - 1, cells.get(cell, level))

    for (x, y), hit in DROPS:
        age = (now - hit + FALL) % LOOP - FALL
        if age < 1e-9:  # falling, with a short tail
            for k in range(4):
                dot(x, y + 420 * age - k * CH, k)
            continue
        for late in (0.1, 0.8):  # rings, flattened because we look across the water, and faint under text
            t = (age - late) / 2.2
            if 0 <= t < 1:
                for a in np.linspace(0, 2 * math.pi, 200):
                    rx, ry = x + (14 + 95 * t) * math.cos(a), y + (8 + 57 * t) * math.sin(a)
                    dot(rx, ry, int(t * 4) + depth(rx // CW, ry // CH))
        for k in range(-3, 4):  # a crown of spray
            height = (250 - 24 * abs(k)) * age - 270 * age ** 2
            if height > 0:
                dot(x + 34 * k * age, y - height, 0)
                dot(x + 34 * k * age, y - height + CH, 2)
        for k in range(int(5 * math.sin(math.pi * min(1, max(0, age - 0.3) / 0.7)))):  # then a jet from the middle
            dot(x, y - k * CH, 1)
    return cells


def frame_svg(frame, y0, y1):
    pond = {}
    for n, koi in sorted(enumerate(KOI), key=lambda k: -k[1][6]):
        for col, row, colour in koi_cells(n, koi, frame):
            level = max(depth(col, row), 2 * koi[6])
            if 0 <= col <= W // CW and y0 <= row * CH < y1:
                pond[col, row] = level, colour
    layers = {}
    for cell, key in pond.items():
        layers.setdefault(key, []).append(cell)
    out = [f'<path class="c{c} l{l}" d="{runs(cells)}"/>' for (l, c), cells in sorted(layers.items())]

    spray = {}
    for (col, row), level in splashes(frame * LOOP / FRAMES).items():
        if 0 <= col <= W // CW and y0 <= row * CH < y1:
            spray.setdefault(level, []).append((col, row))
    out += [f'<path class="w w{level}" d="{runs(cells)}"/>' for level, cells in sorted(spray.items())]
    return f'<g transform="translate({frame * REEL})">{"".join(out)}</g>'


def text(x, y, size, words, fill, weight="Regular", anchor=0):
    """Text as outlines, so it looks the same for every visitor. Returns (svg, width)."""
    font = text.fonts.setdefault(weight, TTFont(FONTS / f"JetBrainsMonoNerdFont-{weight}.ttf"))
    glyphs, cmap, k = font.getGlyphSet(), font.getBestCmap(), size / font["head"].unitsPerEm
    width = sum(glyphs[cmap[ord(ch)]].width for ch in words) * k
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    at = x - width * anchor
    for ch in words:
        glyph = glyphs[cmap[ord(ch)]]
        glyph.draw(TransformPen(pen, (k, 0, 0, -k, at, y)))
        at += glyph.width * k
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>', width


text.fonts = {}


BRIGHT, SOFT, DIM, LEFT = "#f4f1ea", "#c9c5bc", "#97948b", 56


def intro():
    out = [text(LEFT, 550, 54, "Anubhav Bayard", BRIGHT, "ExtraBold")[0],
           text(LEFT, 586, 18, "full stack · ai · open source", SOFT, "Medium")[0],
           text(LEFT, 614, 16, "scalable web / clean architecture / rag", DIM)[0],
           text(LEFT, 678, 15, "about", DIM)[0],
           text(LEFT, 712, 25, "Do the work. Do it well.", BRIGHT, "Bold")[0]]
    prompt, start = text(LEFT, 744, 18, "> ", SOFT, "Medium")
    return "".join(out) + prompt + typing(LEFT + start) + text(LEFT, 776, 18, "learning system design / open to collabs", SOFT, "Medium")[0]


def typing(x):
    """The sayings typed and erased in turn, starting at x.

    They are stacked 40 px apart and jump up one at a time. A clip slides along with the cursor to uncover the letters.
    """
    total, letter = SAY * len(SAYINGS), text(0, 0, 18, "m", SOFT, "Medium")[1]
    stops = []
    for i, words in enumerate(SAYINGS):
        n, full = len(words), f"transform:translateX({len(words) * letter:.2f}px)"
        typed, erased = 0.07 * n, SAY - 0.4
        assert typed + 1 < erased - 0.03 * n, f"no time left to read: {words}"
        for at, state in ((0, f"transform:none;animation-timing-function:steps({n})"), (typed, full),
                          (erased - 0.03 * n, f"{full};animation-timing-function:steps({n})"), (erased, "transform:none")):
            stops.append(f"{100 * (i * SAY + at) / total:.3f}%{{{state}}}")
    lines = "".join(text(x, 744 + 40 * i, 18, words, SOFT, "Medium")[0] for i, words in enumerate(SAYINGS))
    # Without motion the first saying stands there complete.
    still = f'class="type" transform="translate({len(SAYINGS[0]) * letter:.2f})"'
    return (f'<style>@keyframes type{{{"".join(stops)}100%{{transform:none}}}}'
            f'@keyframes lines{{to{{transform:translateY(-{40 * len(SAYINGS)}px)}}}}'
            f'@media (prefers-reduced-motion:no-preference){{.type{{animation:type {total}s linear infinite}}'
            f'#lines{{animation:lines {total}s steps({len(SAYINGS)}) infinite}}}}</style>'
            f'<clipPath id="typed"><rect {still} x="{x - 500:.1f}" y="724" width="500" height="28"/></clipPath>'
            f'<g clip-path="url(#typed)"><g id="lines">{lines}</g></g>'
            f'<g {still}><rect id="cursor" x="{x + 3:.1f}" y="729" width="9" height="19" fill="{SOFT}"/></g>')


def stack():
    out = [text(LEFT, 866, 15, "stack", DIM)[0]]
    for row, items in enumerate(STACK):
        at, y = LEFT, 900 + 29 * row
        for i, item in enumerate(items):
            if i:
                svg, width = text(at, y, 18, " / ", DIM)
                out.append(svg)
                at += width
            svg, width = text(at, y, 18, item, BRIGHT, "Medium")
            out.append(svg)
            at += width
    # The box and its links are views of one file, so a koi swimming across them never tears.
    out.append(f'<view id="stack" viewBox="0 {REST[0]} {W} {LINKS_TOP - REST[0]}"/>')
    for i, (label, alt, _) in enumerate(LINKS):
        w = W / 4
        svg, width = text((i + 0.5) * w, LINKS_TOP + 34, 18, label, BRIGHT, "Medium", 0.5)
        out.append(f'{svg}<path d="M{(i + 0.5) * w - width / 2:.1f} {LINKS_TOP + 41.5}h{width:.1f}" stroke="{DIM}"/>'
                   f'<view id="{view(alt)}" viewBox="{i * w} {LINKS_TOP} {w} {REST[1] - LINKS_TOP}"/>')
    return "".join(out)


def view(alt):
    return alt.split()[0].lower()


def pixels(colour, cells):
    """Pixel art on the pond's own grid."""
    return f'<path fill="none" stroke="{colour}" transform="translate(0 {CH / 2}) scale({CW} {CH})" d="{runs(cells)}"/>'


def curtains():
    """The projects as shop curtains swaying from a beam. Each is a view of this file, so that each can be a link."""
    top, tall, wide, slits, w = 9, 25, 27, (8, 18), W // len(PROJECTS)  # all but w in cells
    swing = "".join(f"{100 * i / SWAY:.2f}%{{transform:skewX({1.6 * math.sin(2 * math.pi * i / SWAY):.2f}deg)}}"
                    for i in range(SWAY))
    out = [f'<style>.cloth{{transform-box:fill-box;transform-origin:top}}@keyframes sway{{{swing}}}'
           f'@media (prefers-reduced-motion:no-preference){{.cloth{{animation:sway {SWAY / 10}s step-end infinite}}}}</style>',
           text(LEFT, 44, 15, "projects", DIM)[0]]
    views = []
    for i, (name, repo, about, ongoing, cloth, fold, crest) in enumerate(PROJECTS):
        mid = W / 2 + (i - (len(PROJECTS) - 1) / 2) * 38 * CW
        left = round(mid / CW - wide / 2)
        sheet = {(c, r) for c in range(wide) for r in range(tall) if c not in slits or r < 18}
        folds = {(c, r) for c, r in sheet if c in (3, 13, 23, *slits) or r == tall - 1}
        art = crest.split()
        mark = {(c + (wide - len(art[0])) // 2, r + 3)
                for r, row in enumerate(art) for c, ch in enumerate(row) if ch == "#"}
        parts = (cloth, sheet - folds - mark), (fold, folds - mark), ("#e6e1d8", mark)
        out.append(f'<g class="cloth" style="animation-delay:-{1.7 * i:.1f}s">'
                   + "".join(pixels(colour, [(left + c, top + r) for c, r in cells]) for colour, cells in parts)
                   + f'<rect x="{left * CW}" y="{top * CH}" width="{wide * CW}" height="{tall * CH}" fill="url(#cut)" '
                   'opacity=".55"/></g>')
        out.append(text(mid, 316, 18, name, BRIGHT, "Medium", 0.5)[0])
        out += [text(mid, 344 + 22 * n, 16, line, SOFT, "Regular", 0.5)[0] for n, line in enumerate(about)]
        if ongoing:
            out.append(text(mid, 394, 15, "ongoing", COLOURS[ORANGE], "Regular", 0.5)[0])
        views.append(f'<view id="{repo}" viewBox="{i * w} {SHOP[0]} {w} {SHOP[1] - SHOP[0]}"/>')
    beam = [(c, r) for c in range(8, 113) for r in (7, 8)]
    out += [pixels("#74421d", beam), pixels("#4d2c14", [(c, 9) for c in range(8, 113)]),
            f'<rect x="{8 * CW}" y="{7 * CH}" width="{105 * CW}" height="{3 * CH}" fill="url(#cut)"/>']
    return f'<g transform="translate(0 {SHOP[0]})">{"".join(out)}</g>{"".join(views)}'


def star():
    """A four-point star turning on its long axis, each face shaded by the weight of its characters.

    All frames lie side by side on one strip that jumps left one frame at a time behind a window.
    """
    power, long, wide, deep, lean = 0.78, 22.5, 11.5, 8, 0.38  # fitted to the outline of the reference animation
    light, cuts = (-0.45, -0.75, 0.48), (-0.25, -0.05, 0.1, 0.42)
    y, x = np.mgrid[-22:23, -14:15]
    rows, cols = x.shape
    z = np.linspace(14, -14, 141)  # from the viewer into the screen
    across, along = x * math.cos(lean) + y * math.sin(lean), y * math.cos(lean) - x * math.sin(lean)
    strip = [[] for _ in SHADES]
    for frame in range(SPINS):
        c, s = math.cos(math.pi * frame / SPINS), math.sin(math.pi * frame / SPINS)
        a, b = across[..., None] * c + z * s, z * c - across[..., None] * s
        # Half a character thicker than the true shape, so the thin tips do not break up.
        thin = (np.maximum(abs(a) - 0.5, 0) / wide) ** power + (np.maximum(abs(b) - 0.5, 0) / deep) ** power
        solid = thin + (abs(along) / long)[..., None] ** power < 1
        first = solid.argmax(-1)[..., None]
        a, b = (np.take_along_axis(v, first, -1)[..., 0] for v in (a, b))
        # Surface normal, with the long axis exaggerated so the upper and lower faces differ clearly.
        na, nl, nb = (k * np.sign(v) * np.maximum(abs(v), 1.5) ** (power - 1) / r ** power
                      for v, r, k in ((a, wide, 1), (along, long, 4), (b, deep, 1)))
        side, front, size = na * c - nb * s, na * s + nb * c, np.sqrt(na ** 2 + nl ** 2 + nb ** 2)
        bright = (light[0] * (side * math.cos(lean) - nl * math.sin(lean))
                  + light[1] * (side * math.sin(lean) + nl * math.cos(lean)) + light[2] * front) / size
        shade = np.where(solid.any(-1), np.digitize(bright, cuts), -1)
        for k, cells in enumerate(strip):
            cells += zip((x[shade == k] + 14 + frame * cols).tolist(), (y[shade == k] + 22).tolist())
    tiles = "".join(f'<pattern id="s{k}" width="1" height="1" patternUnits="userSpaceOnUse"><g transform="scale(.01)">'
                    f'{text(50, 90, 110, ch, BRIGHT, "Bold", 0.5)[0]}</g></pattern>' for k, ch in enumerate(SHADES))
    paths = "".join(f'<path stroke="url(#s{k})" d="M0 .5{runs(cells)}"/>' for k, cells in enumerate(strip))
    return (f'<defs>{tiles}</defs><svg x="{STAR[0] - cols * CELL / 2}" y="{STAR[1] - rows * CELL / 2}" '
            f'width="{cols * CELL}" height="{rows * CELL}" viewBox="0 0 {cols} {rows}">'
            f'<style>@keyframes spin{{to{{transform:translateX(-{SPINS * cols}px)}}}}</style>'
            f'<g id="star" fill="none">{paths}</g></svg>')


def pond_svg(y0, y1, content):
    """One box: the pond from y0 to y1 with content on top.

    The koi frames lie side by side on a strip that jumps left one frame at a time. One moving strip costs the
    browser far less than 160 frames blinking on and off.
    """
    fills = "".join(f".c{i}{{stroke:{c}}}" for i, c in enumerate(COLOURS) if c)
    levels = "".join(f".l{i}{{opacity:{o}}}" for i, o in enumerate(LEVELS))
    fades = "".join(f".w{i}{{opacity:{o}}}" for i, o in enumerate(FADE))
    # Water-coloured grid and letters over the koi: invisible on the water, they cut each koi into lettered pixels.
    letters = "".join(text((i % 4 + 0.5) * CW, (i // 4) * CH + 6.2, 6, ch, WATER, "Bold", 0.5)[0]
                      for i, ch in enumerate("SX%SX%SX%SXS"))
    grid = "".join(f"M{i * CW} 0V{3 * CH}" for i in range(5)) + "".join(f"M0 {i * CH}H{4 * CW}" for i in range(4))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {y0} {W} {y1 - y0}">
<style>
@keyframes film{{to{{transform:translateX(-{FRAMES * REEL}px)}}}}
@keyframes blink{{50%{{opacity:0}}}}
#film{{animation:film {LOOP}s steps({FRAMES}) infinite}}
#star{{animation:spin {SPIN}s steps({SPINS}) infinite}}
#cursor{{animation:blink 1.1s step-end infinite}}
.w{{stroke:{SPLASH}}}
{fills}{levels}{fades}
@media (prefers-reduced-motion:reduce){{#film,#star,#cursor{{animation:none}}}}
</style>
<defs>
<pattern id="cut" width="{4 * CW}" height="{3 * CH}" patternUnits="userSpaceOnUse"><g opacity=".5">{letters}</g><path d="{grid}" stroke="{WATER}" stroke-width="1.1"/></pattern>
<clipPath id="shape"><rect y="{y0}" width="{W}" height="{y1 - y0}" rx="16"/></clipPath>
</defs>
<g clip-path="url(#shape)">
<rect y="{y0}" width="{W}" height="{y1 - y0}" fill="{WATER}"/>
<g fill="none" transform="translate(0 {CH / 2}) scale({CW} {CH})"><g id="film">{"".join(frame_svg(f, y0, y1) for f in range(FRAMES))}</g></g>
<rect y="{y0}" width="{W}" height="{y1 - y0}" fill="url(#cut)"/>
{content}
</g>
</svg>
'''


def street():
    """Every frame of the autumn street, with its reflection rippling in water below it."""
    with Image.open(ROOT / "assets/autumn-street.webp") as film:
        shots = [np.asarray(shot.convert("RGBA")).copy() for shot in ImageSequence.Iterator(film)]
    corners = shots[0][-CURVE:, :, 3].copy()
    high, wide = shots[0].shape[0] // 2, shots[0].shape[1] // 2  # the art is drawn in 2 px blocks
    r, cols = np.arange(POOL), np.arange(wide)
    near = r / POOL  # 0 at the waterline, 1 at the viewer's feet
    waves = 26 * np.log1p(r / 16)  # ripples look wider as they come closer
    murk = np.round((0.3 + 0.4 * near) * 12)[:, None, None] / 12
    water, shine = (np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)]) for c in (WATER, SPLASH))
    rng = np.random.default_rng(3)
    glints = [(int(POOL * rng.uniform(0.02, 1) ** 1.3), rng.uniform(0, wide), rng.uniform(0, 1)) for _ in range(70)]
    out = []
    for n, shot in enumerate(shots):
        for row in shot[-CURVE:]:  # square off the lower corners, where the water now joins on
            solid = np.flatnonzero(row[:, 3] == 255)
            row[:solid[0]], row[solid[-1]:] = row[solid[0]], row[solid[-1]]
        turn = 2 * math.pi * n / len(shots)
        shift = np.round((0.5 + 3.5 * near) * (0.7 * np.sin(waves - turn) + 0.3 * np.sin(1.7 * waves + 2 * turn + 1)))
        source = high - 1 - np.clip(np.round(r * 1.4 + 1.5 * near * np.sin(waves - turn + 1)), 0, None)
        art = shot[::2, ::2, :3]
        pool = art[source.astype(int)[:, None], np.clip(cols + shift.astype(int)[:, None], 0, wide - 1)]
        pool = pool * (1 - murk) + water * murk
        for row, col, phase in glints:
            size = (3 + 14 * row / POOL) * math.sin(turn + 2 * math.pi * phase)
            if size > 1:
                spot = slice(max(0, int(col - size)), int(col + size))
                pool[row, spot] = pool[row, spot] * 0.72 + shine * 0.28
        pool = np.dstack([pool.round().astype(np.uint8), np.full((POOL, wide), 255, np.uint8)])
        whole = np.vstack([shot, pool.repeat(2, 0).repeat(2, 1)])
        # The see-through corner pixels must not change between frames, or webp has to store every frame in full.
        whole[-CURVE:][corners < 255, :3] = water
        whole[-CURVE:, :, 3] = corners
        out.append(Image.fromarray(whole))
    return out


def main():
    first, *rest = street()
    film = ROOT / "assets/autumn-street-water.webp"
    first.save(film, save_all=True, append_images=rest, duration=40, loop=0, lossless=True, minimize_size=True, method=4)
    print(f"{film.name}: {film.stat().st_size / 1024:.0f} KB")
    for n, koi in enumerate(KOI):
        assert list(koi_cells(n, koi, 0)) == list(koi_cells(n, koi, FRAMES)), "the loop has a visible jump"
    assert splashes(0) == splashes(LOOP), "a droplet jumps when the loop restarts"
    # contributions.py fills in the calendar between the marks; keep what it drew last.
    calendar = ROOT / "assets/pond-contributions.svg"
    drawn = calendar.read_text().split("<!--calendar-->")[1:2] if calendar.exists() else []
    marks = "<!--calendar-->".join(["", *(drawn or [""]), ""])
    files = {"pond-intro.svg": pond_svg(*INTRO, intro()), "pond-stack.svg": pond_svg(*REST, stack() + star()),
             "pond-projects.svg": pond_svg(*SHOP, curtains()),
             calendar.name: pond_svg(*CALENDAR, f'<g transform="translate(0 {CALENDAR[0]})">{marks}</g>')}
    tags = [f'<img src="./assets/pond-stack.svg#stack" width="100%" align="top" alt="{STACK_ALT}">']
    tags += [f'<a href="{url}"><img src="./assets/pond-stack.svg#{view(alt)}" width="25%" align="top" alt="{alt}"></a>'
             for _, alt, url in LINKS]
    shop = [f'<a href="https://github.com/AnubhavBayard/{repo}"><img src="./assets/pond-projects.svg#{repo}" width="33.33%" '
            f'align="top" alt="Project: {name}{", ongoing" * ongoing}. {" ".join(about).capitalize()}."></a>'
            for name, repo, about, ongoing, *_ in PROJECTS]
    for name, svg in files.items():
        minidom.parseString(svg)
        (ROOT / "assets" / name).write_text(svg)
        print(f"{name}: {len(svg) / 1024:.0f} KB")
    # Letter outlines for contributions.py, which runs on GitHub, where this font is missing.
    letters = {ch: text(0, 0, 1000, ch, "", "Medium")[0].split('"')[3] for ch in "0123456789,%SXabcdefghijklmnopqrstuvwxyz"}
    (ROOT / "assets/glyphs.json").write_text(json.dumps(letters, indent=0) + "\n")
    # One line, no spaces: any gap between the tags would show as a crack in the pond.
    rows = f'<img src="./assets/pond-intro.svg" width="100%" alt="{INTRO_ALT}">', BANNER, "".join(tags), "".join(shop), CHART
    (ROOT / "README.md").write_text("\n\n".join(f'<p align="center">{row}</p>' for row in rows) + "\n")


main()
