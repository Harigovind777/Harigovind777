"""The stack, drawn like the portfolio's skill index: every skill named once,
in the display type, bigger the more of my work uses it, with the count in red.

The skills and counts are read from the portfolio's own index (between its
skills:start and skills:end markers), so the two never disagree. Outlines only,
like the header.

    python3 build_stack.py     (needs ~/Documents/portfolio)
"""
import html
import re
from pathlib import Path

from svgtext import text_path

HERE = Path(__file__).resolve().parent
PORTFOLIO = Path.home() / "Documents" / "portfolio"

W, PAD = 1600, 56
SIZE = {"l": 112, "m": 76, "s": 52}
COLOUR = {"l": "#f1eee8", "m": "#c4c1bb", "s": "#8c8a85"}
RED = "#ff2a1f"
CAP = 0.8            # Big Shoulders Display cap height, in ems
GAP = 0.32           # space between words, in ems of the larger neighbour


def skills():
    page = (PORTFOLIO / "index.html").read_text()
    block = re.search(r"<!-- skills:start.*?<!-- skills:end -->", page, re.S)[0]
    found = re.findall(r'<li class="skill skill--([lms])" data-n="(\d+)">.*?<button[^>]*>([^<]+)<sup>', block, re.S)
    if not found:
        raise SystemExit("no skills between the portfolio's skills markers")
    return [(tier, int(n), html.unescape(name)) for tier, n, name in found]


def build():
    items = []
    for tier, n, name in skills():
        size = SIZE[tier]
        d_name, w_name = text_path(name.upper(), "display", size, 0, 0)
        count = str(n)
        csize = max(15, size * 0.22)
        w_count = text_path(count, "mono500", csize, 0, 0)[1]
        items.append((tier, n, name, size, w_name, csize, w_count))

    # wrap into lines, baseline-aligned like the portfolio's flex wrap
    lines, line, x = [], [], 0
    for it in items:
        tier, n, name, size, w_name, csize, w_count = it
        w = w_name + 0.18 * size + w_count
        gap = GAP * size if line else 0
        if line and x + gap + w > W - 2 * PAD:
            lines.append(line)
            line, x, gap = [], 0, 0
        line.append((x + gap, it))
        x += gap + w
    lines.append(line)

    paths, y = [], PAD
    for line in lines:
        cap = max(it[3] for _, it in line) * CAP
        base = y + cap
        for x0, (tier, n, name, size, w_name, csize, w_count) in line:
            d, _ = text_path(name.upper(), "display", size, PAD + x0, base)
            paths.append(f'<path d="{d}" fill="{COLOUR[tier]}"/>')
            top = base - size * CAP
            d, _ = text_path(str(n), "mono500", csize, PAD + x0 + w_name + 0.18 * size, top + csize * 0.75)
            paths.append(f'<path d="{d}" fill="{RED}"/>')
        y = base + max(it[3] for _, it in line) * 0.3
    h = round(y - max(it[3] for _, it in lines[-1]) * 0.3 + PAD)

    names = ", ".join(f"{name} ({n})" for _, n, name, *_ in items)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" '
           f'aria-label="Skills, by how many projects use them: {html.escape(names)}">'
           f'<rect width="{W}" height="{h}" rx="28" fill="#000"/>{"".join(paths)}</svg>')
    (HERE / "stack.svg").write_text(svg)
    print(f"stack.svg  {len(svg.encode()) / 1024:.0f} KB  {len(items)} skills on {len(lines)} lines")


if __name__ == "__main__":
    build()
