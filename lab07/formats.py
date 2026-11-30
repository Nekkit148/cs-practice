import json


def csv_to_records(text: str) -> list[dict]:
    lines = [line for line in text.splitlines() if line.strip() != ""]
    if not lines:
        return []

    header = [h.strip() for h in lines[0].split(",")]
    records = []
    for line in lines[1:]:
        values = [v.strip() for v in line.split(",")]
        record = {}
        for i, name in enumerate(header):
            record[name] = values[i] if i < len(values) else ""
        records.append(record)
    return records

def _parse_scalar(value: str):
    value = value.strip()
    if value == "":
        return ""

    lowered = value.lower()
    if lowered in ("true", "yes"):
        return True
    if lowered in ("false", "no"):
        return False

    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        pass

    return value
