def detect_cross_signals(df):
    golden_cross_dates = []
    golden_cross_prices = []

    dead_cross_dates = []
    dead_cross_prices = []

    for i in range(25, len(df)):
        ma5_yesterday = df["MA5"].iloc[i - 1]
        ma25_yesterday = df["MA25"].iloc[i - 1]

        ma5_today = df["MA5"].iloc[i]
        ma25_today = df["MA25"].iloc[i]

        close_today = df["Close"].iloc[i]
        date_today = df.index[i]

        if ma5_yesterday <= ma25_yesterday and ma5_today > ma25_today:
            golden_cross_dates.append(date_today)
            golden_cross_prices.append(close_today)

        elif ma5_yesterday >= ma25_yesterday and ma5_today < ma25_today:
            dead_cross_dates.append(date_today)
            dead_cross_prices.append(close_today)

    return golden_cross_dates, golden_cross_prices, dead_cross_dates, dead_cross_prices