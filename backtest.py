"""売買シグナルをもとにバックテストを行うファイル。"""


def run_backtest(signals):
    """ゴールデンクロスで買い、デッドクロスで売るバックテストを行う。

    Args:
        signals (dict): 売買シグナル。

    Returns:
        dict: 売買履歴とバックテスト評価指標。
    """
    trades = []
    holding = False
    buy_date = None
    buy_price = None

    events = []

    # 買いシグナルをイベント形式に変換する
    for date, price in zip(signals["golden_dates"], signals["golden_prices"]):
        events.append(
            {
                "date": date,
                "price": price,
                "type": "buy",
            }
        )

    # 売りシグナルをイベント形式に変換する
    for date, price in zip(signals["dead_dates"], signals["dead_prices"]):
        events.append(
            {
                "date": date,
                "price": price,
                "type": "sell",
            }
        )

    # 売買シグナルを時系列順に処理できるよう並び替える
    events.sort(key=lambda x: x["date"])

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

    # 取引がない場合でもreturnで必ず値を返せるよう初期値を設定する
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

        # 累積利益率と売却日をグラフ用に保存する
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
