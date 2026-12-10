
import matplotlib.pyplot as plt

from analysis import yearly_totals
from load_data import PROJECT_DIR, load_rows


def plot_yearly_sales():
    """Линейный график продаж по годам выпуска."""
    rows, _ = load_rows()
    yearly_sales = yearly_totals(rows)
    years = list(yearly_sales.keys())
    sales = list(yearly_sales.values())

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(years, sales, marker="o")
    ax.set_title("Суммарные мировые продажи видеоигр по годам выпуска")
    ax.set_xlabel("Год выпуска")
    ax.set_ylabel("Продажи, млн копий")
    ax.grid(True, alpha=0.3)

    charts_dir = PROJECT_DIR / "charts"
    charts_dir.mkdir(exist_ok=True)
    chart_path = charts_dir / "yearly_sales.png"
    fig.savefig(chart_path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print(f"График сохранён: {chart_path.relative_to(PROJECT_DIR)}")


if __name__ == "__main__":
    plot_yearly_sales()
