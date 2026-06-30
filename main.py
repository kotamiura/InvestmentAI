from config import TICKER, PERIOD
from data_loader import load_stock_data


def main():
    df = load_stock_data(TICKER, PERIOD)

    df["MA5"] = df["Close"].rolling(5).mean()
    df["MA25"] = df["Close"].rolling(25).mean()

    latest = df.iloc[-1]
    prev = df.iloc[-2]

    ma5_today = latest["MA5"]
    ma25_today = latest["MA25"]
    ma5_yesterday = prev["MA5"]
    ma25_yesterday = prev["MA25"]

    print(df[["Close", "MA5", "MA25"]].tail())

    print(df.columns)

    print(type(ma5_today))
    print(type(ma25_today))
    print(type(ma5_yesterday))
    print(type(ma25_yesterday))

    if ma5_yesterday <= ma25_yesterday and ma5_today > ma25_today:
        print("判定：ゴールデンクロスです。買いシグナルの可能性があります。")
    elif ma5_yesterday >= ma25_yesterday and ma5_today < ma25_today:
        print("判定：デッドクロスです。売りシグナルの可能性があります。")
    else:
        print("判定：クロスは発生していません。")


if __name__ == "__main__":
    main()