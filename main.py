from config import TICKERS, PERIOD, SHORT_MA, LONG_MA
from data_loader import load_stock_data
from indicators import add_moving_averages
from signals import detect_cross_signals
from chart import show_stock_chart, show_cumulative_profit_chart
from backtest import run_backtest
from export import export_comparison_results


def main():

    comparison_results = []

    for ticker in TICKERS:
        df = load_stock_data(ticker, PERIOD)

        df = add_moving_averages(df)

        signals = detect_cross_signals(df)

        backtest = run_backtest(signals)

        show_stock_chart(df, signals, ticker)

        show_cumulative_profit_chart(backtest, ticker)

        comparison_results.append(
            {
                "ticker": ticker,
                "trade_count": backtest["trade_count"],
                "win_rate": backtest["win_rate"],
                "total_profit": backtest["total_profit"],
                "average_profit_rate": backtest["average_profit_rate"],
                "max_loss_rate": backtest["max_loss_rate"],
                "average_holding_days": backtest["average_holding_days"],
            }
        )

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

    print("\n===== 銘柄比較 =====")

    ranking = sorted(
        comparison_results,
        key=lambda result: result["total_profit"],
        reverse=True,
    )

    for i, result in enumerate(ranking):
        print(
            f"{i + 1}位 "
            f"{result['ticker']} "
            f"合計損益: {result['total_profit']:.2f}% "
            f"勝率: {result['win_rate']:.2f}% "
            f"売買回数: {result['trade_count']}回"
        )

    export_comparison_results(comparison_results)
    print("銘柄比較結果をCSVに出力しました。")


if __name__ == "__main__":
    main()
