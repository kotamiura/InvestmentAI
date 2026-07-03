"""株価データを取得する処理をまとめたファイル。"""

import yfinance as yf
import pandas as pd


def load_stock_data(ticker, period):
    """指定した銘柄の株価データをyfinanceから取得する。

    Args:
        ticker (str): 銘柄コード。
        period (str): 取得期間。

    Returns:
        pandas.DataFrame: 株価データ。
    """
    df = yf.download(
        ticker,
        period=period,
        auto_adjust=True,
    )

    # yfinanceの戻り値がMultiIndexになる場合があるため、列名を単純化する
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    return df
