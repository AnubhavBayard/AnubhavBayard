#!/usr/bin/env python3
"""Redraw the calendar in assets/pond-contributions.svg from GitHub's own: ./contributions.py (needs a signed-in gh)."""
import json
import subprocess
from pathlib import Path
from xml.dom import minidom

ASSETS = Path(__file__).parent / "assets"
GLYPHS = json.loads((ASSETS / "glyphs.json").read_text())  # written by pond.py
WATER, SOFT, DIM = "#181914", "#c9c5bc", "#97948b"  # as in pond.py
SHADES = {"NONE": "#f4f1ea12", "FIRST_QUARTILE": "#74421d", "SECOND_QUARTILE": "#b8601f", "THIRD_QUARTILE": "#f0a04b",
          "FOURTH_QUARTILE": "#f4f1ea"}
W, LEFT, TOP = 846, 56, 88
QUERY = """{user(login: "AnubhavBayard") {contributionsCollection {contributionCalendar {
  totalContributions weeks {contributionDays {date weekday contributionCount contributionLevel}}}}}}"""


def text(x, y, size, words, fill, anchor=0):
    """Text as outlines, so it looks the same for every visitor. Every letter is 0.6 of the size wide."""
    x -= len(words) * size * 0.6 * anchor
    return "".join(f'<path fill="{fill}" transform="translate({x + i * size * 0.6:.1f} {y:.1f}) scale({size / 1000})" '
                   f'd="{GLYPHS[ch]}"/>' for i, ch in enumerate(words) if ch != " ")


def chart(calendar):
    weeks, total = calendar["weeks"], calendar["totalContributions"]
    assert total == sum(day["contributionCount"] for week in weeks for day in week["contributionDays"])
    step = (W - 2 * LEFT) / len(weeks)
    box = step - 2.6

    def square(x, y):
        return f"M{x:.1f} {y:.1f}h{box:.1f}v{box:.1f}h-{box:.1f}z"

    squares, months = {level: "" for level in SHADES}, []
    for col, week in enumerate(weeks):
        for day in week["contributionDays"]:
            squares[day["contributionLevel"]] += square(LEFT + col * step, TOP + day["weekday"] * step)
        month = "jan feb mar apr may jun jul aug sep oct nov dec".split()[int(week["contributionDays"][0]["date"][5:7]) - 1]
        if not months or months[-1][1] != month:
            months.append((col, month))
    # A month with under three columns before the next one, or before the edge, has no room for its name.
    ends = [col for col, _ in months[1:]] + [len(weeks)]
    out = [text(LEFT + col * step, TOP - 12, 13, month, DIM) for (col, month), end in zip(months, ends) if end - col > 2]
    out += [f'<path fill="{SHADES[level]}" d="{d}"/>' for level, d in squares.items() if d]
    out += [text(LEFT, 42, 15, "contributions", DIM), text(W - LEFT, 42, 15, f"{total:,} in the last year", SOFT, 1)]

    low, key = TOP + 7 * step + 14, W - LEFT - 4 * 7.8 - 8 - 5 * step
    out += [text(key - 8, low + 10, 13, "less", DIM, 1), text(W - LEFT, low + 10, 13, "more", DIM, 1)]
    out += [f'<path fill="{shade}" d="{square(key + i * step, low)}"/>' for i, shade in enumerate(SHADES.values())]
    # Water-coloured letters cut into the squares, like the scales of the koi.
    letters = "".join(text((i % 4) * step + box / 2, (i // 4) * step + box / 2 + 3, 8, ch, WATER, 0.5)
                      for i, ch in enumerate("SX%SX%SX%SXS"))
    return f'''<pattern id="scales" x="{LEFT}" y="{TOP}" width="{4 * step}" height="{3 * step}" patternUnits="userSpaceOnUse"><g opacity=".5">{letters}</g></pattern>
{"".join(out)}
<rect x="{LEFT}" y="{TOP}" width="{W - 2 * LEFT}" height="{7 * step}" fill="url(#scales)"/>'''


reply = subprocess.run(["gh", "api", "graphql", "-f", f"query={QUERY}"], check=True, capture_output=True, text=True).stdout
calendar = json.loads(reply)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
picture = ASSETS / "pond-contributions.svg"  # pond.py draws the box and its koi
above, _, below = picture.read_text().split("<!--calendar-->")
svg = "<!--calendar-->".join([above, chart(calendar), below])
minidom.parseString(svg)
picture.write_text(svg)
