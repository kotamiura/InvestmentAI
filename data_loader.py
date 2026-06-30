import yfinance as yf
import pandas as pd


def load_stock_data(ticker, period):
    df = yf.download(
        ticker,
        period=period,
        auto_adjust=True
    )

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    return df