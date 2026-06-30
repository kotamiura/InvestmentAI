from config import TICKER, PERIOD
from data_loader import load_stock_data
from indicators import add_moving_averages
from signals import detect_cross_signals
from chart import show_stock_chart


def main():
    df = load_stock_data(TICKER, PERIOD)

    df = add_moving_averages(df)

    golden_dates, golden_prices, dead_dates, dead_prices = detect_cross_signals(df)

    print(df[["Close", "MA5", "MA25"]].tail())

    show_stock_chart(
        df,
        golden_dates,
        golden_prices,
        dead_dates,
        dead_prices
    )


if __name__ == "__main__":
    main()