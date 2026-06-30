from config import SHORT_MA, LONG_MA


def add_moving_averages(df):
    df[f"MA{SHORT_MA}"] = df["Close"].rolling(SHORT_MA).mean()
    df[f"MA{LONG_MA}"] = df["Close"].rolling(LONG_MA).mean()

    return df