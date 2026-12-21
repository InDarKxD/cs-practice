from __future__ import annotations

from pathlib import Path

from tablestats import count_types, read_rows, to_csv, total_minutes


def main() -> None:
    filename = input().strip()
    base_dir = Path(__file__).resolve().parent

    candidate = Path(filename)
    table_path = candidate if candidate.is_file() else base_dir / filename

    with open(table_path, encoding="utf-8") as table:
        rows = read_rows(table)

    counts = count_types(rows)
    error_minutes = total_minutes(rows, "ошибка")

    print(len(rows))
    print(len(counts))
    print(error_minutes)

    summary_path = base_dir / "summary.csv"
    with open(summary_path, "w", encoding="utf-8") as out:
        out.write(to_csv(counts))


if __name__ == "__main__":
    main()
