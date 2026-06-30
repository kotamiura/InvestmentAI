import matplotlib.pyplot as plt


def show_stock_chart(
    df,
    golden_cross_dates,
    golden_cross_prices,
    dead_cross_dates,
    dead_cross_prices
):
    plt.figure(figsize=(12, 6))

    plt.plot(df.index, df["Close"], label="Close")
    plt.plot(df.index, df["MA5"], label="MA5")
    plt.plot(df.index, df["MA25"], label="MA25")

    plt.scatter(
        golden_cross_dates,
        golden_cross_prices,
        marker="*",
        s=200,
        label="Golden Cross"
    )

    plt.scatter(
        dead_cross_dates,
        dead_cross_prices,
        marker="v",
        s=100,
        label="Dead Cross"
    )

    plt.legend()
    plt.show()