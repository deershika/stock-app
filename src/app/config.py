from datetime import date
from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """アプリの各種設定値"""
    app_title: str = "株価可視化アプリ"
    default_symbol: str = "AAPL"
    default_start_date: date = date(2023, 1, 1)
    default_end_date: date = Field(default_factory=date.today)
    min_end_offset_days: int = 1
    invalid_range_message: str = "終了日は開始日より後の日付を選んでください。"
    chart_column: str = "Close"
