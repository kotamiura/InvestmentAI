"""InvestmentAIの設定値を管理するファイル。

分析対象の銘柄、取得期間、移動平均線の組み合わせ、
グラフ表示条件など、アプリ全体で使う設定をここに集約する。
"""

# 分析対象の銘柄コード
TICKERS = ["7203.T", "6758.T", "7974.T"]

# yfinanceで取得する株価データの期間
PERIOD = "6mo"

# バックテストで比較する移動平均線の組み合わせ
MA_SETTINGS = [
    {"short_ma": 5, "long_ma": 25},
    {"short_ma": 10, "long_ma": 50},
    {"short_ma": 20, "long_ma": 75},
]

# グラフ全体のサイズ
FIGURE_SIZE = (12, 6)

# 売買シグナルをチャート上に表示するためのマーカー設定
GOLDEN_MARKER = "*"
DEAD_MARKER = "v"

GOLDEN_MARKER_SIZE = 200
DEAD_MARKER_SIZE = 100

# Trueにすると、指定した銘柄・MA設定のグラフだけ表示する
SHOW_CHARTS = False

# グラフ表示対象の銘柄とMA設定
CHART_TICKER = "7203.T"
CHART_MA_SETTING = {"short_ma": 5, "long_ma": 25}
