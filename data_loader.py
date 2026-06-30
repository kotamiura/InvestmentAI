import yfinance as yf


def load_stock_data(ticker, period):
    return yf.download(
        ticker,
        period=period,
        auto_adjust=True
    )