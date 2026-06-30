import matplotlib.pyplot as plt


def show_stock_chart(df):
    plt.figure(figsize=(12, 6))

    plt.plot(df.index, df["Close"], label="Close")
    plt.plot(df.index, df["MA5"], label="MA5")
    plt.plot(df.index, df["MA25"], label="MA25")

    plt.legend()
    plt.show()