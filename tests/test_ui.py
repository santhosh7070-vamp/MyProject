from unittest.mock import patch

from streamlit.testing.v1 import AppTest


def test_narrow_page_does_not_crash():
    at = AppTest.from_string("import layout\nlayout.narrow_page(960)").run()
    assert not at.exception


def test_render_topbar_ok_with_key():
    with patch("layout.NUTRITION_API_KEY", "test-key"):
        at = AppTest.from_string("import layout\nlayout.render_topbar()").run()
    assert not at.exception


def test_render_topbar_warns_without_key():
    at = AppTest.from_string(
        "import layout\n"
        "layout.NUTRITION_API_KEY = ''\n"
        "layout.render_topbar()"
    ).run()
    assert not at.exception
    assert len(at.error) >= 1


def test_hero_renders():
    at = AppTest.from_string("import styles\nstyles.render_hero()").run()
    assert not at.exception