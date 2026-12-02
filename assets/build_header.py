"""The profile header: the portfolio's ID badge on its lanyard, swinging by
itself, beside my name.

GitHub runs no script, so the badge can't be dragged here; it swings on a CSS
animation inside the SVG instead, and holds still for prefers-reduced-motion.
Every string is drawn as outlines (svgtext.py). The badge's layout is measured
from the portfolio's own badge at a 340 px card, the gyroids use the same
formula and palettes as the portfolio's js/gyroid.js, and the barcode comes
from the portfolio's Code 128 encoder.

    python3 build_header.py     (needs ~/Documents/portfolio and node)
"""
import base64
import io
import json
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

from svgtext import text_path

HERE = Path(__file__).resolve().parent
PORTFOLIO = Path.home() / "Documents" / "portfolio"

W, H = 1600, 760
BLACK, BONE, MUTED, RED, RED_DEEP = "#000", "#f1eee8", "#8c8a85", "#ff2a1f", "#c81a12"

# The lanyard: anchored above the top edge, swinging about that point.
AX, AY, STRAP = 330, -40, 200
CARD_W, CARD_H = 340, 516.8          # the portfolio's badge at a 340 px card

# Gyroid palettes, as in js/gyroid.js
Z_MID = 0.78
BADGE = dict(strut=(241, 238, 232, 255), rim=(255, 42, 31), rim_alpha=230, edge=0.2, thickness=0.34)
FIELD = dict(strut=(110, 10, 6, 120), rim=(255, 42, 31), rim_alpha=90, edge=0.24, thickness=0.3)


def gyroid_png(px_w, px_h, rad_per_px, pal, phase=0.0):
    """sin x·cos y + sin y·cos z + sin z·cos x = 0, drawn as the |f| < t band
    with a red rim, as a base64 PNG data URI."""
    x = np.arange(px_w) * rad_per_px + phase
    y = np.arange(px_h) * rad_per_px + phase
    X, Y = np.meshgrid(x, y)
    f = np.abs(np.sin(X) * np.cos(Y) + np.sin(Y) * math.cos(Z_MID) + math.sin(Z_MID) * np.cos(X))
    t, e = pal["thickness"], pal["edge"]
    out = np.zeros((px_h, px_w, 4), np.uint8)
    strut = f < t
    rim = (f >= t) & (f < t + e)
    out[strut] = pal["strut"]
    k = 1 - (f[rim] - t) / e
    out[rim, :3] = pal["rim"]
    out[rim, 3] = (k * k * pal["rim_alpha"]).astype(np.uint8)
    buf = io.BytesIO()
    Image.fromarray(out, "RGBA").save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def barcode_widths(text):
    js = f'import("{PORTFOLIO / "js/code128.js"}").then(m => console.log(JSON.stringify(m.encode128B({json.dumps(text)}))))'
    return json.loads(subprocess.check_output(["node", "-e", js], text=True))


def path(d, fill, extra=""):
    return f'<path d="{d}" fill="{fill}"{extra}/>'


def label(s, font, size, x, y, fill, **kw):
    d, w = text_path(s, font, size, x, y, **kw)
    return path(d, fill), w


