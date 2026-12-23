## [2026-12-23] update | 1.8.0: SKILL.md is a short guide, details on reference pages

SKILL.md went from 28,181 to 12,711 bytes. New pages: `verify-examples.md` (Step 4), `writing-pages.md` (Step 5's special cases), `checks.md` (Step 6), `updating.md` (update mode, the record, the hand-over). The texts of Steps 1 and 7 went into `publishing.md`, the text of Step 3 into `page-sets.md`. A script checked that every old line is in exactly one place.

- A pointer alone is not enough for the most frequent path: a small model named the update page and planned without opening it. So the guide states the core of an update in one sentence, and the page has the rest (T-20261223-1).
- `GuideTests` in `tests/test_wikiwright.py` keeps the size under 13,000 bytes, and checks links, options and that some page explains each command. SKILL.md names a code fence inside a sentence, so a test that strips code must read fences by line.
