"""
グラフ表示を担当するモジュール。

株価・移動平均線・売買シグナルのチャートと、
バックテストの累積利益率チャートを表示する。
"""

import matplotlib.pyplot as plt
import pandas as pd

from config import (
    FIGURE_SIZE,
    GOLDEN_MARKER,
    DEAD_MARKER,
    GOLDEN_MARKER_SIZE,
    DEAD_MARKER_SIZE,
)


def show_stock_chart(
    df: pd.DataFrame,
    signals: dict,
    ticker: str,
    short_ma: int,
    long_ma: int,
) -> None:
    """
    株価・移動平均線・クロスシグナルをチャートに表示する。

    Args:
        df: 株価データと移動平均線を含むDataFrame。
        signals: ゴールデンクロス・デッドクロスの情報。
        ticker: 銘柄コード。
        short_ma: 短期移動平均の日数。
        long_ma: 長期移動平均の日数。
    """
    short_ma_column = f"MA{short_ma}"
    long_ma_column = f"MA{long_ma}"

    plt.figure(figsize=FIGURE_SIZE)

    # 終値と移動平均線を表示する
    plt.plot(df.index, df["Close"], label="Close")
    plt.plot(df.index, df[short_ma_column], label=short_ma_column)
    plt.plot(df.index, df[long_ma_column], label=long_ma_column)

    # ゴールデンクロスをマーカーで表示する
    plt.scatter(
        signals["golden_dates"],
        signals["golden_prices"],
        marker=GOLDEN_MARKER,
        s=GOLDEN_MARKER_SIZE,
        label="Golden Cross",
    )

    # デッドクロスをマーカーで表示する
    plt.scatter(
        signals["dead_dates"],
        signals["dead_prices"],
        marker=DEAD_MARKER,
        s=DEAD_MARKER_SIZE,
        label="Dead Cross",
    )

    plt.title(f"{ticker} MA{short_ma}-{long_ma} Stock Chart")
    plt.xlabel("Date")
    plt.ylabel("Price")

    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


def show_cumulative_profit_chart(
    backtest: dict,
    ticker: str,
    short_ma: int,
    long_ma: int,
) -> None:
    """
    バックテストの累積利益率をチャートに表示する。

    Args:
        backtest: バックテスト結果を格納した辞書。
        ticker: 銘柄コード。
        short_ma: 短期移動平均の日数。
        long_ma: 長期移動平均の日数。
    """
    plt.figure(figsize=FIGURE_SIZE)

    plt.plot(
        backtest["cumulative_profit_dates"],
        backtest["cumulative_profit_rates"],
        marker="o",
        label="Cumulative Profit Rate",
    )

    plt.title(f"{ticker} MA{short_ma}-{long_ma} Cumulative Profit Rate")
    plt.xlabel("Sell Date")
    plt.ylabel("Profit Rate (%)")

    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()