# ── the badge, drawn with its card's top-left corner at (0, 0) ───────────────
def badge():
    p = []
    # face
    p.append(f'<rect width="{CARD_W}" height="{CARD_H}" rx="16" fill="url(#face)"/>')
    p.append(f'<rect width="{CARD_W}" height="{CARD_H}" rx="16" fill="url(#glow-red)"/>')
    p.append(f'<rect width="{CARD_W}" height="{CARD_H}" rx="16" fill="url(#glow-white)"/>')
    p.append(f'<rect x=".75" y=".75" width="{CARD_W - 1.5}" height="{CARD_H - 1.5}" rx="15.5" fill="none" stroke="#2f2f2f" stroke-width="1.5"/>')
    p.append('<rect x="149" y="10" width="42" height="8" rx="4" fill="#000"/>')

    # top row: "Portfolio" and the pill (the header links to the portfolio)
    p.append(label("Portfolio", "sans500", 17.99, 26.5, 55.8, BONE)[0])
    pill_d, pill_w = text_path("Visit ↗", "mono", 13.29, 0, 0)
    px = CARD_W - 25.5 - (pill_w + 2 * 9.97)
    p.append(f'<rect x="{px:.1f}" y="36.5" width="{pill_w + 19.94:.1f}" height="25.6" rx="12.8" fill="none" stroke="{BONE}" stroke-opacity=".28"/>')
    p.append(label("Visit ↗", "mono", 13.29, px + 9.97, 53.8, BONE)[0])

    # the window: a gyroid slice drifting one period sideways, on a loop
    wx, wy, ww, wh = 26.5, 76.2, 287, 228.2
    rad_per_unit = 4.4 * math.pi / ww
    period = 2 * math.pi / rad_per_unit
    res = 2.4
    img = gyroid_png(int((ww + period) * res) + 2, int(wh * res) + 1, rad_per_unit / res, BADGE)
    p.append(f'<clipPath id="win"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="10"/></clipPath>')
    p.append(f'<g clip-path="url(#win)"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="#050505"/>'
             f'<g class="drift"><image x="{wx}" y="{wy}" width="{(int((ww + period) * res) + 2) / res:.2f}" '
             f'height="{(int(wh * res) + 1) / res:.2f}" preserveAspectRatio="none" href="{img}"/></g></g>')
    p.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="10" fill="none" stroke="#fff" stroke-opacity=".06"/>')
    # window labels
    lw = text_path("Live gyroid", "mono", 12.2, 0, 0)[1]
    lx = wx + ww - 7.8 - (lw + 12.2 * (1 + .55 + .45))
    p.append(f'<rect x="{lx:.1f}" y="83.5" width="{lw + 12.2 * 2.0:.1f}" height="19.7" rx="4" fill="#000" fill-opacity=".55"/>')
    p.append(f'<circle cx="{lx + 6.1 + 3.35:.1f}" cy="92.6" r="3.35" fill="{RED}"/>')
    p.append(label("Live gyroid", "mono", 12.2, lx + 6.1 + 6.7 + 5.5, 97.3, BONE)[0])
    dw = text_path("z = 0.780", "mono", 12.2, 0, 0)[1]
    p.append(f'<rect x="33.8" y="277.4" width="{dw + 12.2:.1f}" height="19.7" rx="4" fill="#000" fill-opacity=".55"/>')
    p.append(label("z = 0.780", "mono", 12.2, 33.8 + 6.1, 291.3, BONE)[0])

    # chip, name, role
    p.append(f'<rect x="26.5" y="317.2" width="164.1" height="22.1" rx="11.05" fill="{RED}"/>')
    p.append(label("Open to internships", "mono500", 12.82, 26.5 + 8.98, 332.8, BLACK)[0])
    p.append(label("Harigovind", "sans500", 34.41, 26.5, 381.4, BONE, tracking=-0.01)[0])
    p.append(label("Web developer · Machine learning", "mono", 13.29, 26.5, 405.8, MUTED)[0])

    # foot: dashed rule, white label, the barcode, the handle
    p.append(f'<line x1="26.5" y1="410.3" x2="{CARD_W - 25.5}" y2="410.3" stroke="#3a3a3a" stroke-dasharray="3 3"/>')
    p.append('<rect x="26.5" y="422.5" width="287" height="67.8" rx="4" fill="#fff"/>')
    widths = barcode_widths("Harigovind777")
    quiet = 10
    total = sum(widths) + 2 * quiet
    bars, x = [], quiet
    for i, w in enumerate(widths):
        if i % 2 == 0:
            bars.append(f"M{x} 0h{w}v40h-{w}z")
        x += w
    p.append(f'<svg x="26.5" y="430.3" width="287" height="39.1" viewBox="0 0 {total} 40" preserveAspectRatio="none">'
             f'<path d="{"".join(bars)}" fill="#000"/></svg>')
    k_w = text_path("GitHub", "mono500", 10.95, 0, 0, tracking=0.05)[1]
    h_w = text_path("Harigovind777", "mono500", 10.95, 0, 0, tracking=0.05)[1]
    gap = 0.3 * 10.95 + 0.05 * 10.95
    hx = CARD_W / 2 - (k_w + gap + h_w) / 2
    p.append(label("GitHub", "mono500", 10.95, hx, 482.6, "#6b6b6b", tracking=0.05)[0])
    p.append(label("Harigovind777", "mono500", 10.95, hx + k_w + gap, 482.6, BLACK, tracking=0.05)[0])

    # the clip and its ring, over the card's punched slot
    p.append('<rect x="153" y="-18" width="34" height="30" rx="5" fill="url(#clip)"/>')
    p.append('<circle cx="170" cy="13" r="7.5" fill="none" stroke="#b9b6b0" stroke-width="3"/>')
    badge.period = period
    return "".join(p)


