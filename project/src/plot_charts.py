"""Построение графиков для проекта о продажах видеоигр."""

import matplotlib.pyplot as plt

from analysis import number_from, total_by_category, yearly_totals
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


def plot_sales_by_genre():
    """Столбчатый график продаж по жанрам."""
    rows, _ = load_rows()
    genre_sales = total_by_category(rows, "Genre", "Global_Sales")
    genres = sorted(genre_sales, key=genre_sales.get, reverse=True)
    sales = [genre_sales[genre] for genre in genres]

    fig, ax = plt.subplots(figsize=(11, 6))
    ax.bar(genres, sales)
    ax.set_title("Суммарные мировые продажи по жанрам видеоигр")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Продажи, млн копий")
    ax.set_ylim(bottom=0)
    ax.tick_params(axis="x", labelrotation=35)
    ax.grid(axis="y", alpha=0.3)

    charts_dir = PROJECT_DIR / "charts"
    charts_dir.mkdir(exist_ok=True)
    chart_path = charts_dir / "sales_by_genre.png"
    fig.savefig(chart_path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print(f"График сохранён: {chart_path.relative_to(PROJECT_DIR)}")


def plot_sales_distribution():
    """Гистограмма распределения мировых продаж одной игры."""
    rows, _ = load_rows()
    sales_values = []
    for row in rows:
        sales = number_from(row, "Global_Sales")
        if sales is not None:
            sales_values.append(sales)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(sales_values, bins=30, edgecolor="black")
    ax.set_title("Распределение мировых продаж видеоигр")
    ax.set_xlabel("Продажи одной игры, млн копий")
    ax.set_ylabel("Количество игр")
    ax.grid(axis="y", alpha=0.3)

    charts_dir = PROJECT_DIR / "charts"
    charts_dir.mkdir(exist_ok=True)
    chart_path = charts_dir / "sales_distribution.png"
    fig.savefig(chart_path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print(f"График сохранён: {chart_path.relative_to(PROJECT_DIR)}")


def plot_regional_sales_scatter():
    """Диаграмма рассеяния продаж в Северной Америке и Европе."""
    rows, _ = load_rows()
    north_america_sales = []
    europe_sales = []

    for row in rows:
        na_sales = number_from(row, "NA_Sales")
        eu_sales = number_from(row, "EU_Sales")
        if na_sales is not None and eu_sales is not None:
            north_america_sales.append(na_sales)
            europe_sales.append(eu_sales)

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(north_america_sales, europe_sales, alpha=0.45)
    ax.set_title("Продажи игр в Северной Америке и Европе")
    ax.set_xlabel("Северная Америка, млн копий")
    ax.set_ylabel("Европа, млн копий")
    ax.grid(True, alpha=0.3)

    charts_dir = PROJECT_DIR / "charts"
    charts_dir.mkdir(exist_ok=True)
    chart_path = charts_dir / "regional_sales_scatter.png"
    fig.savefig(chart_path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print(f"График сохранён: {chart_path.relative_to(PROJECT_DIR)}")


if __name__ == "__main__":
    plot_yearly_sales()
    plot_sales_by_genre()
    plot_sales_distribution()
    plot_regional_sales_scatter()
