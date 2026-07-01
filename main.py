from config import TICKER, PERIOD, SHORT_MA, LONG_MA
from data_loader import load_stock_data
from indicators import add_moving_averages
from signals import detect_cross_signals
from chart import show_stock_chart
from backtest import run_backtest


def main():
    df = load_stock_data(TICKER, PERIOD)

    df = add_moving_averages(df)

    signals = detect_cross_signals(df)

    show_stock_chart(df, signals)

    backtest = run_backtest(signals)

    print("\n===== バックテスト結果 =====")
    print(f"売買回数: {backtest['trade_count']}回")
    print(f"勝ち: {backtest['win_count']}回")
    print(f"負け: {backtest['lose_count']}回")
    print(f"勝率: {backtest['win_rate']:.2f}%")
    print(f"合計損益: {backtest['total_profit']:.2f}%")
    print(f"平均損益: {backtest['average_profit_rate']:.2f}%")
    print(f"最大利益: {backtest['max_profit_rate']:.2f}%")
    print(f"最大損失: {backtest['max_loss_rate']:.2f}%")

    for trade in backtest["trades"]:
        print(
            f"買い: {trade['buy_date'].date()} "
            f"{trade['buy_price']:.2f}円 → "
            f"売り: {trade['sell_date'].date()} "
            f"{trade['sell_price']:.2f}円 "
            f"損益: {trade['profit_rate']:.2f}%"
        )


if __name__ == "__main__":
    main()
