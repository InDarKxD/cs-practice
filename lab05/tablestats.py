from __future__ import annotations


def read_rows(lines) -> list[dict]:
    headers: list[str] | None = None
    rows: list[dict] = []

    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue

        parts = [cell.strip() for cell in stripped.split(",")]

        if headers is None:
            headers = parts
            continue

        if len(parts) != len(headers):
            continue

        row = {headers[i]: parts[i] for i in range(len(headers))}
        rows.append(row)

    return rows


def count_types(rows: list[dict]) -> dict:
    counts: dict[str, int] = {}

    for row in rows:
        if not isinstance(row, dict):
            continue
        kind = str(row.get("тип", "")).strip()
        if not kind:
            continue
        counts[kind] = counts.get(kind, 0) + 1

    return counts


def total_minutes(rows: list[dict], kind: str) -> float:
    total = 0.0

    for row in rows:
        if not isinstance(row, dict):
            continue
        if str(row.get("тип", "")).strip() != kind:
            continue

        raw_minutes = row.get("минуты", "")
        if raw_minutes is None:
            continue

        normalized = str(raw_minutes).strip().replace(",", ".")
        if not normalized:
            continue

        try:
            value = float(normalized)
        except ValueError:
            continue

        total += value

    return round(total, 1)


def to_csv(counts: dict) -> str:
    lines = ["тип,количество"]

    for kind in sorted(counts):
        lines.append(f"{kind},{counts[kind]}")

    return "\n".join(lines) + "\n"
