"""The project cards and the three buttons, drawn in the same hand as the banner.

Each comes in a light and a dark version, and each has its own solid ground, so it reads on either page.
A card is drawn at twice the size it is shown (404 by 230), so it stays sharp and its smallest words stay
legible when a phone shrinks it. Two fit side by side in a profile's README column; on a phone, where one is
already wider than the screen, they stack.
"""

from __future__ import annotations

from lettering import face, number as n

THEMES = {
    "dark": {"ground": "#0b1712", "edge": "#22362c", "ink": "#f1f6ea", "soft": "#a3b6a7", "accent": "#c8ee73", "body": "#dfe8d8"},
    "light": {"ground": "#f4f8ee", "edge": "#cfdbc4", "ink": "#14241d", "soft": "#55695c", "accent": "#1f5750", "body": "#263a2f"},
}
CAPY = (
    '<ellipse cx="27" cy="31" rx="8" ry="9" fill="#a7784b"/><ellipse cx="27" cy="32" rx="4" ry="5" fill="#7a5533"/>'
    '<ellipse cx="93" cy="31" rx="8" ry="9" fill="#a7784b"/><ellipse cx="93" cy="32" rx="4" ry="5" fill="#7a5533"/>'
    '<rect x="16" y="24" width="88" height="82" rx="30" fill="#b58a5a"/><rect x="30" y="60" width="60" height="46" rx="22" fill="#9a7047"/>'
    '<rect x="40" y="63" width="40" height="16" rx="8" fill="#3b2a1e"/><ellipse cx="50" cy="71" rx="3" ry="2.2" fill="#5b4532"/><ellipse cx="70" cy="71" rx="3" ry="2.2" fill="#5b4532"/>'
    '<path d="M52 91q8 5 16 0" fill="none" stroke="#3b2a1e" stroke-width="3" stroke-linecap="round"/>'
    '<circle cx="35" cy="50" r="4" fill="#2a1c12"/><circle cx="36.4" cy="48.6" r="1.3" fill="#fff"/>'
    '<circle cx="85" cy="50" r="4" fill="#2a1c12"/><circle cx="86.4" cy="48.6" r="1.3" fill="#fff"/>'
)

CARD_W, CARD_H, PAD = 808, 448, 46


def glyph(kind: str, x: float, y: float, colour: str) -> str:
    """A small mark for each project, in a 64-unit box whose top left corner is (x, y)."""
    if kind == "capy":
        return f'<g transform="translate({n(x - 6)} {n(y - 10)}) scale(.64)">{CAPY}</g>'
    if kind == "bars":  # three bars, rising
        return f'<g fill="{colour}" transform="translate({n(x)} {n(y)})"><rect x="4" y="38" width="14" height="24" rx="4" opacity=".45"/><rect x="25" y="22" width="14" height="40" rx="4" opacity=".7"/><rect x="46" y="4" width="14" height="58" rx="4"/></g>'
    if kind == "drive":  # a platter and its arm
        return (
            f'<g transform="translate({n(x)} {n(y)})" fill="none" stroke="{colour}" stroke-width="4.5" stroke-linecap="round">'
            f'<circle cx="32" cy="32" r="27"/><circle cx="32" cy="32" r="6" fill="{colour}" stroke="none"/><path d="M52 12L39 26" /></g>'
        )
    if kind == "cards":  # a referee's two cards
        return (
            f'<g transform="translate({n(x)} {n(y)})" fill="{colour}">'
            f'<rect x="6" y="10" width="30" height="42" rx="6" opacity=".45" transform="rotate(-14 21 31)"/>'
            f'<rect x="28" y="12" width="30" height="42" rx="6" transform="rotate(9 43 33)"/></g>'
        )
    if kind == "hand":  # a hand as a tracker sees it: wrist, knuckles and fingertips, joined
        fingers = (((15, 45), (6, 33)), ((22, 32), (19, 9)), ((32, 30), (32, 3)), ((42, 32), (46, 10)), ((50, 38), (58, 22)))
        bones = "".join(f"M31 58L{kx} {ky}L{tx} {ty}" for (kx, ky), (tx, ty) in fingers)
        joints = "".join(f'<circle cx="{kx}" cy="{ky}" r="3.2"/><circle cx="{tx}" cy="{ty}" r="4.4"/>' for (kx, ky), (tx, ty) in fingers)
        return (
            f'<g transform="translate({n(x)} {n(y)})"><path d="{bones}" fill="none" stroke="{colour}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/>'
            f'<g fill="{colour}">{joints}<circle cx="31" cy="58" r="5.4"/></g></g>'
        )
    # rank: a short list, the first row picked out
    return (
        f'<g transform="translate({n(x)} {n(y)})" stroke="{colour}" stroke-width="7" stroke-linecap="round">'
        f'<path d="M6 12h52"/><path d="M6 32h38" opacity=".55"/><path d="M6 52h24" opacity=".3"/></g>'
    )


