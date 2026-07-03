def detect_cross_signals(df, short_ma, long_ma):
    signals = {
        "golden_dates": [],
        "golden_prices": [],
        "dead_dates": [],
        "dead_prices": [],
    }

    short_ma_column = f"MA{short_ma}"
    long_ma_column = f"MA{long_ma}"

    for i in range(long_ma, len(df)):
        short_yesterday = df[short_ma_column].iloc[i - 1]
        long_yesterday = df[long_ma_column].iloc[i - 1]

        short_today = df[short_ma_column].iloc[i]
        long_today = df[long_ma_column].iloc[i]

        close_today = df["Close"].iloc[i]
        date_today = df.index[i]

        if short_yesterday <= long_yesterday and short_today > long_today:
            signals["golden_dates"].append(date_today)
            signals["golden_prices"].append(close_today)

        elif short_yesterday >= long_yesterday and short_today < long_today:
            signals["dead_dates"].append(date_today)
            signals["dead_prices"].append(close_today)

    return signals
