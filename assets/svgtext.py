"""Text as SVG outlines, in the portfolio's three typefaces.

GitHub serves README images as plain files, so an SVG there can't load web
fonts: any <text> would fall back to whatever the viewer has. Drawing every
string as paths keeps Big Shoulders Display, Geist and Geist Mono intact.

The fonts are the OFL variable files from github.com/google/fonts, kept in
assets/fonts/ (not committed) and used only when building:

    curl -sfLo 'assets/fonts/BigShouldersDisplay[wght].ttf' \\
      'https://raw.githubusercontent.com/google/fonts/main/ofl/bigshouldersdisplay/BigShouldersDisplay%5Bwght%5D.ttf'
    (and geist/Geist[wght].ttf, geistmono/GeistMono[wght].ttf the same way)
"""
from functools import lru_cache
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

FONT_DIR = Path(__file__).resolve().parent / "fonts"
FONTS = {
    "display": ("BigShouldersDisplay[wght].ttf", 900),
    "sans": ("Geist[wght].ttf", 400),
    "sans500": ("Geist[wght].ttf", 500),
    "mono": ("GeistMono[wght].ttf", 400),
    "mono500": ("GeistMono[wght].ttf", 500),
}


def _num(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


@lru_cache(maxsize=None)
def _font(name):
    file, weight = FONTS[name]
    font = TTFont(FONT_DIR / file)
    if "fvar" in font:
        font = instancer.instantiateVariableFont(font, {"wght": weight})
    return font, font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm, font["hmtx"]


def text_path(s, font, size, x, y, tracking=0.0, anchor="start"):
    """Outline `s` with its baseline at y. Returns (path d, advance width).

    tracking is extra space after each character, in ems; anchor is "start",
    "middle" or "end" and says which part of the run sits at x."""
    f, glyphs, cmap, upm, hmtx = _font(font)
    scale = size / upm
    names = []
    for ch in s:
        if ord(ch) not in cmap:
            raise KeyError(f"{font} has no glyph for {ch!r}")
        names.append(cmap[ord(ch)])
    advances = [hmtx[n][0] * scale for n in names]
    width = sum(advances) + tracking * size * (len(names) - 1)
    cx = x - {"start": 0, "middle": width / 2, "end": width}[anchor]
    pen = SVGPathPen(glyphs, ntos=_num)
    for name, adv in zip(names, advances):
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, cx, y)))
        cx += adv + tracking * size
    return pen.getCommands(), width
