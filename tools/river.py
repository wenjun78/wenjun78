"""The banner: Capy in a river at night, under a leaning tree whose fireflies fall into step.

It is the scene from the Ask page (wenjun78.github.io/portfolio/ask/), redrawn as one SVG that needs no script:
the bank, the tree and the far ridge are grown from a seeded generator, and every firefly's flashes over one
28-second loop are worked out here and written down as keyframes. Each firefly keeps its own beat at first,
is pulled toward the others' until the whole tree flashes together, then drifts off again.
"""

from __future__ import annotations

import math

from content import LINE, NAME
from lettering import face, number as n

W, H = 1200, 520
HORIZON = 343
U = 0.62  # one design unit of the Ask page's scene at this size
TAU = math.pi * 2
LOOP = 28.0  # seconds
BEAT = 1.75  # seconds between flashes: 16 beats to the loop, so the loop closes on itself
MOON = (1104, 141, 16)
CAPY = (350, 418, 190)  # centre, waterline, size of the drawing's 120-unit box

# Capy, shape for shape from the original drawing. The classes let an ear twitch and the eyes blink.
CAPY_ART = (
    '<g class="ear"><ellipse cx="27" cy="31" rx="8" ry="9" fill="#a7784b"/><ellipse cx="27" cy="32" rx="4" ry="5" fill="#7a5533"/></g>'
    '<ellipse cx="93" cy="31" rx="8" ry="9" fill="#a7784b"/><ellipse cx="93" cy="32" rx="4" ry="5" fill="#7a5533"/>'
    '<rect x="16" y="24" width="88" height="82" rx="30" fill="#b58a5a"/><rect x="30" y="60" width="60" height="46" rx="22" fill="#9a7047"/>'
    '<rect x="40" y="63" width="40" height="16" rx="8" fill="#3b2a1e"/><ellipse cx="50" cy="71" rx="3" ry="2.2" fill="#5b4532"/><ellipse cx="70" cy="71" rx="3" ry="2.2" fill="#5b4532"/>'
    '<path d="M52 91q8 5 16 0" fill="none" stroke="#3b2a1e" stroke-width="3" stroke-linecap="round"/>'
    '<g class="eye"><circle cx="35" cy="50" r="4" fill="#2a1c12"/><circle cx="36.4" cy="48.6" r="1.3" fill="#fff"/></g>'
    '<g class="eye"><circle cx="85" cy="50" r="4" fill="#2a1c12"/><circle cx="86.4" cy="48.6" r="1.3" fill="#fff"/></g>'
)
CAPY_SHADOW = '<rect x="16" y="24" width="88" height="82" rx="30" fill="#b58a5a"/><ellipse cx="27" cy="31" rx="8" ry="9" fill="#a7784b"/><ellipse cx="93" cy="31" rx="8" ry="9" fill="#a7784b"/>'

GRADIENTS = (
    '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#030d0c"/><stop offset=".48" stop-color="#0a2423"/><stop offset="1" stop-color="#1f5750"/></linearGradient>'
    '<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c4f49"/><stop offset=".28" stop-color="#0e2d2a"/><stop offset="1" stop-color="#040d0b"/></linearGradient>'
    '<linearGradient id="haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a0d7c3" stop-opacity="0"/><stop offset="1" stop-color="#a0d7c3" stop-opacity=".13"/></linearGradient>'
    '<radialGradient id="halo"><stop offset=".04" stop-color="#e2f0c8" stop-opacity=".3"/><stop offset=".2" stop-color="#aadcbe" stop-opacity=".12"/><stop offset="1" stop-color="#96d2be" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="disc" cx=".35" cy=".35" r=".75"><stop offset="0" stop-color="#f7fae6"/><stop offset="1" stop-color="#dfe9c4"/></radialGradient>'
    '<radialGradient id="sheen"><stop offset="0" stop-color="#deeec8" stop-opacity=".2"/><stop offset="1" stop-color="#deeec8" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="fog"><stop offset="0" stop-color="#a8d6ba" stop-opacity="1"/><stop offset="1" stop-color="#a8d6ba" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="fly"><stop offset="0" stop-color="#fcffe2"/><stop offset=".1" stop-color="#e2f88c" stop-opacity=".95"/><stop offset=".32" stop-color="#c8ee73" stop-opacity=".34"/><stop offset=".62" stop-color="#c8ee73" stop-opacity=".09"/><stop offset="1" stop-color="#c8ee73" stop-opacity="0"/></radialGradient>'
)

