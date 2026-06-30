from config import TICKER, PERIOD
from data_loader import load_stock_data
from indicators import add_moving_averages
from chart import show_stock_chart


def main():
    df = load_stock_data(TICKER, PERIOD)

    df = add_moving_averages(df)

    print(df[["Close", "MA5", "MA25"]].tail())

    show_stock_chart(df)


if __name__ == "__main__":
    main()