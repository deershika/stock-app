"""Smoke tests for running the primary Streamlit entrypoint."""

from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_run_app():
    script = Path(__file__).resolve().parents[1] / "app.py"
    at = AppTest.from_file(str(script)).run()
    assert not at.exception
