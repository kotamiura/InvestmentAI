"""
分析結果の出力を担当するモジュール。

銘柄・MA設定ごとの比較結果をCSVファイルとして保存する。
"""

import pandas as pd


def export_comparison_results(results: list[dict]) -> None:
    """
    銘柄・MA設定の比較結果をCSVファイルに出力する。

    Args:
        results: 比較結果を格納した辞書のリスト。
    """
    # 辞書のリストをDataFrameに変換し、CSVとして保存する
    df = pd.DataFrame(results)

    df.to_csv(
        "comparison_results.csv",
        index=False,
        encoding="utf-8-sig",
    )
