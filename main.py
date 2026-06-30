from config import TICKER, PERIOD
from data_loader import load_stock_data
from indicators import add_moving_averages

import matplotlib.pyplot as plt


def main():
    df = load_stock_data(TICKER, PERIOD)

    df = add_moving_averages(df)

    print(df[["Close", "MA5", "MA25"]].tail())

    plt.figure(figsize=(12, 6))

    plt.plot(df.index, df["Close"], label="Close")
    plt.plot(df.index, df["MA5"], label="MA5")
    plt.plot(df.index, df["MA25"], label="MA25")

    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()