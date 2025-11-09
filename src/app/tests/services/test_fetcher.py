# File: src/app/tests/services/test_fetcher.py
# What: Ensures StockFetcher hands correct arguments to yfinance.
# Why: Prevents subtle regressions when wiring external API calls.

from datetime import date

import pandas as pd
import pytest

from app.models.inputs import Page01Inputs
from app.services.fetcher import StockFetcher


@pytest.mark.unit
def test_stock_fetcher_downloads_expected_symbol(monkeypatch):
    recorded = {}

    def fake_download(symbol, start, end):
        recorded["args"] = (symbol, start, end)
        return pd.DataFrame({"Close": [1, 2, 3]})

    monkeypatch.setattr("app.services.fetcher.yf.download", fake_download)

    params = Page01Inputs(symbol="MSFT", start_date=date(2024, 1, 1), end_date=date(2024, 1, 31))
    frame = StockFetcher().get_prices(params)

    assert recorded["args"] == ("MSFT", date(2024, 1, 1), date(2024, 1, 31))
    assert frame["Close"].tolist() == [1, 2, 3]
