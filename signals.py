"""売買シグナルを検出する処理をまとめたファイル。"""


def detect_cross_signals(df, short_ma, long_ma):
    """ゴールデンクロス・デッドクロスを検出する。

    Args:
        df (pandas.DataFrame): 移動平均線が追加された株価データ。
        short_ma (int): 短期移動平均の日数。
        long_ma (int): 長期移動平均の日数。

    Returns:
        dict: ゴールデンクロス・デッドクロスの日付と価格。
    """
    signals = {
        "golden_dates": [],
        "golden_prices": [],
        "dead_dates": [],
        "dead_prices": [],
    }

    short_ma_column = f"MA{short_ma}"
    long_ma_column = f"MA{long_ma}"

    # 長期移動平均が計算できる位置から判定を開始する
    for i in range(long_ma, len(df)):
        short_yesterday = df[short_ma_column].iloc[i - 1]
        long_yesterday = df[long_ma_column].iloc[i - 1]

        short_today = df[short_ma_column].iloc[i]
        long_today = df[long_ma_column].iloc[i]

        close_today = df["Close"].iloc[i]
        date_today = df.index[i]

        # 短期MAが長期MAを下から上へ抜けたら買いシグナル
        if short_yesterday <= long_yesterday and short_today > long_today:
            signals["golden_dates"].append(date_today)
            signals["golden_prices"].append(close_today)

        # 短期MAが長期MAを上から下へ抜けたら売りシグナル
        elif short_yesterday >= long_yesterday and short_today < long_today:
            signals["dead_dates"].append(date_today)
            signals["dead_prices"].append(close_today)

    return signals
