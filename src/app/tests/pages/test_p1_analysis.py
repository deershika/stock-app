# File: src/app/tests/pages/test_p1_analysis.py
# What: Covers Page01 input handling, plotting, and StockApp orchestration.
# Why: Ensures UI validation and flow wiring don't regress.

from datetime import date, timedelta
from types import SimpleNamespace

import pandas as pd
import pytest

from app.config import Settings
from app.pages.p1_analysis import Page01, Page01Plotter, StockApp
from app.models.inputs import Page01Inputs


def _make_streamlit_stub(symbol, start_value, end_value, errors):
    """Return a fake streamlit module with sidebar inputs."""

    class SidebarStub:
        def __init__(self):
            self.text_calls = []
            self.date_calls = []

        def text_input(self, label, default):
            self.text_calls.append((label, default))
            return symbol

        def date_input(self, label, value=None, min_value=None):
            self.date_calls.append((label, value, min_value))
            return start_value if label == "開始日" else end_value

    sidebar = SidebarStub()
    return SimpleNamespace(
        sidebar=sidebar,
        error=lambda msg: errors.append(msg),
        title=lambda *_a, **_kw: None,
        line_chart=lambda *_a, **_kw: None,
    )


@pytest.mark.unit
def test_page01_get_inputs_enforces_end_after_start(monkeypatch):
    errors = []
    st_stub = _make_streamlit_stub(
        symbol="MSFT",
        start_value=date(2024, 3, 10),
        end_value=date(2024, 3, 10),  # invalid on purpose
        errors=errors,
    )
    custom_settings = Settings(
        default_symbol="AAPL",
        default_start_date=date(2024, 1, 1),
        default_end_date=date(2024, 3, 10),
        min_end_offset_days=2,
        invalid_range_message="end after start!",
        chart_column="Close",
        app_title="Stock Viz",
    )

    monkeypatch.setattr("app.pages.p1_analysis.st", st_stub)
    monkeypatch.setattr("app.pages.p1_analysis.settings", custom_settings)

    params = Page01().get_inputs()

    assert errors == ["end after start!"]
    assert params.symbol == "MSFT"
    assert params.start_date == date(2024, 3, 10)
    assert params.end_date == date(2024, 3, 10) + timedelta(days=2)


@pytest.mark.unit
def test_page01_plotter_renders_configured_column(monkeypatch):
    captured = {}

    def record_title(text):
        captured["title"] = text

    def record_chart(series):
        captured["chart"] = series

    st_stub = SimpleNamespace(title=record_title, line_chart=record_chart)
    custom_settings = Settings(
        app_title="Custom Title",
        chart_column="Close",
        default_symbol="AAPL",
        default_start_date=date(2024, 1, 1),
        default_end_date=date(2024, 2, 1),
        min_end_offset_days=1,
        invalid_range_message="msg",
    )

    monkeypatch.setattr("app.pages.p1_analysis.st", st_stub)
    monkeypatch.setattr("app.pages.p1_analysis.settings", custom_settings)

    frame = pd.DataFrame({"Close": [1, 2], "Open": [3, 4]})
    Page01Plotter().plot(frame)

    assert captured["title"] == "Custom Title"
    assert captured["chart"].equals(frame["Close"])


@pytest.mark.unit
def test_stock_app_runs_page_fetcher_plotter(monkeypatch):
    class DummyPage:
        def __init__(self):
            self.called = False

        def get_inputs(self):
            self.called = True
            return Page01Inputs(symbol="AAPL", start_date=date(2024, 1, 1), end_date=date(2024, 1, 2))

    class DummyFetcher:
        def __init__(self):
            self.received = None

        def get_prices(self, params):
            self.received = params
            return pd.DataFrame({"Close": [10]})

    class DummyPlotter:
        def __init__(self):
            self.rendered = None

        def plot(self, frame):
            self.rendered = frame

    app = StockApp(page01=DummyPage(), page01_plotter=DummyPlotter(), fetcher=DummyFetcher())
    app.run()

    assert app.page01.called is True
    assert isinstance(app.fetcher.received, Page01Inputs)
    assert app.page01_plotter.rendered.equals(pd.DataFrame({"Close": [10]}))
