"""
株価データの取得を担当するモジュール。

外部ライブラリyfinanceを利用して、指定した銘柄の株価データを取得する。
"""

import pandas as pd
import yfinance as yf


def load_stock_data(ticker: str, period: str) -> pd.DataFrame:
    """
    指定した銘柄の株価データを取得する。

    yfinanceの仕様により、取得結果の列がMultiIndexになる場合があるため、
    通常の列名として扱えるように補正する。

    Args:
        ticker: 銘柄コード。例: "7203.T"
        period: 取得期間。例: "6mo"

    Returns:
        株価データを格納したDataFrame。
    """
    df = yf.download(
        ticker,
        period=period,
        auto_adjust=True,
    )

    # yfinanceの結果がMultiIndexの場合、価格種別の階層だけを使用する
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    return df
