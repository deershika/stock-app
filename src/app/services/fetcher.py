# File: src/app/services/fetcher.py
# What: Provides the stock-data retrieval service.
# Why: Centralizes yfinance access so callers stay testable.

import pandas as pd
import yfinance as yf

from app.models.inputs import Page01Inputs


class StockFetcher:
    """銘柄、日付レンジに応じた株価のデータフレームを返す"""
    def get_prices(self, params: Page01Inputs) -> pd.DataFrame:
        return yf.download(params.symbol, start=params.start_date, end=params.end_date)
