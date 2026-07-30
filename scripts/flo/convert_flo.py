#!/usr/bin/env python3
"""Convert a Flo data export (JSON) into readable CSV tables.

Usage:
    python3 convert_flo.py path/to/flo-export.json
    python3 convert_flo.py path/to/flo-export.zip
    python3 convert_flo.py flo-export.json -o output-folder

Runs entirely on your computer with Python's standard library only.
Nothing is uploaded anywhere.

Flo's export format is not officially documented. The script looks for
known structures (cycle records, dated point events) and falls back to a
generic scan that collects every entry carrying a date, so it still
produces useful output if the format shifts.
"""

import argparse
import csv
import json
import sys
import zipfile
from datetime import date
from pathlib import Path

DATE_KEY_HINTS = ("date", "_at", "day")
CYCLE_START_KEYS = ("period_start_date", "period_start", "start_date", "cycle_start_date")
CYCLE_END_KEYS = ("period_end_date", "period_end", "end_date", "cycle_end_date")
EVENT_NAME_KEYS = ("subcategory", "event", "type", "name", "title")
VALUE_KEYS = ("value", "amount", "text", "note")


def fail(message):
    print("Problem: " + message, file=sys.stderr)
    sys.exit(1)


def parse_iso_date(value):
    """Return a date if value looks like an ISO date or timestamp, else None."""
    if not isinstance(value, str) or len(value) < 10:
        return None
    try:
        return date.fromisoformat(value[:10])
    except ValueError:
        return None


