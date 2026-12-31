from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parent.parent
APP = str(ROOT / "app.py")

PAGES = [
    str(ROOT / "app_pages" / "home.py"),
    str(ROOT / "app_pages" / "upload.py"),
    str(ROOT / "app_pages" / "camera.py"),
    str(ROOT / "app_pages" / "chatbot.py"),
]


def new_app() -> AppTest:
    return AppTest.from_file(APP, default_timeout=30)


def test_app_starts():
    at = new_app().run()
    assert not at.exception


@pytest.mark.parametrize("page", PAGES)
def test_every_page_loads(page):
    at = new_app()
    at.run()
    at.switch_page(page).run()
    assert not at.exception