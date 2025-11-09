## Overview

This repository hosts a small Streamlit application that visualizes daily closing prices for a user-provided stock symbol by downloading data from Yahoo Finance via `yfinance`.

## Usage

Install dependencies (`pip install -r requirements.txt`) and launch the refactored StockApp orchestrator via Streamlit:

```bash
uv run streamlit run src/app/app.py
```

## Test
```bash
uv run python -m pytest tests/
```