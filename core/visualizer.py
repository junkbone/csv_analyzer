
import matplotlib.pyplot as plt


def create_sales_plot(data):
    figure, axis = plt.subplots(figsize=(9, 5))

    axis.plot(
        range(1, len(data) + 1),
        data["sales"],
        marker="o",
        linewidth=2
    )

    axis.set_title("Динамика продаж")
    axis.set_xlabel("Номер записи")
    axis.set_ylabel("Продажи")

    axis.grid(True, alpha=0.3)

    figure.tight_layout()

    return figure
