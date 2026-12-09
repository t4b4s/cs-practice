
import csv
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = PROJECT_DIR / "data" / "video_games.csv"


def load_rows():
    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        columns = reader.fieldnames
        rows = list(reader)
    return rows, columns


def main():
    rows, columns = load_rows()
    print(f"Файл: {CSV_PATH.relative_to(PROJECT_DIR)}")
    print(f"Строк с данными: {len(rows)}")
    print("Столбцы:")
    for column in columns:
        print(f"- {column}")


if __name__ == "__main__":
    main()
