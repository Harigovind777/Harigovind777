import re
import urllib.request
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text()
PROJECTS = ["Bone scaffold lab", "WildID", "Pictalog", "GlassLock", "Agent-ready task API",
            "Medlab Enterprises", "Panchayath voter lookup", "AI resume analyzer", "ZSI field app"]


def test_the_old_look_is_gone():
    assert not re.search(r"[぀-ヿ一-鿿]", README), "no kanji section titles"
    for old in ("banner.jpg", "skills.svg", "1c1140"):
        assert old not in README
    for f in ("banner.jpg", "build_banner.py", "skills.svg"):
        assert not (ROOT / "assets" / f).exists(), f


def test_the_figures_match_the_portfolio():
    for figure in ("1,864", "0.829", "0.269", "0.977", "0.548", "0.747", "0.593", "0.555", "63", "12 papers"):
        assert figure in README, figure
    for stale in ("747 geometries", "0.678", "0.733", "266 of 725"):
        assert stale not in README, stale


def test_the_same_nine_projects_as_the_portfolio():
    for name in PROJECTS:
        assert name in README, name
    assert "bhaktiganam" not in README.lower()


def test_the_header_links_to_the_portfolio():
    assert re.search(r'<a href="https://harigovind777\.github\.io/?"><img src="assets/header\.svg"', README)


@pytest.mark.parametrize("url", sorted(set(re.findall(r"https://github\.com/[\w.-]+/[\w.-]+", README))))
def test_every_repo_link_is_public(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "readme-check"})
    assert urllib.request.urlopen(req, timeout=15).status == 200
