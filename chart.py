"""株価チャートとバックテスト結果グラフを表示するファイル。"""

import matplotlib.pyplot as plt

from config import (
    FIGURE_SIZE,
    GOLDEN_MARKER,
    DEAD_MARKER,
    GOLDEN_MARKER_SIZE,
    DEAD_MARKER_SIZE,
)


def show_stock_chart(df, signals, ticker, short_ma, long_ma):
    """株価・移動平均線・売買シグナルをチャート表示する。

    Args:
        df (pandas.DataFrame): 株価データ。
        signals (dict): 売買シグナル。
        ticker (str): 銘柄コード。
        short_ma (int): 短期移動平均の日数。
        long_ma (int): 長期移動平均の日数。
    """
    short_ma_column = f"MA{short_ma}"
    long_ma_column = f"MA{long_ma}"

    plt.figure(figsize=FIGURE_SIZE)

    # 終値と移動平均線を表示する
    plt.plot(df.index, df["Close"], label="Close")
    plt.plot(df.index, df[short_ma_column], label=short_ma_column)
    plt.plot(df.index, df[long_ma_column], label=long_ma_column)

    # ゴールデンクロスをチャート上に表示する
    plt.scatter(
        signals["golden_dates"],
        signals["golden_prices"],
        marker=GOLDEN_MARKER,
        s=GOLDEN_MARKER_SIZE,
        label="Golden Cross",
    )

    # デッドクロスをチャート上に表示する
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


def show_cumulative_profit_chart(backtest, ticker, short_ma, long_ma):
    """累積利益率を折れ線グラフで表示する。

    Args:
        backtest (dict): バックテスト結果。
        ticker (str): 銘柄コード。
        short_ma (int): 短期移動平均の日数。
        long_ma (int): 長期移動平均の日数。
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
