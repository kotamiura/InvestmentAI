"""
売買シグナルの検出を担当するモジュール。

短期移動平均線と長期移動平均線のクロスをもとに、
ゴールデンクロスとデッドクロスを検出する。
"""

import pandas as pd


def detect_cross_signals(
    df: pd.DataFrame,
    short_ma: int,
    long_ma: int,
) -> dict:
    """
    ゴールデンクロス・デッドクロスを検出する。

    前日と当日の移動平均線の位置関係を比較し、
    短期線が長期線を下から上へ抜けたらゴールデンクロス、
    上から下へ抜けたらデッドクロスとして扱う。

    Args:
        df: 移動平均線が追加された株価データ。
        short_ma: 短期移動平均の日数。
        long_ma: 長期移動平均の日数。

    Returns:
        検出したシグナルの日付と価格を格納した辞書。
    """
    signals = {
        "golden_dates": [],
        "golden_prices": [],
        "dead_dates": [],
        "dead_prices": [],
    }

    short_ma_column = f"MA{short_ma}"
    long_ma_column = f"MA{long_ma}"

    # 長期MAが計算できる日数以降を対象に判定する
    for i in range(long_ma, len(df)):
        short_yesterday = df[short_ma_column].iloc[i - 1]
        long_yesterday = df[long_ma_column].iloc[i - 1]

        short_today = df[short_ma_column].iloc[i]
        long_today = df[long_ma_column].iloc[i]

        close_today = df["Close"].iloc[i]
        date_today = df.index[i]

        # 短期線が長期線を下から上へ抜けた場合、買いシグナルとする
        if short_yesterday <= long_yesterday and short_today > long_today:
            signals["golden_dates"].append(date_today)
            signals["golden_prices"].append(close_today)

        # 短期線が長期線を上から下へ抜けた場合、売りシグナルとする
        elif short_yesterday >= long_yesterday and short_today < long_today:
            signals["dead_dates"].append(date_today)
            signals["dead_prices"].append(close_today)

    return signals
