# ADR 0001: Converters produce long-format CSV as canonical output

Date: 2026-07-30
Status: accepted

## Context

Every supported service exports data in a different shape (Flo JSON, Apple Health XML, Fitbit JSON/CSV, and so on). The project's step 3 is a local browser visualization that must combine data from several sources. The primary audience is non-technical; the only tabular format they can open directly is CSV. Converters must also work without any installation friction.

## Decision

1. Every converter writes the same canonical output per source:
   - `events.csv` in long format with exactly the columns `date`, `category`, `event`, `value` (one logged entry per row).
   - `cycles.csv` with `cycle_start`, `cycle_end`, `period_length_days`, `cycle_length_days`, only when the source contains cycle records.
   - `summary.txt` as a human-readable overview.
2. Converters are single-file Python 3 scripts using only the standard library.
3. Converters parse defensively: known structures first, then a generic fallback that collects any dated entries, so an undocumented format change degrades output quality instead of breaking the tool.

## Consequences

- The future visualization reads one predictable schema regardless of source; adding a new service means adding a converter, not touching the visualization.
- Long format wastes some space compared to wide per-day tables but survives schema differences between services: any new event type is just new rows, never a new column.
- Stdlib-only rules out pandas and friends; scripts stay a bit more verbose but users only need Python itself.
- Alternatives rejected: per-source wide CSVs (schema explosion, hard to merge), JSON output (audience cannot open it), SQLite (needs extra tooling for the audience).
