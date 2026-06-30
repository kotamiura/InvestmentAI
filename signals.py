from config import SHORT_MA, LONG_MA


def detect_cross_signals(df):
    golden_cross_dates = []
    golden_cross_prices = []

    dead_cross_dates = []
    dead_cross_prices = []

    short_ma_column = f"MA{SHORT_MA}"
    long_ma_column = f"MA{LONG_MA}"

    for i in range(LONG_MA, len(df)):
        short_yesterday = df[short_ma_column].iloc[i - 1]
        long_yesterday = df[long_ma_column].iloc[i - 1]

        short_today = df[short_ma_column].iloc[i]
        long_today = df[long_ma_column].iloc[i]

        close_today = df["Close"].iloc[i]
        date_today = df.index[i]

        if short_yesterday <= long_yesterday and short_today > long_today:
            golden_cross_dates.append(date_today)
            golden_cross_prices.append(close_today)

        elif short_yesterday >= long_yesterday and short_today < long_today:
            dead_cross_dates.append(date_today)
            dead_cross_prices.append(close_today)

    return golden_cross_dates, golden_cross_prices, dead_cross_dates, dead_cross_prices