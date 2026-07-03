"""
InvestmentAIの設定値を管理するファイル。

分析対象の銘柄、取得期間、移動平均線の組み合わせ、
グラフ表示設定など、プログラム全体で共通して使う設定をまとめる。
"""

# 分析対象の銘柄コード
TICKERS = ["7203.T", "6758.T", "7974.T"]

# yfinanceで取得する株価データの期間
PERIOD = "6mo"

# 検証する移動平均線の組み合わせ
MA_SETTINGS = [
    {"short_ma": 5, "long_ma": 25},
    {"short_ma": 10, "long_ma": 50},
    {"short_ma": 20, "long_ma": 75},
]

# グラフのサイズ
FIGURE_SIZE = (12, 6)

# ゴールデンクロス・デッドクロスの表示設定
GOLDEN_MARKER = "*"
DEAD_MARKER = "v"
GOLDEN_MARKER_SIZE = 200
DEAD_MARKER_SIZE = 100

# グラフ表示のON/OFF
SHOW_CHARTS = False

# グラフ表示する銘柄とMA設定
CHART_TICKER = "7203.T"
CHART_MA_SETTING = {"short_ma": 5, "long_ma": 25}
