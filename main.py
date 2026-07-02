from config import TICKERS, PERIOD, SHORT_MA, LONG_MA
from data_loader import load_stock_data
from indicators import add_moving_averages
from signals import detect_cross_signals
from chart import show_stock_chart, show_cumulative_profit_chart
from backtest import run_backtest


def main():
    for ticker in TICKERS:
        df = load_stock_data(ticker, PERIOD)

        df = add_moving_averages(df)

        signals = detect_cross_signals(df)

        backtest = run_backtest(signals)

        show_stock_chart(df, signals, ticker)

        show_cumulative_profit_chart(backtest, ticker)

        print("\n===== バックテスト結果 =====")
        print(ticker)
        print(f"売買回数: {backtest['trade_count']}回")
        print(f"勝ち: {backtest['win_count']}回")
        print(f"負け: {backtest['lose_count']}回")
        print(f"勝率: {backtest['win_rate']:.2f}%")
        print(f"合計損益: {backtest['total_profit']:.2f}%")
        print(f"平均損益: {backtest['average_profit_rate']:.2f}%")
        print(f"最大利益: {backtest['max_profit_rate']:.2f}%")
        print(f"最大損失: {backtest['max_loss_rate']:.2f}%")
        print(f"累積利益率: {backtest['cumulative_profit_rates']}")
        print(f"平均保有日数: {backtest['average_holding_days']:.1f}日")

        for trade in backtest["trades"]:
            print(
                f"買い: {trade['buy_date'].date()} "
                f"{trade['buy_price']:.2f}円 → "
                f"売り: {trade['sell_date'].date()} "
                f"{trade['sell_price']:.2f}円 "
                f"損益: {trade['profit_rate']:.2f}%"
            )

        print("\n===== 利益率ランキング =====")

        ranking = sorted(
            backtest["trades"],
            key=lambda trade: trade["profit_rate"],
            reverse=True,
        )

        if not ranking:
            print("ランキング対象の売買はありません。")
        else:
            for i, trade in enumerate(ranking):
                print(
                    f"{i + 1}位 "
                    f"{trade['profit_rate']:.2f}% "
                    f"買い: {trade['buy_date'].date()} "
                    f"→ 売り: {trade['sell_date'].date()}"
                )


if __name__ == "__main__":
    main()
