"""
テクニカル指標の計算を担当するモジュール。

現在は短期・長期の移動平均線を計算する。
"""

import pandas as pd


def add_moving_averages(
    df: pd.DataFrame,
    short_ma: int,
    long_ma: int,
) -> pd.DataFrame:
    """
    株価データに短期・長期の移動平均線を追加する。

    Args:
        df: 株価データを格納したDataFrame。
        short_ma: 短期移動平均の日数。
        long_ma: 長期移動平均の日数。

    Returns:
        移動平均線の列を追加したDataFrame。
    """
    df[f"MA{short_ma}"] = df["Close"].rolling(short_ma).mean()
    df[f"MA{long_ma}"] = df["Close"].rolling(long_ma).mean()

    return df