def strap():
    """Straight down from the anchor to the clip, in the swing's own frame."""
    top, bottom = -12, STRAP + 2
    words = "HARIGOVIND · " * 6
    d, _ = text_path(words, "mono", 11.5, 22, 4.1, tracking=0.28)
    return (f'<line x1="0" y1="{top}" x2="0" y2="{bottom}" stroke="{RED}" stroke-width="24"/>'
            f'<line x1="0" y1="{top}" x2="0" y2="{bottom}" stroke="{RED_DEEP}" stroke-width="15" stroke-dasharray="1 3" opacity=".55"/>'
            f'<clipPath id="strap-clip"><rect x="-12" y="{top}" width="24" height="{bottom - top - 4}"/></clipPath>'
            f'<g clip-path="url(#strap-clip)"><path d="{d}" fill="{BONE}" transform="rotate(90)"/></g>')


def right_column():
    p = []
    right = W - 40
    # the mark and the portfolio address, as at the top of the portfolio
    p.append(f'<rect x="40" y="40" width="56" height="56" rx="12" fill="{RED}"/>')
    p.append(label("HR", "display", 27, 68, 68 + 0.8 * 27 / 2, BLACK, tracking=0.02, anchor="middle")[0])
    url_d, url_w = text_path("harigovind777.github.io", "mono500", 18, 0, 0)
    pill_w = url_w + 2 * 24
    p.append(f'<rect x="{right - pill_w:.1f}" y="41" width="{pill_w:.1f}" height="54" rx="27" fill="none" stroke="{RED}" stroke-width="1.5"/>')
    p.append(label("harigovind777.github.io", "mono500", 18, right - 24, 68 + 0.71 * 18 / 2, RED, anchor="end")[0])

    # place chip: red square with a globe, then two lines of mono
    cx, cy, ch = 640, 432, 78
    t1 = text_path("Trivandrum, Kerala", "mono", 19, 0, 0)[1]
    t2 = text_path("B.Tech AI & ML, ’27", "mono", 19, 0, 0)[1]
    cw = 78 + 26 + max(t1, t2) + 26
    p.append(f'<rect x="{cx}" y="{cy}" width="{cw:.1f}" height="{ch}" rx="8" fill="#000" fill-opacity=".5" stroke="#2a2a2a" stroke-width="1.5"/>')
    p.append(f'<path d="M{cx + 8} {cy}h70v{ch}h-70a8 8 0 0 1-8-8v-{ch - 16}a8 8 0 0 1 8-8z" fill="{RED}"/>')
    g = f'translate({cx + 39 - 18} {cy + ch / 2 - 18}) scale(1.5)'
    p.append(f'<g transform="{g}" fill="none" stroke="#000" stroke-width="1.6"><circle cx="12" cy="12" r="9"/>'
             f'<path d="M3 12h18M12 3c2.8 3 2.8 15 0 18M12 3c-2.8 3-2.8 15 0 18"/></g>')
    p.append(label("Trivandrum, Kerala", "mono", 19, cx + 78 + 26, cy + 34, BONE)[0])
    p.append(label("B.Tech AI & ML, ’27", "mono", 19, cx + 78 + 26, cy + 62, BONE)[0])

    # tagline, right-aligned in three lines
    for i, line in enumerate(("I build web systems, and models", "I try hard to break before", "anyone else gets the chance.")):
        p.append(label(line, "sans", 31, right, 452 + i * 39, BONE, anchor="end")[0])

    # the name, across the bottom, with the R in red
    size = 178
    first, fw = text_path("HARIGOVIND", "display", size, 0, 0)
    space = text_path("HARIGOVIND R", "display", size, 0, 0)[1] - fw - text_path("R", "display", size, 0, 0)[1]
    total = text_path("HARIGOVIND R", "display", size, 0, 0)[1]
    nx, ny = right - total, H - 40
    p.append(label("HARIGOVIND", "display", size, nx, ny, BONE)[0])
    p.append(label("R", "display", size, nx + fw + space, ny, RED)[0])
    return "".join(p)


