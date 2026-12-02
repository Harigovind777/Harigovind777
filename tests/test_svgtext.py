import re

import pytest

from svgtext import text_path


def xs(d):
    nums = [float(v) for v in re.findall(r"-?\d+(?:\.\d+)?", d)]
    return nums[0::2]


def test_an_outline_is_drawn_and_scales_with_size():
    d1, w1 = text_path("HARIGOVIND R", "display", 100, 0, 0)
    d2, w2 = text_path("HARIGOVIND R", "display", 200, 0, 0)
    assert d1.startswith("M") and len(d1) > 200
    assert w2 == pytest.approx(2 * w1, rel=1e-6)


def test_a_missing_glyph_is_named_not_dropped():
    with pytest.raises(KeyError, match="no glyph for '漢'"):
        text_path("漢", "sans", 20, 0, 0)


@pytest.mark.parametrize("font", ["sans", "sans500", "mono", "mono500"])
def test_the_punctuation_the_page_uses_exists(font):
    text_path("B.Tech AI & ML, ’27 · R² 0.829 – “ok”", font, 20, 0, 0)


def test_end_anchor_puts_the_right_edge_at_x():
    d, w = text_path("Trivandrum", "mono", 20, 500, 0, anchor="end")
    assert 495 < max(xs(d)) <= 500.5


def test_tracking_widens_the_run():
    _, plain = text_path("PORTFOLIO", "mono", 20, 0, 0)
    _, wide = text_path("PORTFOLIO", "mono", 20, 0, 0, tracking=0.2)
    assert wide == pytest.approx(plain + 8 * 0.2 * 20, rel=1e-6)
