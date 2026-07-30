# Converter scripts

Data exports usually arrive as technical files, for example JSON or XML. They contain everything, but they are hard to read. The scripts in this folder convert them into simple tables (CSV files) that open directly in Excel, LibreOffice, or Numbers.

## Available converters

- [flo](flo/): converts a Flo data export (JSON) into readable tables.

More converters will follow. If you have an export from another app or wearable and would like a converter for it, open an issue.

## What you need

Each converter is a single Python script with no extra installation steps beyond Python itself.

1. Install Python 3 if you do not have it: [python.org/downloads](https://www.python.org/downloads/). On macOS and most Linux systems it is already installed.
2. Open a terminal (on Windows: "Command Prompt" or "PowerShell", on macOS: "Terminal").
3. Follow the README inside the converter's folder.

## A note on privacy

All scripts in this folder run entirely on your own computer. Your data is never uploaded anywhere.

## Common output format

All converters produce the same kind of output, so that later tools (like the planned visualization) can read any of them:

- `events.csv`: one row per logged entry, with the columns `date`, `category`, `event`, `value`.
- `cycles.csv`: one row per menstrual cycle, when the export contains cycle data.
- `summary.txt`: a short human-readable overview of what was found.

The reasoning behind this format is documented in [.claude/docs/adr/0001-csv-long-format-output.md](../.claude/docs/adr/0001-csv-long-format-output.md).
