# File: src/app/pages/p1_analysis.py
# What: Streamlit page definitions plus orchestration entrypoint.
# Why: Keeps UI handling separate from app/services layers.
from pathlib import Path
import sys
from datetime import timedelta
import pandas as pd
import streamlit as st

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from app.config import Settings
from app.models.inputs import Page01Inputs
from app.services.fetcher import StockFetcher

cfg = Settings()

def main():
    app = StockApp(
        page01=Page01(),
        page01_plotter=Page01Plotter(),
        fetcher=StockFetcher()
    )
    app.run()


class Page01:
    """トップページ用の UI ロジックを担当する."""
    def get_inputs(self) -> Page01Inputs:    
        symbol = st.sidebar.text_input("銘柄コード", cfg.default_symbol)
        start = st.sidebar.date_input("開始日", cfg.default_start_date)
        min_end = start + timedelta(days=cfg.min_end_offset_days)
        default_end = max(cfg.default_end_date, min_end)
        end = st.sidebar.date_input("終了日", value=default_end, min_value=min_end)
        if end <= start:
            st.error(cfg.invalid_range_message)
            end = min_end
        return Page01Inputs(symbol=symbol, start_date=start, end_date=end)


class Page01Plotter:
    """トップページ用のUIロジックを担当する"""
    def plot(self, stock_df: pd.DataFrame) -> None:
        st.title(cfg.app_title)
        st.line_chart(stock_df[cfg.chart_column])


class StockApp:
    """ユーザー入力 → データ取得 → 可視化の流れを管理する"""
    def __init__(
        self,
        page01: Page01,
        page01_plotter: Page01Plotter,
        fetcher: StockFetcher
    ):
        self.page01 = page01
        self.page01_plotter = page01_plotter
        self.fetcher = fetcher

    def run(self) -> None:
        page01_inputs = self.page01.get_inputs()
        page01_df = self.fetcher.get_prices(page01_inputs)
        self.page01_plotter.plot(page01_df)


if __name__ == "__main__":
    main()
