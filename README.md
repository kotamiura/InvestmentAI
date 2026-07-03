<div align="center">

# 📈 InvestmentAI

### Pythonで開発した株式バックテスト・分析ツール

移動平均線（Moving Average）を利用した売買シグナルを検出し、
複数銘柄・複数MA設定のバックテストを行う投資分析アプリケーションです。

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.x-green)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-orange)
![Git](https://img.shields.io/badge/Git-Version%20Control-red)

</div>

---

# 🎯 開発目的

このプロジェクトは、

**Pythonの学習だけではなく、実務を意識した設計・保守性・拡張性を学ぶこと**

を目的として開発しました。

機能追加だけでなく、

- 責務分離
- リファクタリング
- Gitによるバージョン管理
- 型ヒント
- Docstring
- コメント

など、ソフトウェア開発で重要となる考え方も意識しています。

---

# 📷 アプリ画面

## 株価チャート

（スクリーンショットを貼る）

---

## 累積利益率グラフ

（スクリーンショットを貼る）

---

## バックテスト結果

（スクリーンショットを貼る）

---

## CSV出力

（comparison_results.csv のスクリーンショット）

---

# ✨ 主な機能

- 株価データ取得（yfinance）
- 移動平均線（MA）の計算
- ゴールデンクロス・デッドクロス検出
- バックテスト
- 勝率・平均利益率・最大利益率・最大損失率
- 平均保有日数
- 累積利益率グラフ
- 複数銘柄分析
- 複数MA設定比較
- CSV出力
- グラフ表示ON/OFF切り替え
- 表示する銘柄・MA設定を指定可能

---

# 🏗 システム構成

```
InvestmentAI
│
├── config.py          設定管理
├── data_loader.py     株価取得
├── indicators.py      移動平均計算
├── signals.py         売買シグナル検出
├── backtest.py        バックテスト
├── chart.py           グラフ表示
├── export.py          CSV出力
└── main.py            全体制御
```

---

# ⚙ 使用技術

|カテゴリ|技術|
|--------|----|
|Language|Python 3.10|
|Library|pandas|
|Library|matplotlib|
|Library|yfinance|
|Version Control|Git / GitHub|

---

# 🚀 実行方法

## ライブラリのインストール

```bash
pip install -r requirements.txt
```

## 実行

```bash
python main.py
```

---

# 📊 出力される分析結果

- 売買回数
- 勝率
- 合計利益率
- 平均利益率
- 最大利益率
- 最大損失率
- 平均保有日数
- 銘柄ランキング
- MA設定ランキング
- CSV出力

---

# 💡 設計で工夫した点

## ① 責務分離

各ファイルが一つの役割だけを担当するよう設計しました。

|ファイル|役割|
|--------|----|
|config.py|設定管理|
|data_loader.py|株価取得|
|indicators.py|移動平均計算|
|signals.py|売買シグナル|
|backtest.py|バックテスト|
|chart.py|グラフ表示|
|export.py|CSV出力|

---

## ② 拡張性

MA設定は config.py で管理しています。

```python
MA_SETTINGS = [
    {"short_ma": 5, "long_ma": 25},
    {"short_ma": 10, "long_ma": 50},
    {"short_ma": 20, "long_ma": 75},
]
```

設定を変更するだけで様々な戦略を比較できます。

---

## ③ 保守性

コード全体に

- コメント
- Docstring
- 型ヒント

を追加し、第三者が理解しやすいコードを意識しました。

---

## ④ Git運用

機能追加・リファクタリングごとにコミットを行い、

継続的に改善しながら開発しました。

---

# 🔮 今後追加したい機能

- SQLiteへの分析履歴保存
- AIによる分析コメント生成
- Webアプリ化
- RSI・MACDなど他のテクニカル指標
- パラメータ最適化
- 売買履歴の詳細表示

---

# 📚 このプロジェクトで学んだこと

このプロジェクトを通して、

- Python
- pandas
- matplotlib
- Git
- GitHub
- リファクタリング
- 責務分離
- 保守しやすい設計

を学びました。

また、

このプロジェクトでは、AIを活用しながら実装を進めるだけでなく、
コードの意図や設計理由を理解し、一つひとつの機能を自分で説明できることを重視して開発しました。

その結果、責務分離や拡張性を意識した設計、Gitによる継続的な改善など、
実務を意識した開発プロセスを経験することができました。