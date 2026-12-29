"""Text as outlines.

GitHub shows a README's SVG files as images, where a web font cannot load. So every word in the artwork is
set here from the font files and written into the SVG as plain shapes, with the font's own kerning.
"""

from __future__ import annotations

import io
from functools import lru_cache
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

FONTS = Path(__file__).parent / "fonts"
FILES = {
    "display": FONTS / "space-grotesk-latin-wght-normal.woff2",  # Space Grotesk, OFL
    "body": FONTS / "dm-sans-latin-wght-normal.woff2",  # DM Sans, OFL
}


def number(value: float) -> str:
    text = f"{value:.1f}"
    return text[:-2] if text.endswith(".0") else text


class Face:
    def __init__(self, family: str, weight: int):
        font = instancer.instantiateVariableFont(TTFont(FILES[family]), {"wght": weight})
        font.flavor = None
        data = io.BytesIO()
        font.save(data)
        self.font = font
        self.shaper = hb.Font(hb.Face(data.getvalue()))
        self.upem = font["head"].unitsPerEm
        self.glyphs = font.getGlyphSet()
        self.order = font.getGlyphOrder()
        self.cmap = font.getBestCmap()

    def shape(self, text: str):
        missing = sorted({c for c in text if ord(c) not in self.cmap and c != " "})
        if missing:
            raise ValueError(f"the font has no shape for {missing!r} in {text!r}")
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        hb.shape(self.shaper, buffer, {"kern": True, "liga": True})
        return buffer.glyph_infos, buffer.glyph_positions

    def width(self, text: str, size: float, tracking: float = 0) -> float:
        _, positions = self.shape(text)
        return sum(p.x_advance for p in positions) * size / self.upem + tracking * max(0, len(positions) - 1)

    def path(self, text: str, size: float, x: float, y: float, anchor: str = "start", tracking: float = 0) -> str:
        """The outline of `text` with its baseline at y, as the `d` of one SVG path."""
        infos, positions = self.shape(text)
        scale = size / self.upem
        if anchor != "start":
            total = self.width(text, size, tracking)
            x -= total if anchor == "end" else total / 2
        parts = []
        for info, position in zip(infos, positions, strict=True):
            pen = SVGPathPen(self.glyphs, ntos=number)
            placed = TransformPen(pen, (scale, 0, 0, -scale, x + position.x_offset * scale, y - position.y_offset * scale))
            self.glyphs[self.order[info.codepoint]].draw(placed)
            parts.append(pen.getCommands())
            x += position.x_advance * scale + tracking
        return "".join(parts)

    def wrap(self, text: str, size: float, limit: float) -> list[str]:
        lines, line = [], ""
        for word in text.split():
            trial = f"{line} {word}".strip()
            if line and self.width(trial, size) > limit:
                lines.append(line)
                line = word
            else:
                line = trial
        return lines + [line] if line else lines


@lru_cache(maxsize=None)
def face(family: str, weight: int) -> Face:
    return Face(family, weight)
