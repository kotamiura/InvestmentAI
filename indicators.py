def add_moving_averages(df, short_ma, long_ma):
    df[f"MA{short_ma}"] = df["Close"].rolling(short_ma).mean()
    df[f"MA{long_ma}"] = df["Close"].rolling(long_ma).mean()

    return df
