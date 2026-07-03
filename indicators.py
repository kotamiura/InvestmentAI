"""移動平均線などのテクニカル指標を計算するファイル。"""


def add_moving_averages(df, short_ma, long_ma):
    """短期・長期の移動平均線をDataFrameへ追加する。

    Args:
        df (pandas.DataFrame): 株価データ。
        short_ma (int): 短期移動平均の日数。
        long_ma (int): 長期移動平均の日数。

    Returns:
        pandas.DataFrame: 移動平均線を追加した株価データ。
    """
    df[f"MA{short_ma}"] = df["Close"].rolling(short_ma).mean()
    df[f"MA{long_ma}"] = df["Close"].rolling(long_ma).mean()

    return df
