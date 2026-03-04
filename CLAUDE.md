# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

## Architecture

Single-file Streamlit app (`app.py`) that displays a Brazilian stock market dashboard for 2025.

**Data flow:**
1. `load_data()` — cached (1h TTL) function that fetches OHLC data from Yahoo Finance via `yfinance` for PETR4, VALE3, ITUB4 (`.SA` suffix for B3 exchange)
2. Three Plotly charts rendered sequentially: closing price, cumulative % performance, monthly volume
3. Summary table with current price, high, low, total return

**Key constants at the top of `app.py`:**
- `TICKERS` — maps display names to Yahoo Finance ticker symbols
- `COLORS` — per-ticker Plotly color hex codes
- `START` / `END` — date range for data fetching (hardcoded 2025-01-01 to today)

To add a new stock, update `TICKERS` and `COLORS`. All three charts and the summary table iterate over `data.items()` dynamically.
