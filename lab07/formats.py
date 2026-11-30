import json


def csv_to_records(text: str) -> list[dict]:
    lines = text.split("\n")
    while lines and lines[-1] == "":
        lines.pop()
    if not lines:
        return []

    header = [h.strip() for h in lines[0].split(",")]
    records = []
    for line in lines[1:]:
        values = line.split(",")
        records.append({
            name: (values[i] if i < len(values) else "")
            for i, name in enumerate(header)
        })
    return records


def _parse_scalar(value: str):
    value = value.strip()
    low = value.lower()
    if low in ("true", "yes"):
        return True
    if low in ("false", "no"):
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


def parse_settings(lines: list[str]) -> dict:
    result = {}
    current_list_key = None

    for raw in lines:
        line = raw.split("#", 1)[0]
        if line.strip() == "":
            continue

        stripped = line.strip()

        if stripped.startswith("- "):
            if current_list_key is not None:
                result[current_list_key].append(_parse_scalar(stripped[2:]))
            continue

        if ":" in stripped:
            key, _, value = stripped.partition(":")
            key = key.strip()
            value = value.strip()
            if value == "":
                result[key] = []
                current_list_key = key
            else:
                result[key] = _parse_scalar(value)
                current_list_key = None
        else:
            current_list_key = None

    return result


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    merged = []
    for row in rows:
        row_key = row.get(key)
        addition = extra.get(row_key, {}) if isinstance(extra, dict) else {}
        combined = dict(addition)
        combined.update(row)  
        merged.append(combined)
    return merged


def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)
