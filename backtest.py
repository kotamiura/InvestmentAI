"""
バックテストを担当するモジュール。

売買シグナルをもとに仮想的な売買を行い、
利益率・勝率・平均保有日数などの評価指標を計算する。
"""


def run_backtest(signals: dict) -> dict:
    """
    ゴールデンクロスで買い、デッドクロスで売るルールでバックテストする。

    買いシグナルと売りシグナルをイベントとしてまとめ、
    日付順に処理することで、実際の時系列に沿った売買を再現する。

    Args:
        signals: ゴールデンクロス・デッドクロスの情報を持つ辞書。

    Returns:
        売買履歴と評価指標を格納した辞書。
    """
    trades = []
    holding = False
    buy_date = None
    buy_price = None

    events = []

    # 買いシグナルをイベント化する
    for date, price in zip(signals["golden_dates"], signals["golden_prices"]):
        events.append(
            {
                "date": date,
                "price": price,
                "type": "buy",
            }
        )

    # 売りシグナルをイベント化する
    for date, price in zip(signals["dead_dates"], signals["dead_prices"]):
        events.append(
            {
                "date": date,
                "price": price,
                "type": "sell",
            }
        )

    # 売買イベントを日付順に並べる
    events.sort(key=lambda x: x["date"])

    # 時系列順に売買をシミュレーションする
    for event in events:
        if event["type"] == "buy" and not holding:
            holding = True
            buy_date = event["date"]
            buy_price = event["price"]

        elif event["type"] == "sell" and holding:
            sell_date = event["date"]
            sell_price = event["price"]

            profit_rate = (sell_price - buy_price) / buy_price * 100

            trades.append(
                {
                    "buy_date": buy_date,
                    "buy_price": buy_price,
                    "sell_date": sell_date,
                    "sell_price": sell_price,
                    "profit_rate": profit_rate,
                }
            )

            holding = False

    trade_count = len(trades)

    win_count = sum(1 for trade in trades if trade["profit_rate"] > 0)
    lose_count = sum(1 for trade in trades if trade["profit_rate"] <= 0)
    total_profit = sum(trade["profit_rate"] for trade in trades)

    # 取引がない場合でも戻り値の形を保つため、初期値を設定しておく
    win_rate = 0
    average_profit_rate = 0
    max_profit_rate = 0
    max_loss_rate = 0
    cumulative_profit_rates = []
    cumulative_profit_dates = []
    holding_days_list = []
    average_holding_days = 0

    if trade_count > 0:
        win_rate = win_count / trade_count * 100
        average_profit_rate = total_profit / trade_count

        profit_rates = [trade["profit_rate"] for trade in trades]

        max_profit_rate = max(profit_rates)
        max_loss_rate = min(profit_rates)

        current_profit = 0

        # 累積利益率を作成する
        for trade in trades:
            current_profit += trade["profit_rate"]
            cumulative_profit_rates.append(current_profit)
            cumulative_profit_dates.append(trade["sell_date"])

        # 各取引の保有日数を計算する
        for trade in trades:
            holding_days = (trade["sell_date"] - trade["buy_date"]).days
            holding_days_list.append(holding_days)

        average_holding_days = sum(holding_days_list) / trade_count

    return {
        "trades": trades,
        "trade_count": trade_count,
        "win_count": win_count,
        "lose_count": lose_count,
        "win_rate": win_rate,
        "total_profit": total_profit,
        "average_profit_rate": average_profit_rate,
        "max_profit_rate": max_profit_rate,
        "max_loss_rate": max_loss_rate,
        "cumulative_profit_rates": cumulative_profit_rates,
        "cumulative_profit_dates": cumulative_profit_dates,
        "average_holding_days": average_holding_days,
    }
