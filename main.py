from config import TICKER, PERIOD, SHORT_MA, LONG_MA
from data_loader import load_stock_data
from indicators import add_moving_averages
from signals import detect_cross_signals
from chart import show_stock_chart


def main():
    df = load_stock_data(TICKER, PERIOD)

    df = add_moving_averages(df)

    golden_dates, golden_prices, dead_dates, dead_prices = detect_cross_signals(df)

    print(df[["Close", f"MA{SHORT_MA}", f"MA{LONG_MA}"]].tail())

    show_stock_chart(
        df,
        golden_dates,
        golden_prices,
        dead_dates,
        dead_prices
    )


if __name__ == "__main__":
    main()