def load_export(path):
    """Load the export JSON from a .json file or from inside a .zip file."""
    if not path.exists():
        fail("File not found: {}\nCheck the path and try again.".format(path))
    if path.suffix.lower() == ".zip":
        try:
            with zipfile.ZipFile(path) as zf:
                names = [n for n in zf.namelist() if n.lower().endswith(".json")]
                if not names:
                    fail("The ZIP file contains no .json file.")
                raw = zf.read(names[0])
        except RuntimeError as err:
            if "password" in str(err).lower() or "encrypted" in str(err).lower():
                fail(
                    "This ZIP file is password protected. Unpack it first with the "
                    "password from Flo's second email, then run the script on the "
                    ".json file inside."
                )
            raise
        except zipfile.BadZipFile:
            fail("This file is not a valid ZIP archive.")
    else:
        raw = path.read_bytes()
    try:
        return json.loads(raw.decode("utf-8-sig"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        fail(
            "Could not read {} as JSON.\nMake sure you pass the export file "
            "you received from Flo (a .json file, or a .zip containing one).".format(path.name)
        )


def record_date(record):
    """Find the primary date of a record: prefer keys that sound like dates."""
    for key, value in record.items():
        if any(hint in key.lower() for hint in DATE_KEY_HINTS):
            parsed = parse_iso_date(value)
            if parsed:
                return parsed
    for value in record.values():
        parsed = parse_iso_date(value)
        if parsed:
            return parsed
    return None


def find_records(node, path, out):
    """Walk the JSON tree and collect (path, dict) for every dict holding a date.

    A dict that carries a date-like value is treated as one record and not
    descended into further; everything else is traversed.
    """
    if isinstance(node, dict):
        if record_date(node):
            out.append((path, node))
            return
        for key, value in node.items():
            find_records(value, path + [str(key)], out)
    elif isinstance(node, list):
        for item in node:
            find_records(item, path, out)


def first_present(record, keys):
    for key in keys:
        value = record.get(key)
        if value is not None and value != "":
            return value
    return None


def is_cycle_record(path, record):
    in_cycle_context = any("cycle" in part.lower() for part in path)
    return in_cycle_context and first_present(record, CYCLE_START_KEYS) is not None


def build_cycles(cycle_records):
    """Return rows (start, end, period_length_days, cycle_length_days)."""
    cycles = []
    for _, record in cycle_records:
        start = parse_iso_date(first_present(record, CYCLE_START_KEYS))
        end = parse_iso_date(first_present(record, CYCLE_END_KEYS))
        if start:
            cycles.append((start, end))
    cycles.sort(key=lambda c: c[0])
    rows = []
    for i, (start, end) in enumerate(cycles):
        period_length = (end - start).days + 1 if end else ""
        next_start = cycles[i + 1][0] if i + 1 < len(cycles) else None
        cycle_length = (next_start - start).days if next_start else ""
        rows.append([start.isoformat(), end.isoformat() if end else "", period_length, cycle_length])
    return rows


def build_events(event_records):
    """Return rows (date, category, event, value), one or more per record."""
    rows = []
    for path, record in event_records:
        day = record_date(record)
        category = record.get("category")
        if not isinstance(category, str) or not category:
            category = path[-1] if path else "unknown"
        name = first_present(record, EVENT_NAME_KEYS)
        value = first_present(record, VALUE_KEYS)
        if name is not None or value is not None:
            rows.append([day.isoformat(), category, name or "", value if value is not None else ""])
            continue
        # No recognizable name or value key: emit one row per remaining scalar
        # field so nothing in the export gets silently dropped.
        emitted = False
        for key, field_value in record.items():
            if key == "category" or parse_iso_date(field_value):
                continue
            if isinstance(field_value, (str, int, float, bool)):
                rows.append([day.isoformat(), category, key, field_value])
                emitted = True
        if not emitted:
            rows.append([day.isoformat(), category, "", ""])
    rows.sort(key=lambda r: (r[0], r[1], r[2]))
    return rows


def write_csv(path, header, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(header)
        writer.writerows(rows)


def write_summary(path, event_rows, cycle_rows):
    lines = ["Flo export summary", "==================", ""]
    if event_rows:
        dates = sorted(row[0] for row in event_rows)
        lines.append("Logged entries: {} (from {} to {})".format(len(event_rows), dates[0], dates[-1]))
        counts = {}
        for row in event_rows:
            counts[row[1]] = counts.get(row[1], 0) + 1
        lines.append("")
        lines.append("Entries per category:")
        for category in sorted(counts, key=counts.get, reverse=True):
            lines.append("  {}: {}".format(category, counts[category]))
    else:
        lines.append("Logged entries: none found")
    lines.append("")
    lines.append("Cycles found: {}".format(len(cycle_rows)))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(
        description="Convert a Flo data export (JSON) into readable CSV tables."
    )
    parser.add_argument("export_file", help="path to the Flo export (.json or .zip)")
    parser.add_argument(
        "-o", "--output",
        help="output folder (default: flo_converted next to the export file)",
    )
    args = parser.parse_args()

    export_path = Path(args.export_file)
    data = load_export(export_path)

    records = []
    find_records(data, [], records)
    if not records:
        fail(
            "No dated entries were found in this file. It may not be a Flo data "
            "export, or the format has changed. Please open an issue in the "
            "my-data-is-mine project (describe the file structure, do not attach "
            "your real data)."
        )

    cycle_records = [(p, r) for p, r in records if is_cycle_record(p, r)]
    event_records = [(p, r) for p, r in records if not is_cycle_record(p, r)]

    cycle_rows = build_cycles(cycle_records)
    event_rows = build_events(event_records)

    out_dir = Path(args.output) if args.output else export_path.resolve().parent / "flo_converted"
    out_dir.mkdir(parents=True, exist_ok=True)

    write_csv(out_dir / "events.csv", ["date", "category", "event", "value"], event_rows)
    if cycle_rows:
        write_csv(
            out_dir / "cycles.csv",
            ["cycle_start", "cycle_end", "period_length_days", "cycle_length_days"],
            cycle_rows,
        )
    write_summary(out_dir / "summary.txt", event_rows, cycle_rows)

    print("Done. Results written to: {}".format(out_dir))
    print("  events.csv:  {} entries".format(len(event_rows)))
    if cycle_rows:
        print("  cycles.csv:  {} cycles".format(len(cycle_rows)))
    print("  summary.txt: overview of what was found")


if __name__ == "__main__":
    main()
