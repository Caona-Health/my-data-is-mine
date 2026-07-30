# Project glossary

Shared vocabulary for the my-data-is-mine project. Use these terms consistently in guides, scripts, and discussions.

| Term | Meaning |
| --- | --- |
| Data Controller | The company that holds your data and is legally responsible for it (the app maker or wearable vendor). |
| GDPR (DSGVO) | The EU General Data Protection Regulation. Articles 15 (right of access) and 20 (data portability) are the legal basis for every request in this project. |
| Data Request | An email or in-app request asking a data controller for a copy of all personal data, based on GDPR. Also known as a Data Subject Access Request (DSAR). |
| Cycle Tracker | An app whose primary purpose is tracking the menstrual cycle (Clue, Flo, Hormona, Cycles, Natural Cycles). Covered in `guides/apps/`. |
| Wearable | A device or platform that records body data continuously (Apple Health, Fitbit, Garmin, Oura, Whoop, Samsung Health). Covered in `guides/wearables/`. |
| Export | The raw file(s) a data controller delivers in response to a data request or a self-service download. Usually JSON, XML, or CSV. |
| Guide | One markdown page per app or wearable explaining how to obtain the export. Guides share a fixed skeleton: what it is, what data it holds, how to get it, contact address, what you receive, what to do next. |
| Converter | A single-file, stdlib-only Python script in `scripts/<service>/` that turns one service's export into the canonical output. |
| Canonical Output | The common result format of every converter: `events.csv` (long format: date, category, event, value), optional `cycles.csv`, and `summary.txt`. See ADR 0001. |
| Readable Format | A file a non-technical person can open directly, in practice CSV for Excel or LibreOffice. |
| PRD | A product requirements document under `docs/` that specifies a roadmap step before it is built. |

## Project conventions

- Audience: guides address end users directly (non-technical women in the EU) who read them via shared links to the rendered pages; they are not internal support material.
- All repository content is written in English, in plain language for non-technical readers. Translations are a separate later work item.
- No em dashes or en dashes in any repository text.
- Converters run offline, use only the Python standard library, and never transmit data.
- Guides list the self-service export route first and the GDPR email as the universal fallback.
