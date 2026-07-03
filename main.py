from config import (
    TICKERS,
    PERIOD,
    MA_SETTINGS,
    SHOW_CHARTS,
    CHART_TICKER,
    CHART_MA_SETTING,
)
from data_loader import load_stock_data
from indicators import add_moving_averages
from signals import detect_cross_signals
from chart import show_stock_chart, show_cumulative_profit_chart
from backtest import run_backtest
from export import export_comparison_results


def main():
    comparison_results = []

    for ticker in TICKERS:
        for ma_setting in MA_SETTINGS:
            short_ma = ma_setting["short_ma"]
            long_ma = ma_setting["long_ma"]
            ma_label = f"MA{short_ma}-{long_ma}"

            df = load_stock_data(ticker, PERIOD)

            df = add_moving_averages(df, short_ma, long_ma)

            signals = detect_cross_signals(df, short_ma, long_ma)

            backtest = run_backtest(signals)

            if (
                SHOW_CHARTS
                and ticker == CHART_TICKER
                and short_ma == CHART_MA_SETTING["short_ma"]
                and long_ma == CHART_MA_SETTING["long_ma"]
            ):
                show_stock_chart(df, signals, ticker, short_ma, long_ma)

                show_cumulative_profit_chart(backtest, ticker, short_ma, long_ma)

            comparison_results.append(
                {
                    "ticker": ticker,
                    "short_ma": short_ma,
                    "long_ma": long_ma,
                    "ma_setting": ma_label,
                    "trade_count": backtest["trade_count"],
                    "win_rate": backtest["win_rate"],
                    "total_profit": backtest["total_profit"],
                    "average_profit_rate": backtest["average_profit_rate"],
                    "max_loss_rate": backtest["max_loss_rate"],
                    "average_holding_days": backtest["average_holding_days"],
                }
            )

            print("\n===== バックテスト結果 =====")
            print(f"{ticker} {ma_label}")
            print(f"売買回数: {backtest['trade_count']}回")
            print(f"勝率: {backtest['win_rate']:.2f}%")
            print(f"合計損益: {backtest['total_profit']:.2f}%")
            print(f"平均損益: {backtest['average_profit_rate']:.2f}%")
            print(f"最大損失: {backtest['max_loss_rate']:.2f}%")
            print(f"平均保有日数: {backtest['average_holding_days']:.1f}日")

    print("\n===== 銘柄・MA設定 比較 =====")

    valid_results = [
        result for result in comparison_results if result["trade_count"] > 0
    ]

    ranking = sorted(
        valid_results,
        key=lambda result: result["total_profit"],
        reverse=True,
    )

    for i, result in enumerate(ranking):
        print(
            f"{i + 1}位 "
            f"{result['ticker']} "
            f"{result['ma_setting']} "
            f"合計損益: {result['total_profit']:.2f}% "
            f"勝率: {result['win_rate']:.2f}% "
            f"売買回数: {result['trade_count']}回"
        )

    export_comparison_results(comparison_results)
    print("銘柄・MA設定の比較結果をCSVに出力しました。")

    no_trade_results = [
        result for result in comparison_results if result["trade_count"] == 0
    ]

    print("\n===== 売買なし =====")
    for result in no_trade_results:
        print(f"{result['ticker']} {result['ma_setting']}")


if __name__ == "__main__":
    main()
