

from pathlib import Path

import numpy as np

from load_data import PROJECT_DIR, load_rows


SALES_COLUMN = "Global_Sales"
REGION_COLUMNS = ("NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales")


def number_from(row, column):
    value = row.get(column, "").strip()
    if not value:
        return None
    try:
        return float(value)
    except ValueError:
        return None


def total_by_category(rows, category_column, value_column):
    """Сложить числовой показатель по каждой категории."""
    totals = {}
    for row in rows:
        category = row.get(category_column, "").strip()
        value = number_from(row, value_column)
        if category and value is not None:
            if category not in totals:
                totals[category] = 0
            totals[category] += value
    return totals


def average_for_category(rows, category, category_column, value_column):
    """Найти среднее значение показателя для одной категории."""
    values = []
    for row in rows:
        if row.get(category_column, "").strip() == category:
            value = number_from(row, value_column)
            if value is not None:
                values.append(value)
    return sum(values) / len(values) if values else None


def yearly_totals(rows):
    """Сгруппировать продажи по годам, пропуская строки без года или продаж."""
    totals = {}
    for row in rows:
        year_text = row.get("Year_of_Release", "").strip()
        sales = number_from(row, SALES_COLUMN)
        if year_text and sales is not None:
            try:
                year = int(float(year_text))
            except ValueError:
                continue
            if year not in totals:
                totals[year] = 0
            totals[year] += sales
    return dict(sorted(totals.items()))


def derived_regional_average(rows):
    """Посчитать среднюю сумму продаж по четырём регионам на игру."""
    sums = []
    for row in rows:
        regional_values = [number_from(row, column) for column in REGION_COLUMNS]
        if all(value is not None for value in regional_values):
            sums.append(sum(regional_values))
    if not sums:
        return None, 0
    return sum(sums) / len(sums), len(sums)


def numpy_summary(rows):
    """Сформировать блок NumPy на основе чисел из исходного CSV."""
    sales_values = []
    paired_sales = []
    for row in rows:
        global_sales = number_from(row, SALES_COLUMN)
        na_sales = number_from(row, "NA_Sales")
        eu_sales = number_from(row, "EU_Sales")
        if global_sales is not None:
            sales_values.append(global_sales)
        if na_sales is not None and eu_sales is not None:
            paired_sales.append([na_sales, eu_sales])

    values = np.array(sales_values, dtype=float)
    table = np.array(paired_sales, dtype=float)

    lines = [
        "Блок NumPy (Global_Sales):",
        f"Форма массива: {values.shape}",
        f"Среднее значение: {values.mean():.3f} млн копий",
        f"Максимум: {values.max():.3f} млн копий",
        f"Значений выше среднего: {np.count_nonzero(values > values.mean())}",
        "",
        "Таблица NumPy (NA_Sales и EU_Sales):",
        f"Форма таблицы: {table.shape}",
        "Первые три строки:",
        str(table[:3, :2]),
    ]
    return lines


def main():
    rows, _ = load_rows()

    sales_values = []
    for row in rows:
        value = number_from(row, SALES_COLUMN)
        if value is not None:
            sales_values.append(value)

    category_totals = total_by_category(rows, "Genre", SALES_COLUMN)
    top_genre = max(category_totals, key=category_totals.get)
    years = yearly_totals(rows)
    best_year, best_year_sales = max(years.items(), key=lambda item: item[1])
    action_average = average_for_category(rows, "Action", "Genre", SALES_COLUMN)
    sports_average = average_for_category(rows, "Sports", "Genre", SALES_COLUMN)
    derived_average, derived_count = derived_regional_average(rows)

    report_lines = [
        "Исследовательский вопрос: Какие жанры видеоигр продавались лучше и как продажи менялись по годам?",
        f"Строк в файле: {len(rows)}",
        f"Игр с заполненными Global_Sales: {len(sales_values)}",
        f"Сумма Global_Sales: {sum(sales_values):.2f} млн копий",
        f"Самый продаваемый жанр: {top_genre} ({category_totals[top_genre]:.2f} млн копий)",
        "Продажи по годам (сумма Global_Sales, млн копий):",
    ]
    report_lines.extend(f"  {year}: {sales:.2f}" for year, sales in years.items())
    report_lines.extend(
        [
            f"Год с наибольшими суммарными продажами: {best_year} ({best_year_sales:.2f} млн копий)",
            f"Средние продажи одной игры жанра Action: {action_average:.3f} млн копий",
            f"Средние продажи одной игры жанра Sports: {sports_average:.3f} млн копий",
            (
                "Средняя сумма продаж по регионам на игру "
                f"(NA + EU + JP + Other): {derived_average:.3f} млн копий "
                f"(рассчитано для {derived_count} игр)"
            ),
            "",
        ]
    )
    report_lines.extend(numpy_summary(rows))

    results_dir = PROJECT_DIR / "results"
    results_dir.mkdir(exist_ok=True)
    answers_path = results_dir / "answers.txt"
    answers_path.write_text("\n".join(report_lines) + "\n", encoding="utf-8")

    print("\n".join(report_lines))
    print(f"\nРезультаты сохранены: {answers_path.relative_to(PROJECT_DIR)}")

if __name__ == "__main__":
    main()
