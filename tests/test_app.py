from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
APP = str(ROOT / "app.py")
PAGES = [
    str(ROOT / "app_pages" / name)
    for name in ("home.py", "upload.py", "camera.py", "chatbot.py", "category.py")
]


def new_app():
    return AppTest.from_file(APP, default_timeout=30).run()


def test_app_starts():
    assert not new_app().exception


@pytest.mark.parametrize("page", PAGES)
def test_every_page_loads(page):
    at = new_app()
    at.switch_page(page).run()
    assert not at.exception


def test_dark_mode_toggle():
    at = new_app()
    at.toggle(key="dark_mode").set_value(False).run()
    assert not at.exception
    at.toggle(key="dark_mode").set_value(True).run()
    assert not at.exception