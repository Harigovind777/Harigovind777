import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ASSETS = Path(__file__).resolve().parent.parent / "assets"


@pytest.mark.parametrize("name", ["header.svg", "stack.svg"])
def test_the_image_stands_alone(name):
    s = (ASSETS / name).read_text()
    ET.fromstring(s)
    assert "<text" not in s, "text must be outlines: GitHub images can't load fonts"
    assert not re.search(r'(href|src)="https?:', s), "no external references"
    assert len(s.encode()) < 600_000, f"{len(s.encode())} bytes"


def test_the_header_swings_and_holds_still_for_reduced_motion():
    s = (ASSETS / "header.svg").read_text()
    assert "@keyframes" in s
    assert re.search(r"prefers-reduced-motion:\s*reduce", s)
