import pandas as pd


def export_comparison_results(results):
    df = pd.DataFrame(results)

    df.to_csv(
        "comparison_results.csv",
        index=False,
        encoding="utf-8-sig",
    )