# What moves besides the fireflies: rings on the water, Capy's slow bob, a blink, an ear.
MOTION = [
    ".r{transform-box:fill-box;transform-origin:center;animation:ring 6s linear infinite;opacity:0}",
    "@keyframes ring{0%{transform:scale(.62);opacity:0}14%{opacity:.5}100%{transform:scale(1.95);opacity:0}}",
    ".g{animation:glint 4.4s ease-in-out infinite alternate}@keyframes glint{from{opacity:.12}to{opacity:.62}}",
    ".bob{animation:bob 5.2s ease-in-out infinite alternate}@keyframes bob{to{transform:translateY(2.2px)}}",
    ".eye{transform-box:fill-box;transform-origin:center;animation:blink 6.4s infinite}",
    "@keyframes blink{0%,93%{transform:scaleY(1)}96%{transform:scaleY(.12)}99%,100%{transform:scaleY(1)}}",
    ".ear{transform-box:fill-box;transform-origin:50% 100%;animation:ear 9.5s infinite}",
    "@keyframes ear{0%,88%{transform:rotate(0)}91%{transform:rotate(-13deg)}94%{transform:rotate(5deg)}97%,100%{transform:rotate(0)}}",
]


def seeded(seed: int):
    """The same small generator the Ask page uses, so the scene is the same every time it is built."""
    state = [seed & 0xFFFFFFFF]

    def imul(a: int, b: int) -> int:
        return (a * b) & 0xFFFFFFFF

    def rand() -> float:
        state[0] = (state[0] + 0x6D2B79F5) & 0xFFFFFFFF
        s = state[0]
        t = imul(s ^ (s >> 15), 1 | s)
        t = ((t + imul(t ^ (t >> 7), 61 | t)) & 0xFFFFFFFF) ^ t
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296

    return rand


def grow(rand, x, y, angle, length, width, depth, out):
    bend = (rand() - 0.5) * 0.55
    mx, my = x + math.cos(angle + bend) * length * 0.55, y + math.sin(angle + bend) * length * 0.55
    ex, ey = x + math.cos(angle) * length, y + math.sin(angle) * length
    ax, ay, bx, by = (x + mx) / 2, (y + my) / 2, (mx + ex) / 2, (my + ey) / 2
    cx, cy = (ax + bx) / 2, (ay + by) / 2
    # Two halves of the same curve, the second thinner, so a limb narrows toward its branches.
    out["limbs"].append((x, y, ax, ay, cx, cy, width))
    out["limbs"].append((cx, cy, bx, by, ex, ey, max(0.9, width * 0.8)))
    if depth <= 0:
        tuft(rand, ex, ey, out, 1)
        return
    if depth <= 2:
        tuft(rand, cx, cy, out, 0.55)
    kids = 2 if depth >= 4 else 3 if rand() < 0.4 else 2
    for i in range(kids):
        a = angle + (i - (kids - 1) / 2) * (0.52 + rand() * 0.34) + (rand() - 0.5) * 0.3
        if depth <= 3:  # the thin outer branches sag toward the water
            down = math.atan2(math.sin(math.pi / 2 - a), math.cos(math.pi / 2 - a))
            a += down * (0.1 + rand() * 0.16)
        grow(rand, ex, ey, a, length * (0.66 + rand() * 0.17), max(0.9, width * 0.63), depth - 1, out)


def tuft(rand, x, y, out, fullness):
    """A spray of leaves at the end of a twig, wider than it is tall, with the odd strand hanging below it."""
    scale = 1.3
    for _ in range(round((7 + rand() * 6) * fullness)):
        distance = math.sqrt(rand()) * 21 * U * scale
        around = rand() * TAU
        leaf(rand, out, x + math.cos(around) * distance * 1.25, y + math.sin(around) * distance * 0.7 + distance * 0.3, scale)
    if rand() < 0.45 * fullness:
        strand = 3 + int(rand() * 5)
        sx = x + (rand() - 0.5) * 16 * U
        for i in range(strand):
            leaf(rand, out, sx + (rand() - 0.5) * 5 * U, y + (12 + i * 8.5) * U * scale, scale * 0.9)
        out["perches"].append((sx, y + (14 + strand * 8.5) * U * scale))
    out["perches"].append((x, y + 6 * U))


