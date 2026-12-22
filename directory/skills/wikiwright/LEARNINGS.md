# Learnings: wikiwright

Procedural lessons for [SKILL.md](SKILL.md). Research findings live in [RESEARCH.md](RESEARCH.md); every change is logged in [CHANGELOG.md](CHANGELOG.md); test runs in [TESTS.md](TESTS.md); state in `evergreen.json`. Format and write-time gate: MAINTENANCE.md (LEARNINGS-FORMAT). Promoted, retired and merged entries are in [LEARNINGS-ARCHIVE.md](https://github.com/m4bwav/wikiwright/blob/master/skills/wikiwright/LEARNINGS-ARCHIVE.md), each with where its rule now lives. An ID cited anywhere resolves in one of the two files.

Write an entry the moment a real signal happens: a user correction, the same error twice, a discovered workaround, an environment fact, a stated preference, a failed test or a failure in use. Check existing entries first, by meaning (`evergreen.py search "<the lesson>" --kinds learnings` finds near-duplicates in every registered unit): add / update / retire / none. Trigger and Hypothesis are required. Promote after three confirmations; retire when harmful > helpful.

## Active

None but the newest: every other lesson has a home in the skill and stands in [LEARNINGS-ARCHIVE.md](https://github.com/m4bwav/wikiwright/blob/master/skills/wikiwright/LEARNINGS-ARCHIVE.md) with it (C-20261221-3).

### L-175 · 2026-12-21 · A lesson that names a fix in the helper is owed work, not a rule (`named-fix-is-owed`)
- Trigger: L-149 (2026-10-03), L-153 (10-08), L-161 (10-24) and L-165 (10-25) each ended with "Fix in the helper: ..." and a check to do by hand until then. L-158 and L-164 wrote down one trap twice as a rule for writing programs. None of the fixes existed on 2026-12-21, so a page with a missing picture still passed `check`.
- Hypothesis: a lesson that carries a working hand check reads as settled, and nothing lists it as open. The consolidation was the first time anyone read the four together.
- Rule: when the fix is a few lines and a test, make it in the session that found the gap. Otherwise put it in `ai-docs/HANDOFF.md` as owed, with the lesson's ID, and say so in the lesson. A trap met twice goes into the code, not into a second rule.
- Evidence: C-20261221-1 made all five fixes with six tests; over 67 local wikis (1,066 pages, 2,781 output blocks) no earlier reading changed
- Scope: skill
- Status: active · helpful 0 · harmful 0 · last_confirmed 2026-12-21
