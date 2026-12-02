# GitHub Profile Redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Restyle the Harigovind777 GitHub profile to match the portfolio, with a self-swinging badge header and current facts.

**Architecture:** Python build scripts in `assets/` write two outline-only SVGs (header, stack) from the portfolio's own data, fonts and formulas; `README.md` is rewritten around them. A shared `assets/svgtext.py` turns strings into SVG paths from the three OFL fonts.

**Tech Stack:** Python 3 (fontTools, NumPy, Pillow), Node (the portfolio's `js/code128.js`), Playwright (Chromium + WebKit), zxing-cpp.

**Spec:** `docs/superpowers/specs/2026-12-02-profile-redesign-design.md`

## Global Constraints
- Palette: #000000, bone #F1EEE8, muted #8C8A85, red #FF2A1F, deep red strut #6E0A06. Type: Big Shoulders Display 900, Geist 400/500, Geist Mono 400/500.
- SVGs: no `<text>`, no external references, each under 600 KB; animation only via CSS inside the SVG; `prefers-reduced-motion` stops it.
- Facts and project copy come from `~/Documents/portfolio/index.html` (single source); nine projects, no Bhaktiganam.
- Never put the user's email anywhere it isn't already (README already has a mailto link; keep that one).
- No co-author lines; ask before pushing (the profile is public).

## Review Focus
1. Light mode: the header must read as a deliberate black card on GitHub's white page, with no stray white corners.
2. GitHub scales the header to ~830 px wide: the badge text and barcode must stay legible and the barcode scannable at that size on a 2x screen.
3. Glyphs missing from a font (’, ·, ², &) must not silently drop out of the outlines.
4. The swing must pivot at the strap's top, not the SVG origin, in both Chromium and WebKit.
5. README links must all resolve (public repos, portfolio anchors).

---

### Task 1: Text to outlines

**Files:** Create `assets/svgtext.py`, `assets/fonts/` (downloaded OFL TTFs, git-ignored), `tests/test_svgtext.py`

**Interfaces:** Produces `text_path(s: str, font: str, size: float, x: float, y: float, tracking: float = 0, anchor: str = "start") -> tuple[str, float]` (SVG path `d`, advance width) and `FONTS = {"display": …, "sans": …, "mono": …, "sans500": …, "mono500": …}`.

- [ ] Failing tests: an outline for "HARIGOVIND R" is non-empty and its width grows with size; every char in the strings the header uses has a glyph in its font (raises `KeyError` naming the char otherwise); `anchor="end"` puts the right edge at x.
- [ ] Run `python -m pytest tests/test_svgtext.py` → FAIL (module missing).
- [ ] Implement with fontTools: instance the variable fonts at the needed weights once, `SVGPathPen` + transform (y flipped, scaled by size/unitsPerEm).
- [ ] Run → PASS. Commit "Add text-to-outline helper".

### Task 2: The header

**Files:** Create `assets/build_header.py`, `assets/header.svg`, `tests/test_svgs.py`

**Interfaces:** Consumes `text_path`. Produces `assets/header.svg` (viewBox `0 0 1600 560`).

- [ ] Failing tests: `header.svg` exists, parses, has no `<text>`, no `href="http`, is < 600 KB, has a `@keyframes` rule and a `prefers-reduced-motion` rule.
- [ ] Run → FAIL.
- [ ] Implement: black rounded card; masked dim-red gyroid field (PNG, FIELD palette); strap (path + weave + name along it as outlines); badge group (clip, face gradients, window with BADGE-palette gyroid PNG drifting inside a clipPath, chip, name, role, barcode via `node` + portfolio `code128.js`, handle); swing as nested groups with `transform-box: view-box` and explicit `transform-origin` at the strap top; name block on the right.
- [ ] Run → PASS. Render in Chromium + WebKit at 830 px in light and dark pages; scan the barcode from a frozen frame with zxing-cpp; review screenshots. Commit "Add the swinging badge header".

### Task 3: Stack image and README

**Files:** Create `assets/build_stack.py`, `assets/stack.svg`; modify `README.md`; delete `assets/banner.jpg`, `assets/build_banner.py`, `assets/skills.svg`

**Interfaces:** Consumes `text_path`; reads the skill data from `~/Documents/portfolio/index.html` between `skills:start`/`skills:end`.

- [ ] Failing tests: `stack.svg` passes the same SVG checks (minus animation); README has no kanji, no `banner.jpg`/`skills.svg`, mentions `1,864`, `0.829`, `0.548`, `0.593`, all nine projects and not Bhaktiganam; every `https://github.com/...` link in it returns 200 (`gh api`).
- [ ] Run → FAIL.
- [ ] Implement the stack image (names sized by count, red counts, wrapped to 1600 wide), rewrite README per the spec's sections, remove old assets.
- [ ] Run → PASS. Render README via GitHub's markdown API (`gh api markdown`) into a page, screenshot light and dark. Commit "Rewrite the profile in the portfolio's style".
