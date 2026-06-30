from config import TICKER, PERIOD
from data_loader import load_stock_data


def main():

    df = load_stock_data(TICKER, PERIOD)

    print(df)


if __name__ == "__main__":
    main()