def leaf(rand, out, x, y, scale):
    half = (3.4 + rand() * 4.2) * U * scale
    thick = (1.5 + rand() * 1.5) * U * scale * 2
    turn = (rand() - 0.5) * 1.6 + 0.5
    out["leaves"].append((x, y, half, thick, turn, rand() < 0.2))


def ridge(rand, y0, scale):
    crowns, x = [], -30 * U
    while x < W + 30 * U:
        r = (8 + rand() * 17) * U * scale
        tall = 1.8 if rand() < 0.1 else 1
        crowns.append((x, y0 - r * (0.2 + rand() * 0.7) * tall, r * (0.95 + rand() * 0.5), r * (0.7 + rand() * 0.4) * tall))
        x += r * (0.7 + rand() * 0.8)
    return crowns


def blobs(crowns, squash=1.0, mirror=None) -> str:
    """Ellipses as one path. `mirror` is the waterline to flip them across, for the reflection."""
    parts = []
    for x, y, rx, ry in crowns:
        if mirror is not None:
            y = mirror + (mirror - y) * squash
            ry *= squash
        parts.append(f"M{n(x - rx)} {n(y)}a{n(rx)} {n(ry)} 0 1 0 {n(rx * 2)} 0a{n(rx)} {n(ry)} 0 1 0 {n(-rx * 2)} 0")
    return "".join(parts)


def pull(t: float) -> float:
    """How far each firefly is from the common beat: 1 on its own, 0 in step with the rest."""
    if t < 5:
        return 1.0
    if t < 12:
        return 0.5 + 0.5 * math.cos(math.pi * (t - 5) / 7)
    if t < 22:
        return 0.0
    return 0.5 - 0.5 * math.cos(math.pi * (t - 22) / 6)


def flashes(lag: float) -> list[float]:
    """When a firefly that starts `lag` radians off the beat flashes during the loop."""
    pace = TAU / BEAT
    phase = lambda t: pace * t + lag * pull(t)  # noqa: E731
    times, step, t = [], 0.01, 0.0
    before = math.floor(phase(0) / TAU)
    while t < LOOP:
        after = math.floor(phase(t + step) / TAU)
        if after != before:
            low, high = t, t + step
            for _ in range(30):
                mid = (low + high) / 2
                if math.floor(phase(mid) / TAU) == before:
                    low = mid
                else:
                    high = mid
            times.append(high)
            before = after
        t += step
    return times


def keyframes(name: str, lag: float, rest: float, peak: float) -> str:
    """One firefly's brightness over the loop: a quick rise at each flash, then a slower fade."""
    knots = []
    for t in flashes(lag):
        knots += [(t - 0.16, rest), (t, peak), (t + 0.2, rest + (peak - rest) * 0.4), (t + 0.6, rest)]
    knots = sorted(((t % LOOP), v) for t, v in knots)

    def at(time: float) -> float:
        earlier = max((k for k in knots if k[0] <= time), default=(knots[-1][0] - LOOP, knots[-1][1]))
        later = min((k for k in knots if k[0] > time), default=(knots[0][0] + LOOP, knots[0][1]))
        span = later[0] - earlier[0]
        return earlier[1] if span <= 0 else earlier[1] + (later[1] - earlier[1]) * (time - earlier[0]) / span

    edge = at(0.0)
    stops = [(0.0, edge)] + [k for k in knots if 0 < k[0] < LOOP] + [(LOOP, edge)]
    body = "".join(f"{f'{t / LOOP * 100:.2f}'.rstrip('0').rstrip('.')}%{{opacity:{f'{v:.2f}'.lstrip('0').rstrip('0') or '0'}}}" for t, v in stops)
    return f"@keyframes {name}{{{body}}}"


