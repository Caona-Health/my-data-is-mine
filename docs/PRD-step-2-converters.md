# PRD: Step 2, Make it readable (converter scripts)

Status: draft, prepared ahead of time. Step 2 is not being built yet; step 1 (Preserve) comes first. This document captures everything already learned so the later build needs no re-research.

## Purpose

Step 2 of the roadmap turns raw data exports into files a non-technical person can open and understand. Exports arrive as JSON, XML, or password protected ZIPs. The converters bridge the gap between "I have my data" and "I can read my data", and they prepare the ground for step 3 (local visualization).

## Audience

The same audience as step 1: non-technical women in the EU who followed a guide, received an export, and now want to see what is in it. They can install Python and run one command in a terminal when the README holds their hand; they cannot debug anything.

## Goals

1. One converter per supported service, starting with Flo (exists) and Clue (next).
2. Every converter produces the same canonical output so step 3 can read any of them (see ADR 0001): `events.csv` (columns: date, category, event, value), `cycles.csv` when cycle records exist, `summary.txt`.
3. Runs entirely offline, Python 3 standard library only, single file per converter, friendly error messages.
4. Transparency: whatever a converter skips (technical sections, analytics) is listed in `summary.txt` with counts, never silently dropped.

## Non-goals

- No visualization (step 3).
- No cloud processing, no uploads, no external dependencies.
- No guessing the meaning of undocumented internal codes: honest labels beat wrong labels in health data.
- No real user data in the repository, ever. Synthetic samples only.

## What we know: Flo

Verified against a real export (July 2026). Top level keys: `piiData` (account and device identifiers), `socialData` (community profile), `operationalData` (the health data, about two dozen sections), `analyticalData` (app usage analytics, by far the largest section, no health value).

Health data sections inside `operationalData`:

| Section | Content | Handling |
| --- | --- | --- |
| `point_events_manual_v2` | user-logged events: `date`, `category` (int), `subcategory` (int or null), `value` (float) | one event row each; keep numeric codes as `category_N` / `subcategory_N` labels |
| `point_events_automatic_v2` | same shape, app-generated | same, category prefixed `automatic_` |
| `cycles` | `period_start_date`, `period_end_date`, `period_intensity` (a JSON string mapping day offset to bleeding level 1..3), pregnancy fields | cycles.csv rows plus one Period intensity event per mapped day |
| `repeatable_child_point_events` | medication events: string `category`/`subcategory`, `properties` (JSON string), `deleted` flag | event rows, skip deleted, flatten properties |
| `notes` | free text notes with `date` | event rows, text as value |
| `scheduled_repeatable_events` | reminders with `start_date`, `end_date`, `repeat` | event rows under category Reminder |

Cross-cutting facts:

- Timestamps look like `YYYY-MM-DD hh:mm:ss.f` and are stored in UTC, so a calendar date can shift by one day versus local time. Do not correct silently; document it.
- Bookkeeping fields (`id`, `user_id`, `source_id`, `source_client`, `additional_fields`, and similar) carry no health information and are dropped.
- Sections to skip and report: `profile_items` (survey answers as numeric codes), `sessions`, `installations`, `preferences`, `user_attributes`, `users`, `profiles`, `subscription_*`, `assistant_dialog_sessions`, `banner_results`, plus `analyticalData.activity_logs`, `piiData`, `socialData`.
- The category and subcategory code mapping is undocumented. Possible future source: open source importers (for example the Read Your Body app's Flo import). Until verified, codes stay numeric.

The converter currently on the branch (`scripts/flo/convert_flo.py`) is a v0 written before these findings: it works via a generic scan but does not yet implement the section handling above. Upgrading it to this specification is the first Flo work item of step 2. A validated implementation draft from the research session exists and can be recreated cheaply from this document.

## What we know: Clue

From a real export (July 2026). Clue delivers two ZIP files by email:

1. `Account_metadata.zip`: one CSV with account details (name, timezone, session counts, and similar). Low health value.
2. `Backup.zip`: contains `measurements.json`, the actual health data. The ZIP is password protected with classic ZipCrypto (not AES), which Python's standard `zipfile` module can decrypt when given the password. Clue sends the password separately.

Open item, and the first step of the Clue converter work: obtain the password from the user, inspect the structure of `measurements.json` (structure only, no values), then specify the mapping to the canonical output here before writing code.

## Later candidates

- Apple Health: self-service export, ZIP with one large `export.xml`; well documented format, biggest file sizes.
- Fitbit (Google Takeout, JSON/CSV folders), Garmin (JSON plus FIT), Oura (CSV), Whoop (CSV), Samsung Health (CSV/JSON folder): pick by user demand; several are already CSV and may need only light normalization.

## Acceptance criteria per converter

1. Produces the canonical output on a synthetic sample committed next to the script.
2. Verified once against a real export of that service (locally, never committed).
3. Handles wrong input with friendly errors: missing file, not JSON/XML, password protected ZIP.
4. `summary.txt` lists everything skipped, with counts.
5. README in the converter folder: how to get the export, how to run, what you get.

## Order of work

1. Clue: unblock with password, inspect, specify, build.
2. Flo: upgrade v0 to the specification above.
3. Apple Health: next by likely demand.
4. Others on request.
