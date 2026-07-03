"""分析結果を外部ファイルへ出力する処理をまとめたファイル。"""

import pandas as pd


def export_comparison_results(results):
    """銘柄・MA設定ごとの比較結果をCSVへ出力する。

    Args:
        results (list[dict]): 銘柄比較結果。
    """
    # 辞書のリストをCSV出力しやすいDataFrameへ変換する
    df = pd.DataFrame(results)

    # utf-8-sigにすることで、Excelで開いたときの文字化けを防ぎやすくする
    df.to_csv(
        "comparison_results.csv",
        index=False,
        encoding="utf-8-sig",
    )