def build() -> str:
    rand = seeded(20261225)
    stars = [(rand() * W, rand() * (HORIZON - 46 * U), 0.5 + rand() * 0.9, 0.12 + rand() * rand() * 0.6) for _ in range(84)]
    mists = [(rand() * W, HORIZON + (4 + rand() * 30) * U, 7 + rand() * 6, (16 + rand() * 16) * U, 0.05 + rand() * 0.05) for _ in range(5)]
    far, near = ridge(rand, HORIZON - 3 * U, 1.3), ridge(rand, HORIZON + 1, 0.82)

    tree = {"limbs": [], "leaves": [], "perches": []}
    grow(rand, W * 0.045, HORIZON + H * 0.05, -math.pi / 2 + 0.34, H * 0.27, 27 * U, 5, tree)

    # Fireflies: most at home in the tree, some low over the far bank, a few wandering over the water.
    flies = []
    roost = [p for p in tree["perches"] if 12 < p[0] < W * 0.49 and 36 < p[1] < HORIZON - 10]
    for _ in range(min(17, len(roost))):
        x, y = roost.pop(int(rand() * len(roost)))
        flies.append((x, y, 1.0))
    for _ in range(6):
        flies.append((W * (0.1 + rand() * 0.84), HORIZON - (5 + rand() * 20) * U, 0.6))
    while len(flies) < 28:
        flies.append((W * (0.14 + rand() * 0.36), HORIZON - 130 + rand() * 190, 0.85))
    cx, line, size = CAPY
    face_box = (cx - size * 0.48, line - size * 0.72, cx + size * 0.48, line + size * 0.2)
    flies = [f for f in flies if not (face_box[0] < f[0] < face_box[2] and face_box[1] < f[1] < face_box[3])]

    shore = W * 0.16  # the near bank: no light plays on the water left of it
    glints = []
    for _ in range(96):
        depth = rand() ** 1.7
        x = shore + rand() * (W - shore)
        y = HORIZON + 5 + depth * (H - HORIZON - 12)
        length = (8 + rand() * 34) * U * (0.45 + depth * 1.3)
        lit = math.exp(-(((x - MOON[0]) / (46 + depth * 150)) ** 2))  # the moon's path on the water
        glints.append((x, y, length, depth, lit, rand()))

    out = []
    add = out.append
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 83 {W} 406" width="{W}" height="406" role="img" aria-labelledby="t d">')
    add(f"<title id=\"t\">{NAME}. {LINE}</title>")
    add('<desc id="d">A capybara rests chin-deep in a river at night under a leaning tree. Fireflies in the tree blink out of step, then fall into rhythm and flash together.</desc>')

    # Styles: what moves. Each firefly gets its own keyframes below.
    css = [
        ".f{animation-duration:28s;animation-timing-function:linear;animation-iteration-count:infinite}",
        ".w{animation:9s ease-in-out infinite alternate}",
        "@keyframes w0{to{transform:translate(7px,-5px)}}@keyframes w1{to{transform:translate(-8px,4px)}}"
        "@keyframes w2{to{transform:translate(5px,6px)}}@keyframes w3{to{transform:translate(-6px,-7px)}}"
        "@keyframes w4{to{transform:translate(38px,-14px)}}@keyframes w5{to{transform:translate(-44px,12px)}}",
        *MOTION,
    ]
    marks = []
    for i, (x, y, strength) in enumerate(flies):
        lag = (rand() * 2 - 1) * math.pi
        rest, peak = 0.05 * strength, (0.8 + rand() * 0.2) * strength
        css.append(keyframes(f"b{i}", lag, rest, peak))
        css.append(f".f{i}{{animation-name:b{i};opacity:{f'{rest:.2f}'.lstrip('0')}}}")
        radius = (13 + rand() * 8) * (0.8 if strength < 0.7 else 1)
        wander = int(rand() * 4) if strength != 0.85 else 4 + int(rand() * 2)
        pace = 7 + rand() * 6 if strength != 0.85 else 14 + rand() * 8
        marks.append(
            f'<g class="w" style="animation-name:w{wander};animation-duration:{pace:.1f}s;animation-delay:-{rand() * 9:.1f}s">'
            f'<circle class="f f{i}" cx="{n(x)}" cy="{n(y)}" r="{n(radius)}" fill="url(#fly)"/></g>'
        )
    css.append("@media (prefers-reduced-motion:reduce){*{animation:none!important}.f{opacity:.5}.r{opacity:.28}}")
    add("<style>" + "".join(css) + "</style>")

    add(
        "<defs>"
        f'<clipPath id="frame"><rect y="83" width="{W}" height="406" rx="28"/></clipPath>'
        f'<clipPath id="above"><rect width="{W}" height="{CAPY[1]}"/></clipPath>'
        f'<clipPath id="below"><rect y="{CAPY[1]}" width="{W}" height="{H - CAPY[1]}"/></clipPath>'
        f'<clipPath id="river"><rect y="{HORIZON}" width="{W}" height="{H - HORIZON}"/></clipPath>'
        + GRADIENTS
        + "</defs>"
    )
    add('<g clip-path="url(#frame)">')

    # Sky, stars, moon, and the mist where the far bank meets the sky.
    add(f'<rect width="{W}" height="{HORIZON + 1}" fill="url(#sky)"/>')
    add('<g fill="#e3f0e2">' + "".join(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" opacity="{a:.2f}"/>' for x, y, r, a in stars) + "</g>")
    mx, my, mr = MOON
    add(f'<circle cx="{mx}" cy="{my}" r="{mr * 16}" fill="url(#halo)"/><circle cx="{mx}" cy="{my}" r="{mr}" fill="url(#disc)"/>')
    add(f'<rect y="{n(HORIZON - 60 * U)}" width="{W}" height="{n(60 * U)}" fill="url(#haze)"/>')
    add(f'<path fill="#123a35" d="{blobs(far)}M0 {n(HORIZON - 9 * U)}h{W}v{n(9 * U + 1)}h-{W}z"/>')
    add(f'<path fill="#071a17" d="{blobs(near)}M0 {n(HORIZON - 5 * U)}h{W}v{n(5 * U + 1)}h-{W}z"/>')

    # Water, with the far bank upside down in it, the moon's glow, and mist lying on it.
    add(f'<rect y="{HORIZON}" width="{W}" height="{H - HORIZON}" fill="url(#water)"/>')
    add(f'<path clip-path="url(#river)" fill="#06150f" opacity=".55" d="{blobs(far, 0.62, HORIZON)}M0 {HORIZON}h{W}v{n(10 * U)}h-{W}z"/>')
    add(f'<ellipse clip-path="url(#river)" cx="{mx}" cy="{HORIZON}" rx="{n(58 * U * 1.5)}" ry="{n(58 * U * 3.6)}" fill="url(#sheen)"/>')
    add("".join(f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(r * wide)}" ry="{n(r)}" fill="url(#fog)" opacity="{a:.2f}"/>' for x, y, wide, r, a in mists))

    still, lively = [], []
    for x, y, length, depth, lit, pick in glints:
        if lit > 0.3 and pick < 0.75:
            lively.append(f'<path class="g" style="animation-delay:-{pick * 9:.1f}s" d="M{n(x - length / 2)} {n(y)}h{n(length)}" stroke-width="{n(0.9 + depth * 1.3)}"/>')
        else:
            still.append((f"M{n(x - length / 2)} {n(y)}h{n(length)}", 0.05 + depth * 0.09 + lit * 0.2))
    add('<g stroke="#bfe8d6" stroke-linecap="round" fill="none">' + "".join(f'<path d="{d}" opacity="{a:.2f}" stroke-width="1"/>' for d, a in still) + "</g>")
    add('<g stroke="#eef5d8" stroke-linecap="round" fill="none">' + "".join(lively) + "</g>")

    # The near bank and the tree that leans out from it.
    add(
        f'<path fill="#040a07" d="M0 {n(HORIZON - 6 * U)}Q{n(W * 0.07)} {n(HORIZON + 2 * U)} {n(W * 0.105)} {n(HORIZON + H * 0.06)}'
        f'Q{n(W * 0.14)} {n(HORIZON + H * 0.2)} {n(W * 0.1)} {H}H0z"/>'
    )
    add('<g stroke="#040a07" stroke-linecap="round" fill="none">' + "".join(
        f'<path d="M{n(a)} {n(b)}Q{n(c)} {n(d)} {n(e)} {n(f)}" stroke-width="{n(w)}"/>' for a, b, c, d, e, f, w in tree["limbs"]
    ) + "</g>")
    for lit, colour in ((False, "#050d09"), (True, "#0f2a1f")):
        by_width: dict[int, list[tuple[int, int, int, int]]] = {}
        for x, y, half, thick, turn, bright in tree["leaves"]:
            if bright != lit:
                continue
            dx, dy = math.cos(turn) * half, math.sin(turn) * half
            by_width.setdefault(round(thick), []).append((round(x - dx), round(y - dy), round(dx * 2), round(dy * 2)))
        paths = []
        for w, strokes in sorted(by_width.items()):
            d, px, py = [], 0, 0
            for x, y, dx, dy in strokes:  # each leaf is written relative to the end of the one before
                d.append(f"m{x - px} {y - py}l{dx} {dy}")
                px, py = x + dx, y + dy
            paths.append(f'<path stroke-width="{w}" d="{"".join(d).replace(" -", "-")}"/>')
        add(f'<g stroke="{colour}" stroke-linecap="round" fill="none">' + "".join(paths) + "</g>")

    # Capy, shape for shape from the original drawing, chin-deep: the water hides everything below the line.
    cx, line, size = CAPY
    scale = size / 120
    left, top = cx - size / 2, line - 97 * scale
    add(f'<g clip-path="url(#below)" opacity=".13"><g transform="translate({n(left)} {n(line + 97 * scale * 0.6)}) scale({scale:.3f} {-scale * 0.6:.3f})">{CAPY_SHADOW}</g></g>')
    add(f'<g clip-path="url(#above)"><g class="bob"><g transform="translate({n(left)} {n(top)}) scale({scale:.3f})">{CAPY_ART}</g></g></g>')
    half = 44 * scale
    add(f'<path d="M{n(cx - half - 6)} {n(line + 1)}q{n(half + 6)} 7 {n(half * 2 + 12)} 0" stroke="#d5ecd0" stroke-width="1.6" fill="none" opacity=".55" stroke-linecap="round"/>')
    add('<g stroke="#d5ecd0" stroke-width="1.4" fill="none">' + "".join(
        f'<ellipse class="r" style="animation-delay:-{delay}s" cx="{cx}" cy="{n(line + 4)}" rx="{n(half * 1.05)}" ry="{n(half * 0.15)}"/>' for delay in (0, 2, 4)
    ) + "</g>")

    add("".join(marks))

    # Use a short line of type to keep the role legible on a phone.
    add(f'<circle cx="547" cy="144" r="6" fill="#c8ee73"/><path fill="#c8ee73" d="{face("body", 500).path("LENOVO  /  MALAYSIA", 23, 568, 152, tracking=3)}"/>')
    add(f'<path fill="#f1f6ea" d="{face("display", 600).path(NAME, 91, 534, 241)}"/>')
    add(f'<path fill="#dfe8d8" d="{face("body", 400).path(LINE, 48, 537, 304)}"/>')
    add("</g></svg>")
    return "".join(out)


STRIP_W, STRIP_H, STRIP_HORIZON = 1200, 250, 80
STRIP_CAPY = (1040, 184, 150)
STRIP_WORDS = ("Ask WJ with Capy", "In English or Chinese, with sources.")


def strip() -> str:
    """The closing strip: the same river and Capy, and the words that send a reader on to the chat."""
    width, height, horizon = STRIP_W, STRIP_H, STRIP_HORIZON
    cx, line, size = STRIP_CAPY
    rand = seeded(20261226)
    stars = [(rand() * width, rand() * (horizon - 24), 0.5 + rand() * 0.8, 0.12 + rand() * rand() * 0.5) for _ in range(36)]
    far, near = ridge(rand, horizon - 2, 1.0), ridge(rand, horizon + 1, 0.6)
    flies = [(60 + rand() * 860, horizon - 5 - rand() * 14, 0.6) for _ in range(5)]
    flies += [(cx - 190 + rand() * 330, 98 + rand() * 50, 0.9) for _ in range(9)]
    box = (cx - size * 0.5, line - size * 0.75, cx + size * 0.5, line + 30)
    flies = [f for f in flies if not (box[0] < f[0] < box[2] and box[1] < f[1] < box[3])]
    glints = [(rand() * width, horizon + 6 + (rand() ** 1.6) * (height - horizon - 14), (8 + rand() * 30) * U, rand()) for _ in range(54)]

    css = [
        ".f{animation-duration:28s;animation-timing-function:linear;animation-iteration-count:infinite}",
        ".w{animation:9s ease-in-out infinite alternate}",
        "@keyframes w0{to{transform:translate(7px,-5px)}}@keyframes w1{to{transform:translate(-8px,4px)}}"
        "@keyframes w2{to{transform:translate(18px,-8px)}}@keyframes w3{to{transform:translate(-20px,7px)}}",
        *MOTION,
    ]
    marks = []
    for i, (x, y, strength) in enumerate(flies):
        rest, peak = 0.05 * strength, (0.8 + rand() * 0.2) * strength
        css.append(keyframes(f"b{i}", (rand() * 2 - 1) * math.pi, rest, peak))
        css.append(f".f{i}{{animation-name:b{i};opacity:{f'{rest:.2f}'.lstrip('0')}}}")
        marks.append(
            f'<g class="w" style="animation-name:w{int(rand() * 4)};animation-duration:{8 + rand() * 7:.1f}s;animation-delay:-{rand() * 9:.1f}s">'
            f'<circle class="f f{i}" cx="{n(x)}" cy="{n(y)}" r="{n((12 + rand() * 7) * (0.8 if strength < 0.7 else 1))}" fill="url(#fly)"/></g>'
        )
    css.append("@media (prefers-reduced-motion:reduce){*{animation:none!important}.f{opacity:.5}.r{opacity:.28}}")

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-labelledby="t d">',
        f'<title id="t">{" ".join(STRIP_WORDS)}</title>',
        '<desc id="d">The same river at night. The capybara rests chin-deep at the right, with a few fireflies around it.</desc>',
        "<style>" + "".join(css) + "</style>",
        "<defs>"
        f'<clipPath id="frame"><rect width="{width}" height="{height}" rx="28"/></clipPath>'
        f'<clipPath id="above"><rect width="{width}" height="{line}"/></clipPath>'
        f'<clipPath id="below"><rect y="{line}" width="{width}" height="{height - line}"/></clipPath>'
        f'<clipPath id="river"><rect y="{horizon}" width="{width}" height="{height - horizon}"/></clipPath>'
        + GRADIENTS
        + "</defs>",
        '<g clip-path="url(#frame)">',
        f'<rect width="{width}" height="{horizon + 1}" fill="url(#sky)"/>',
        '<g fill="#e3f0e2">' + "".join(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" opacity="{a:.2f}"/>' for x, y, r, a in stars) + "</g>",
        f'<rect y="{horizon - 30}" width="{width}" height="30" fill="url(#haze)"/>',
        f'<path fill="#123a35" d="{blobs(far)}M0 {horizon - 5}h{width}v6h-{width}z"/>',
        f'<path fill="#071a17" d="{blobs(near)}M0 {horizon - 3}h{width}v4h-{width}z"/>',
        f'<rect y="{horizon}" width="{width}" height="{height - horizon}" fill="url(#water)"/>',
        f'<path clip-path="url(#river)" fill="#06150f" opacity=".5" d="{blobs(far, 0.6, horizon)}M0 {horizon}h{width}v5h-{width}z"/>',
        '<g stroke="#bfe8d6" stroke-linecap="round" fill="none">'
        + "".join(
            f'<path {"class=\"g\" style=\"animation-delay:-" + format(pick * 9, ".1f") + "s\" " if pick < 0.16 else ""}d="M{n(x - length / 2)} {n(y)}h{n(length)}" opacity="{0.06 + (y - horizon) / (height - horizon) * 0.12:.2f}" stroke-width="1"/>'
            for x, y, length, pick in glints
        )
        + "</g>",
    ]
    scale = size / 120
    left, top, half = cx - size / 2, line - 97 * scale, 44 * scale
    out += [
        f'<g clip-path="url(#below)" opacity=".13"><g transform="translate({n(left)} {n(line + 97 * scale * 0.6)}) scale({scale:.3f} {-scale * 0.6:.3f})">{CAPY_SHADOW}</g></g>',
        f'<g clip-path="url(#above)"><g class="bob"><g transform="translate({n(left)} {n(top)}) scale({scale:.3f})">{CAPY_ART}</g></g></g>',
        f'<path d="M{n(cx - half - 6)} {n(line + 1)}q{n(half + 6)} 6 {n(half * 2 + 12)} 0" stroke="#d5ecd0" stroke-width="1.5" fill="none" opacity=".55" stroke-linecap="round"/>',
        '<g stroke="#d5ecd0" stroke-width="1.3" fill="none">'
        + "".join(f'<ellipse class="r" style="animation-delay:-{delay}s" cx="{cx}" cy="{n(line + 4)}" rx="{n(half * 1.05)}" ry="{n(half * 0.15)}"/>' for delay in (0, 2, 4))
        + "</g>",
        "".join(marks),
        f'<path fill="#f1f6ea" d="{face("display", 600).path(STRIP_WORDS[0], 62, 64, 154)}"/>',
        f'<path fill="#dfe8d8" d="{face("body", 400).path(STRIP_WORDS[1], 40, 66, 208)}"/>',
        "</g></svg>",
    ]
    return "".join(out)


if __name__ == "__main__":
    import sys
    from pathlib import Path

    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent.parent / "assets" / "river.svg"
    svg = build()
    target.write_text(svg, encoding="utf-8")
    print(f"{target}: {len(svg) / 1024:.0f} KB")