def build():
    field = gyroid_png(800, 380, 7.5 * math.pi / 800, FIELD, phase=0.6)
    defs = (
        f'<clipPath id="card"><rect width="{W}" height="{H}" rx="28"/></clipPath>'
        '<radialGradient id="fade" cx=".42" cy=".36" r=".62" gradientTransform="translate(.42 .36) scale(1 1.6) translate(-.42 -.36)">'
        '<stop offset=".35" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
        f'<mask id="field-mask"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>'
        '<linearGradient id="face" x1=".35" y1="0" x2=".65" y2="1"><stop stop-color="#1c1c1c"/><stop offset="1" stop-color="#0b0b0b"/></linearGradient>'
        '<radialGradient id="glow-red" cx="0" cy="1" r="1" gradientTransform="translate(0 1) scale(.72 .36) translate(0 -1)">'
        '<stop stop-color="#ff2a1f" stop-opacity=".28"/><stop offset="1" stop-color="#ff2a1f" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="glow-white" cx="1" cy="0" r="1" gradientTransform="translate(1 0) scale(.54 .3) translate(-1 0)">'
        '<stop stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="clip" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#d9d6d0"/><stop offset=".55" stop-color="#8d8a85"/><stop offset="1" stop-color="#c9c6c0"/></linearGradient>'
    )
    swing = (
        f'<g transform="translate({AX} {AY})"><g class="swing">{strap()}'
        f'<g transform="translate(0 {STRAP})"><g class="tilt"><g transform="translate({-CARD_W / 2} 18)">{badge()}</g></g></g>'
        "</g></g>"
    )
    style = (
        "<style>"
        ".swing{animation:swing 3.6s ease-in-out infinite}"
        ".tilt{animation:tilt 3.6s ease-in-out -2.7s infinite}"
        ".drift{animation:drift 18s linear infinite}"
        "@keyframes swing{0%,100%{transform:rotate(4.5deg)}50%{transform:rotate(-4.5deg)}}"
        "@keyframes tilt{0%,100%{transform:rotate(2.2deg)}50%{transform:rotate(-2.2deg)}}"
        f"@keyframes drift{{to{{transform:translateX(-{badge.period:.2f}px)}}}}"
        "@media (prefers-reduced-motion:reduce){.swing,.tilt,.drift{animation:none}.swing{transform:rotate(-3deg)}}"
        "</style>"
    )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
        'aria-label="Harigovind R: an ID badge swinging on a red lanyard beside the name">'
        f"<defs>{defs}</defs>{style}"
        '<g clip-path="url(#card)">'
        f'<rect width="{W}" height="{H}" fill="#000"/>'
        f'<image width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice" href="{field}" mask="url(#field-mask)"/>'
        f"{right_column()}{swing}"
        "</g></svg>"
    )
    (HERE / "header.svg").write_text(svg)
    print(f"header.svg  {len(svg.encode()) / 1024:.0f} KB")


if __name__ == "__main__":
    build()
