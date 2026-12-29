"""Small, local README badges and a rotating headline. No requests to tracking services."""

from html import escape
from math import ceil

from cards import CAPY
from lettering import face

QUESTIONS = (
    "Can a question become a SQL query?",
    "Which drives might fail next?",
    "Which loans need a closer look?",
)

# Name, left label, value, background, foreground, icon.
BADGES = (
    ("portfolio", "Portfolio", "Live Site", "#f59e0b", "#141820", "globe"),
    ("ask", "Ask WJ", "Chat", "#0d7164", "white", "talk"),
    ("linkedin", "LinkedIn", "Connect", "#0a66c2", "white", "in"),
    ("location", "Location", "Malaysia", "#27334c", "white", "pin"),
    ("focus", "Current Focus", "AI Agents", "#67e8f9", "#111827", ""),
    ("projects", "Projects", "22", "#f59e0b", "#141820", ""),
    ("dashboards", "Dashboards", "4", "#f59e0b", "#141820", ""),
)
LANGUAGES = (
    ("Python", "#ffda5b"), ("SQL", "#70bdfc"), ("Java", "#ff914d"),
    ("Rust", "#ffb094"), ("Bash", "#8bdaa1"), ("R", "#89b4ff"),
    ("PowerShell", "#78d6ff"), ("SAS", "#b8a6ff"),
)

ICONS = {
    "globe": '<circle cx="8" cy="8" r="6.5"/><ellipse cx="8" cy="8" rx="3" ry="6.5"/><path d="M1.5 8h13"/>',
    "talk": '<path d="M3 2h10q2 0 2 2v6q0 2-2 2H8l-4 3v-3H3q-2 0-2-2V4q0-2 2-2Z"/><path d="M4 6h8M4 9h5"/>',
    "in": '<path stroke="none" fill="white" d="M1 5h3v10H1zm5 0h3v1.5C10 4 15 4 15 8.5V15h-3V9q0-3-3 0v6H6Z"/><circle fill="white" stroke="none" cx="2.5" cy="2.2" r="1.7"/>',
    "pin": '<path d="M8 15Q2.5 9.5 2.5 6.5a5.5 5.5 0 1 1 11 0Q13.5 9.5 8 15Z"/><circle cx="8" cy="6.4" r="1.9"/>',
}


def svg(width, height, title, drawing):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title>{drawing}</svg>')


def headline():
    """Clip text letter by letter, with a complete static question for reduced motion."""
    font = face("display", 600)
    width, height, size = 620, 52, 29
    css = [
        ".line{fill:#ab5900;opacity:0;animation:show 15s infinite}",
        "@media(prefers-color-scheme:dark){.line{fill:#ffb337}}",
        "@keyframes show{0%,33.32%{opacity:1}33.33%,100%{opacity:0}}",
    ]
    groups = []
    for i, question in enumerate(QUESTIONS):
        left = (width - font.width(question, size)) / 2
        assert left > 8
        # Start with a complete first line. The cursor advances at actual glyph boundaries.
        delay = 5 * i - 16.8
        cuts = [round(left + (font.width(question[:j], size) if j else 0) + 1, 1) for j in range(len(question)+1)]
        mask = "".join(f"{11*j/(len(cuts)-1):.3f}%{{clip-path:inset(0 {width-x:.1f}px 0 0)}}"
                       for j, x in enumerate(cuts))
        cursor = "".join(f"{11*j/(len(cuts)-1):.3f}%{{transform:translateX({x:.1f}px)}}"
                         for j, x in enumerate(cuts))
        css.extend([
            f".q{i},.q{i} .type,.q{i} .cursor{{animation-delay:{delay:.1f}s!important}}",
            f".q{i} .type{{animation:mask{i} 15s step-end infinite}}",
            f".q{i} .cursor{{animation:cursor{i} 15s step-end infinite}}",
            f"@keyframes mask{i}{{{mask}100%{{clip-path:inset(0 0 0 0)}}}}",
            f"@keyframes cursor{i}{{{cursor}100%{{transform:translateX({cuts[-1]}px)}}}}",
        ])
        groups.append(f'<g class="line q{i}"><g class="type"><rect width="620" height="52" opacity="0"/><path d="{font.path(question, size, left, 36)}"/></g>'
                      '<rect class="cursor" x="1" y="12" width="2" height="29"/></g>')
    css.append("@media(prefers-reduced-motion:reduce){.line,.line *{animation:none!important}.q0{opacity:1}.line rect{display:none}}")
    return svg(width, height, " ".join(QUESTIONS), "<style>" + "".join(css) + "</style>" + "".join(groups))


def badge(label, value, bg, fg, icon):
    font = face("body", 600)
    start = 25 if icon else 8
    split = ceil(start + font.width(label, 11.5) + 8)
    width = split + 16 + ceil(font.width(value, 11.5))
    parts = [
        f'<path fill="#11151e" d="M0 0h{split}v22H0Z"/>',
        f'<path fill="{bg}" d="M{split} 0H{width}v22H{split}Z"/>',
        f'<path fill="white" d="{font.path(label, 11.5, start, 15)}"/>',
        f'<path fill="{fg}" d="{font.path(value, 11.5, split+8, 15)}"/>',
    ]
    if icon:
        parts.append('<g transform="translate(6 4) scale(.86)" stroke="white" stroke-width="1.45" stroke-linejoin="round" fill="none">'
                     + ICONS[icon] + '</g>')
    return svg(width, 22, f"{label} · {value}", "".join(parts))


def language(name, colour):
    font = face("body", 600)
    width = 30 + ceil(font.width(name, 12))
    return svg(width, 23, name, (
        f'<path fill="#11151e" d="M0 0H{width}V23H0Z"/>'
        f'<path d="M6 8l4 3.5L6 15m6 0h5" fill="none" stroke="{colour}" stroke-width="1.8"/>'
        f'<path fill="white" d="{font.path(name, 12, 22, 16)}"/>'
    ))


def assets():
    out = {"headline.svg": headline(), "capy.svg": svg(120, 120, "Capy", CAPY)}
    for name, *spec in BADGES:
        out[f"badge-{name}.svg"] = badge(*spec)
    for name, colour in LANGUAGES:
        out[f"lang-{name.lower()}.svg"] = language(name, colour)
    return out
