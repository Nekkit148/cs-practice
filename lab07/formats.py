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

def parse_settings(lines: list[str]) -> dict:
    result = {}
    current_list_key = None

    def strip_comment(s: str) -> str:
        idx = s.find("#")
        if idx != -1:
            s = s[:idx]
        return s.rstrip()

    for raw in lines:
        line = strip_comment(raw)
        if line.strip() == "":
            continue

        stripped = line.strip()

        if stripped.startswith("- ") or stripped == "-":
            if current_list_key is None:
                continue
            item = stripped[1:].strip()
            result[current_list_key].append(_parse_scalar(item))
            continue

        if ":" not in stripped:
            current_list_key = None
            continue

        key_part, _, value_part = stripped.partition(":")
        key = key_part.strip()
        value_part = value_part.strip()

        if value_part == "":
            result[key] = []
            current_list_key = key
        else:
            result[key] = _parse_scalar(value_part)
            current_list_key = None

    return result

def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    merged = []
    for row in rows:
        row_copy = dict(row)
        row_key = row.get(key)
        try:
            lookup = extra.get(row_key)
        except TypeError:
            lookup = None

        if isinstance(lookup, dict):
            combined = dict(lookup)
            combined.update(row_copy)
            merged.append(combined)
        else:
            merged.append(row_copy)
    return merged


def records_to_json(records: list[dict]) -> str:
    return json.dumps(
        records,
        ensure_ascii=False,
        indent=2,
        sort_keys=True
