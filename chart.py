import matplotlib.pyplot as plt

from config import (
    FIGURE_SIZE,
    GOLDEN_MARKER,
    DEAD_MARKER,
    GOLDEN_MARKER_SIZE,
    DEAD_MARKER_SIZE,
)


def show_stock_chart(df, signals, ticker, short_ma, long_ma):
    short_ma_column = f"MA{short_ma}"
    long_ma_column = f"MA{long_ma}"

    plt.figure(figsize=FIGURE_SIZE)

    plt.plot(df.index, df["Close"], label="Close")
    plt.plot(df.index, df[short_ma_column], label=short_ma_column)
    plt.plot(df.index, df[long_ma_column], label=long_ma_column)

    plt.scatter(
        signals["golden_dates"],
        signals["golden_prices"],
        marker=GOLDEN_MARKER,
        s=GOLDEN_MARKER_SIZE,
        label="Golden Cross",
    )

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