def comparison_card(item: dict, theme: str) -> str:
    """Two bars on a shared zero-to-denominator scale, with counts printed in full."""
    c = THEMES[theme]
    denominator, caption, rows = item["comparison"]
    display, body, strong = face("display", 600), face("body", 400), face("body", 500)
    inner = CARD_W - 2 * PAD
    assert body.width(caption, 29) < inner
    assert body.width(item["question"], 31) < inner
    assert strong.width(item["action"], 29) < inner - 90
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -6 {CARD_W} {CARD_H + 12}" width="{CARD_W}" height="{CARD_H + 12}" role="img">',
        f"<title>{item['name']}. {item['figure']} {item['result']}</title>",
        f'<rect x="1.5" y="1.5" width="{CARD_W - 3}" height="{CARD_H - 3}" rx="27" fill="{c["ground"]}" stroke="{c["edge"]}" stroke-width="3"/>',
        glyph(item["glyph"], CARD_W - PAD - 64, 35, c["accent"]),
        f'<path fill="{c["ink"]}" d="{display.path(item["name"], 53, PAD, 83)}"/>',
        f'<path fill="{c["body"]}" d="{body.path(item["question"], 31, PAD, 134)}"/>',
        f'<path fill="{c["soft"]}" d="{body.path(caption, 29, PAD, 199)}"/>',
    ]
    for i, (label, count) in enumerate(rows):
        y = 246 + i * 58
        fill = c["soft"] if i else c["accent"]
        value = f"{count} / {denominator}"
        assert 0 <= count <= denominator and strong.width(label, 28) < 193
        assert display.width(value, 31) < 134
        parts.extend([
            f'<path fill="{c["body"]}" d="{strong.path(label, 28, PAD, y + 10)}"/>',
            f'<rect x="249" y="{y - 11}" width="365" height="22" rx="6" fill="{c["edge"]}"/>',
            f'<rect x="249" y="{y - 11}" width="{n(365 * count / denominator)}" height="22" rx="6" fill="{fill}"/>',
            f'<path fill="{fill}" d="{display.path(value, 31, CARD_W - PAD, y + 11, anchor="end")}"/>',
        ])
    parts.extend([
        f'<path stroke="{c["edge"]}" stroke-width="2" d="M{PAD} 354h{inner}"/>',
        f'<path fill="{c["accent"]}" d="{display.path(item["action"], 31, PAD, 412)}"/>',
        f'<path d="M733 413l25-25m-23 0h23v23" fill="none" stroke="{c["accent"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>',
        '</svg>',
    ])
    return "".join(parts)


def card(item: dict, theme: str) -> str:
    if "comparison" in item:
        return comparison_card(item, theme)
    c = THEMES[theme]
    display, body, strong = face("display", 600), face("body", 400), face("body", 500)
    inner = CARD_W - PAD * 2
    lines = body.wrap(item["result"], 27, inner)
    assert len(lines) <= 3, f"{item['name']}: the result runs to {len(lines)} lines"
    assert display.width(item["name"], 46) <= inner - 84, f"{item['name']}: the name runs into the mark beside it"
    assert body.width(item["question"], 28) <= inner - 80, f"{item['name']}: the question is too long for one line"
    assert strong.width(item["stack"], 24) <= inner, f"{item['name']}: the stack line is too long"
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -6 {CARD_W} {CARD_H + 12}" width="{CARD_W}" height="{CARD_H + 12}" role="img">',
        f"<title>{item['name']}: {item['question']} {item['figure']} {item['result']}</title>",
        f'<rect x="1.5" y="1.5" width="{CARD_W - 3}" height="{CARD_H - 3}" rx="27" fill="{c["ground"]}" stroke="{c["edge"]}" stroke-width="3"/>',
        glyph(item["glyph"], CARD_W - PAD - 64, PAD - 6, c["accent"]),
        f'<path fill="{c["ink"]}" d="{display.path(item["name"], 46, PAD, PAD + 38)}"/>',
        f'<path fill="{c["soft"]}" d="{body.path(item["question"], 28, PAD, PAD + 83)}"/>',
        f'<path stroke="{c["edge"]}" stroke-width="2" d="M{PAD} {PAD + 114}h{inner}"/>',
        f'<path fill="{c["accent"]}" d="{display.path(item["figure"], 62, PAD - 2, PAD + 192)}"/>',
    ]
    for i, line in enumerate(lines):
        parts.append(f'<path fill="{c["body"]}" d="{body.path(line, 27, PAD, PAD + 240 + i * 36)}"/>')
    parts.append(f'<path fill="{c["soft"]}" d="{strong.path(item["stack"], 24, PAD, CARD_H - PAD + 6)}"/>')
    parts.append("</svg>")
    return "".join(parts)


BUTTON_H = 88


def button(item: dict, theme: str) -> tuple[str, int]:
    """A pill. Returns the SVG and its width, drawn at twice the size it is shown (44 tall)."""
    display = face("display", 600 if item["primary"] else 500)
    size = 31
    label = display.width(item["label"], size)
    icon = 62 if item["primary"] else 0
    width = round(20 + icon + label + 24)
    if item["primary"]:
        ground, edge, ink = "#c8ee73", "#c8ee73", "#14241d"
    elif theme == "dark":
        ground, edge, ink = "#0b1712", "#3a5245", "#f1f6ea"
    else:
        ground, edge, ink = "#f4f8ee", "#b9c9ac", "#14241d"
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {BUTTON_H}" width="{width}" height="{BUTTON_H}" role="img">',
        f"<title>{item['label']}</title>",
        f'<rect x="1.5" y="1.5" width="{width - 3}" height="{BUTTON_H - 3}" rx="{(BUTTON_H - 3) / 2}" fill="{ground}" stroke="{edge}" stroke-width="3"/>',
    ]
    if item["primary"]:
        parts.append(f'<g transform="translate(8 10) scale(.56)">{CAPY}</g>')
    parts.append(f'<path fill="{ink}" d="{display.path(item["label"], size, 20 + icon, 55)}"/>')
    parts.append("</svg>")
    return "".join(parts), width
